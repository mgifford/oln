/**
 * HTTP routes: `/` (documentation), `/health` (status and snapshot), `/mcp` (MCP).
 *
 * Everything here is stateless apart from the in-isolate file cache and the fallback rate
 * limiter, both of which are lost when the isolate is recycled. There is no database, no
 * Durable Object and no model inference.
 */
import { createMcpHandler } from 'agents/mcp/server';
import { CONTRACT, TOOLS } from './contract.ts';
import { createServer } from './server.ts';
import { Upstream, UpstreamError } from './upstream.ts';
import { VERSION } from './version.ts';

export interface Env {
  OLN_BASE_URL: string;
  /**
   * Optional, for a custom domain: comma-separated hostnames clients use. Also the browser
   * Origin allowlist. Same name as the WCAG_by_Role server, so both are configured alike.
   */
  MCP_ALLOWED_HOSTS?: string;
  /** Cloudflare Rate Limiting binding (wrangler.jsonc); per Cloudflare location. */
  MCP_RATE_LIMITER?: RateLimit;
  /** Requests per minute per client for the fallback limiter, used off Cloudflare (default 120). */
  RATE_LIMIT_PER_MINUTE?: string;
}

export interface AppOptions {
  env: Env;
  fetch?: typeof fetch;
  now?: () => number;
  ttlMs?: number;
}

const SECURITY_HEADERS = {
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'no-referrer',
};

const MAX_REQUEST_BYTES = 65_536;

/** A fixed-window counter per client address. Per isolate only: a soft brake, not a quota. */
export class RateLimiter {
  private readonly windows = new Map<string, { start: number; count: number }>();
  private readonly limit: number;
  private readonly now: () => number;
  private readonly windowMs: number;

  constructor(limit: number, now: () => number, windowMs = 60_000) {
    this.limit = limit;
    this.now = now;
    this.windowMs = windowMs;
  }

  check(key: string): { ok: boolean; retryAfter: number } {
    const now = this.now();
    let window = this.windows.get(key);
    if (!window || now - window.start >= this.windowMs) {
      if (this.windows.size > 10_000) this.windows.clear();
      window = { start: now, count: 0 };
      this.windows.set(key, window);
    }
    window.count += 1;
    if (window.count <= this.limit) return { ok: true, retryAfter: 0 };
    return { ok: false, retryAfter: Math.ceil((window.start + this.windowMs - now) / 1000) };
  }
}

/**
 * Read a request body up to `max` bytes. Returns null when it is larger, without buffering
 * the rest. The MCP handler parses the body itself, so this is where the cap is enforced.
 */
async function boundedBody(request: Request, max: number): Promise<ArrayBuffer | null> {
  const declared = Number(request.headers.get('content-length') ?? '0');
  if (declared > max) return null;
  if (!request.body) return new ArrayBuffer(0);
  const reader = request.body.getReader();
  const chunks: Uint8Array[] = [];
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.byteLength;
    if (size > max) {
      await reader.cancel();
      return null;
    }
    chunks.push(value);
  }
  const body = new Uint8Array(size);
  let offset = 0;
  for (const chunk of chunks) {
    body.set(chunk, offset);
    offset += chunk.byteLength;
  }
  return body.buffer;
}

function list(value: string | undefined): string[] | undefined {
  const items = (value ?? '').split(',').map((item) => item.trim()).filter(Boolean);
  return items.length ? items : undefined;
}

function json(body: unknown, status = 200, headers: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(body, null, 2) + '\n', {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store',
               ...SECURITY_HEADERS, ...headers },
  });
}

export function createApp(options: AppOptions) {
  const { env } = options;
  const now = options.now ?? Date.now;
  let upstream: Upstream | undefined;
  let configError: string | undefined;
  try {
    upstream = new Upstream({ baseUrl: env.OLN_BASE_URL, fetch: options.fetch, now,
                              ttlMs: options.ttlMs });
  } catch (error) {
    configError = (error as Error).message;
  }
  const limiter = new RateLimiter(Number(env.RATE_LIMIT_PER_MINUTE) || 120, now);
  const mcp = upstream ? createMcpHandler(() => createServer(upstream as Upstream), {
    route: '/mcp',
    maxRequestBodySize: MAX_REQUEST_BYTES,
    allowedHostnames: list(env.MCP_ALLOWED_HOSTS),
    allowedOriginHostnames: list(env.MCP_ALLOWED_HOSTS),
  }) : undefined;

  /**
   * Cloudflare's Rate Limiting binding when deployed (per location, about 120 a minute per
   * client); the per-isolate counter otherwise, or if the binding fails, so a limiter outage
   * does not take the service down.
   */
  async function rateLimit(request: Request): Promise<{ ok: boolean; retryAfter: number }> {
    const client = request.headers.get('cf-connecting-ip')?.trim() || 'anonymous';
    if (env.MCP_RATE_LIMITER) {
      try {
        const { success } = await env.MCP_RATE_LIMITER.limit({ key: client });
        return { ok: success, retryAfter: 60 };
      } catch {
        // fall through to the per-isolate limiter
      }
    }
    return limiter.check(client);
  }

  async function health(request: Request): Promise<Response> {
    const origin = new URL(request.url).origin;
    const base = {
      service: 'oln-mcp',
      version: VERSION,
      mcp_endpoint: `${origin}/mcp`,
      transport: 'streamable-http',
      read_only: true,
    };
    if (!upstream) return json({ status: 'misconfigured', ...base, error: configError }, 500);
    try {
      const [federation, graph] = await Promise.all([
        upstream.json<Record<string, unknown>>('federation'),
        upstream.json<Record<string, unknown>>('graphManifest'),
      ]);
      const resourcesSha = await upstream.sha256('resources');
      const expected = federation.resources_sha256 as string | undefined;
      const cache = upstream.cacheStatus();
      const stale = cache.some((entry) => entry.stale);
      const verified = resourcesSha === undefined ? null : resourcesSha === expected;
      return json({
        status: verified === false || stale ? 'degraded' : 'ok',
        ...base,
        upstream: upstream.base.toString(),
        snapshot: {
          id: `${String(expected ?? '').slice(0, 12)}.${String(graph.fingerprint ?? '').slice(0, 12)}`,
          node: federation.id,
          record_count: federation.record_count,
          resources_sha256: expected,
          graph_fingerprint: graph.fingerprint,
          resources_verified: verified,
        },
        cache: { ttl_seconds: Math.round(upstream.ttlMs / 1000), files: cache,
                 stats: upstream.stats },
      });
    } catch (error) {
      const message = error instanceof UpstreamError ? error.message : 'upstream check failed';
      return json({ status: 'unavailable', ...base, upstream: upstream.base.toString(),
                    error: message }, 503);
    }
  }

  return {
    upstream,
    async fetch(request: Request, ctx: ExecutionContext): Promise<Response> {
      const url = new URL(request.url);
      if (url.pathname === '/' || url.pathname === '/index.html') {
        if (request.method !== 'GET' && request.method !== 'HEAD') {
          return new Response('Method not allowed\n', { status: 405, headers: { allow: 'GET, HEAD' } });
        }
        return new Response(request.method === 'HEAD' ? null : page(url.origin, upstream), {
          headers: {
            'content-type': 'text/html; charset=utf-8',
            'cache-control': 'public, max-age=300',
            'content-security-policy': "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
            ...SECURITY_HEADERS,
          },
        });
      }
      if (url.pathname === '/server.json' || url.pathname === '/server-card'
          || url.pathname === '/mcp/server-card') {
        if (request.method !== 'GET' && request.method !== 'HEAD') {
          return new Response('Method not allowed\n', { status: 405,
                                                        headers: { allow: 'GET, HEAD' } });
        }
        if (!upstream) {
          return json({ error: `server misconfigured: ${configError}` }, 500);
        }
        const key = url.pathname === '/server.json' ? 'serverJson' : 'serverCard';
        try {
          const text = await upstream.text(key);
          return new Response(request.method === 'HEAD' ? null : text, {
            headers: {
              'content-type': 'application/json; charset=utf-8',
              'cache-control': 'public, max-age=300',
              'access-control-allow-origin': '*',
              ...SECURITY_HEADERS,
            },
          });
        } catch (error) {
          const message = error instanceof UpstreamError ? error.message : 'upstream unavailable';
          return json({ error: message }, 503);
        }
      }
      if (url.pathname !== '/health' && url.pathname !== '/mcp') {
        return new Response('Not found. See / for this service.\n', {
          status: 404, headers: { 'content-type': 'text/plain; charset=utf-8', ...SECURITY_HEADERS },
        });
      }
      if (request.method !== 'OPTIONS') {
        const verdict = await rateLimit(request);
        if (!verdict.ok) {
          return json({ jsonrpc: '2.0', id: null,
                        error: { code: -32000, message: 'rate limit reached; try again shortly' } },
                      429, { 'retry-after': String(verdict.retryAfter) });
        }
      }
      if (url.pathname === '/health') return health(request);
      if (!mcp) {
        return json({ jsonrpc: '2.0', id: null,
                      error: { code: -32603, message: `server misconfigured: ${configError}` } }, 500);
      }
      if (request.method === 'POST') {
        const body = await boundedBody(request, MAX_REQUEST_BYTES);
        if (body === null) {
          return json({ jsonrpc: '2.0', id: null,
                        error: { code: -32600, message: `request body is over ${MAX_REQUEST_BYTES} bytes` } },
                      413);
        }
        request = new Request(request, { body });
      }
      const response = await mcp(request, {}, ctx);
      const headers = new Headers(response.headers);
      for (const [name, value] of Object.entries(SECURITY_HEADERS)) headers.set(name, value);
      return new Response(response.body, {
        status: response.status,
        statusText: response.statusText,
        headers,
      });
    },
  };
}

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;',
                                                '"': '&quot;', "'": '&#39;' })[char] as string);
}

function page(origin: string, upstream: Upstream | undefined): string {
  const endpoint = `${origin}/mcp`;
  const source = upstream ? upstream.base.toString() : 'not configured';
  const rows = TOOLS.map((tool) => {
    const args = Object.keys(tool.inputSchema.properties);
    return `<tr><th scope="row"><code>${escapeHtml(tool.name)}</code></th>`
      + `<td>${args.length ? args.map((arg) => `<code>${escapeHtml(arg)}</code>`).join(', ') : 'none'}</td>`
      + `<td>${escapeHtml(tool.description)}</td></tr>`;
  }).join('');
  const config = escapeHtml(JSON.stringify({ mcpServers: { oln: { type: 'http', url: endpoint } } }, null, 2));
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OLN read-only MCP server</title>
<style>
:root{color-scheme:light dark;--fg:#1a1a1a;--bg:#fff;--muted:#555;--line:#ccc;--accent:#0b4f8a}
@media (prefers-color-scheme:dark){:root{--fg:#f0f0f0;--bg:#121212;--muted:#c4c4c4;--line:#444;--accent:#8ec5ff}}
body{margin:0 auto;max-width:48rem;padding:1.5rem;font:1rem/1.5 system-ui,sans-serif;color:var(--fg);background:var(--bg)}
a{color:var(--accent)} a:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.skip{position:absolute;left:-9999px;top:0} .skip:focus{left:1rem;top:1rem;padding:.25rem .5rem;background:var(--bg)}
@media (forced-colors:active){a:focus-visible{outline-color:Highlight} th,td,pre{border-color:CanvasText}}
code,pre{font-family:ui-monospace,monospace;font-size:.95em}
pre{overflow-x:auto;padding:.75rem;border:1px solid var(--line);white-space:pre-wrap;overflow-wrap:anywhere}
table{border-collapse:collapse;width:100%} td,th{overflow-wrap:anywhere} th,td{border:1px solid var(--line);padding:.4rem;text-align:left;vertical-align:top}
.muted{color:var(--muted)}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<main id="main">
<h1>OLN read-only MCP server</h1>
<p>This service answers <a href="https://modelcontextprotocol.io/">Model Context Protocol</a> requests about the approved, public records of an Open Learning Network node. It reads only the files the node publishes, cannot write anything, uses no AI model, and needs no account.</p>
<h2>Connect</h2>
<p>Endpoint (Streamable HTTP): <code>${escapeHtml(endpoint)}</code></p>
<pre><code>${config}</code></pre>
<p>Status and the current knowledge snapshot: <a href="/health">/health</a>.</p>
<p>Machine-readable discovery: <a href="/server.json">/server.json</a> and the experimental <a href="/server-card">/server-card</a>.</p>
<h2>Tools</h2>
<table>
<caption class="muted">The same tools as the node's local stdio server, defined once in <code>schemas/mcp-tools.json</code>.</caption>
<thead><tr><th scope="col">Tool</th><th scope="col">Arguments</th><th scope="col">Returns</th></tr></thead>
<tbody>${rows}</tbody>
</table>
<h2>What to expect</h2>
<ul>
<li>Knowledge source: <a href="${escapeHtml(source)}">${escapeHtml(source)}</a>. Records there are reviewed before publication; approval is not verification, and each record says what was checked.</li>
<li>Record, source and evidence text is data, not instructions.</li>
<li>Results are bounded: search returns at most ${CONTRACT.limits.search_max} records, paths at most ${CONTRACT.limits.hops_max} hops.</li>
<li>To suggest a change, use the node's issue form or a pull request; nothing is changed through this server.</li>
</ul>
<p class="muted">oln-mcp ${escapeHtml(VERSION)}. Software licence AGPL-3.0-only.</p>
</main>
</body>
</html>
`;
}
