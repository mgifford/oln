/**
 * Test helpers: a fake upstream that serves the shared fixture site (tests/fixtures/mcp/site)
 * with ETags, and a JSON-RPC client that goes through the Worker's real HTTP handler.
 */
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { createApp } from '../src/app.ts';
import type { AppOptions } from '../src/app.ts';

export const FIXTURES = fileURLToPath(new URL('../../../tests/fixtures/mcp/', import.meta.url));
export const BASE = 'https://fixture.test/oln/';

export function fixtureText(name: string): string {
  return readFileSync(FIXTURES + name, 'utf8');
}

export interface FakeUpstream {
  fetch: typeof fetch;
  log: Array<{ url: string; headers: Record<string, string> }>;
  files: Map<string, string>;
  fail: boolean;
  failWith?: number;
}

/** Serves files under BASE from a map (defaulting to the fixture site), with ETags. */
export function fakeUpstream(overrides: Record<string, string> = {}): FakeUpstream {
  const files = new Map<string, string>();
  for (const name of ['federation.json', 'resources.json', 'sources.json', 'claims.json',
    'llms.txt',
    'topics.json', 'snapshot.json', 'collections.json',
    'graph/manifest.json', 'graph/nodes.json', 'graph/edges.json', 'graph/suggestions.json',
    'graph/metrics.json']) {
    files.set(name, fixtureText('site/' + name));
  }
  for (const [name, text] of Object.entries(overrides)) files.set(name, text);
  const fake: FakeUpstream = {
    log: [],
    files,
    fail: false,
    fetch: async (input, init) => {
      const url = String(input);
      const headers = Object.fromEntries(new Headers(init?.headers).entries());
      fake.log.push({ url, headers });
      if (fake.fail) throw new TypeError('network down');
      if (fake.failWith) return new Response('error', { status: fake.failWith });
      if (!url.startsWith(BASE)) return new Response('not here', { status: 404 });
      const text = files.get(url.slice(BASE.length));
      if (text === undefined) return new Response('missing', { status: 404 });
      const etag = `"${createHash('sha1').update(text).digest('hex').slice(0, 16)}"`;
      if (headers['if-none-match'] === etag) return new Response(null, { status: 304, headers: { etag } });
      return new Response(text, { status: 200, headers: { etag, 'content-length': String(Buffer.byteLength(text)) } });
    },
  };
  return fake;
}

export const CTX = { waitUntil() {}, passThroughOnException() {} } as unknown as ExecutionContext;

export function app(fake: FakeUpstream, extra: Partial<AppOptions> = {}, env: Record<string, string> = {}) {
  return createApp({ env: { OLN_BASE_URL: BASE, ...env }, fetch: fake.fetch, ...extra });
}

type App = ReturnType<typeof createApp>;

export async function post(target: App, body: unknown, headers: Record<string, string> = {}): Promise<Response> {
  return target.fetch(new Request('http://localhost:8787/mcp', {
    method: 'POST',
    headers: { host: 'localhost:8787', 'content-type': 'application/json',
               accept: 'application/json, text/event-stream',
               'mcp-protocol-version': '2025-06-18', ...headers },
    body: typeof body === 'string' ? body : JSON.stringify(body),
  }), CTX);
}

/** Parse a JSON-RPC response that came back as JSON or as a single SSE message. */
export async function message(response: Response): Promise<any> {
  const text = await response.text();
  if ((response.headers.get('content-type') ?? '').includes('text/event-stream')) {
    const data = text.split('\n').filter((line) => line.startsWith('data:'))
      .map((line) => line.slice(5).trim()).join('');
    return JSON.parse(data);
  }
  return JSON.parse(text);
}

let nextId = 1;

export async function rpc(target: App, method: string, params?: unknown): Promise<any> {
  const response = await post(target, { jsonrpc: '2.0', id: nextId++, method,
                                         ...(params === undefined ? {} : { params }) });
  return message(response);
}

export async function initialize(target: App, protocolVersion = '2025-06-18'): Promise<any> {
  return rpc(target, 'initialize', { protocolVersion, capabilities: {},
                                     clientInfo: { name: 'oln-test', version: '1' } });
}
