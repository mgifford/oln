/**
 * Reads a node's published files, and nothing else.
 *
 * The upstream is one base URL fixed by configuration. Only the files in FILES can be
 * requested under it, so no client input ever becomes a URL (no SSRF). Each file is cached
 * in the isolate, revalidated with its ETag or Last-Modified after `ttlMs`, and parsed at
 * most once per version. If the upstream fails, a copy no older than `maxStaleMs` is served
 * and the cache is reported as stale; without one, an UpstreamError is raised.
 */

export const FILES = {
  federation: 'federation.json',
  resources: 'resources.json',
  claims: 'claims.json',
  synonyms: 'search-synonyms.json',
  sources: 'sources.json',
  collections: 'collections.json',
  topics: 'topics.json',
  snapshot: 'snapshot.json',
  serverJson: 'server.json',
  serverCard: 'server-card.json',
  llms: 'llms.txt',
  graphManifest: 'graph/manifest.json',
  nodes: 'graph/nodes.json',
  edges: 'graph/edges.json',
  metrics: 'graph/metrics.json',
} as const;

export type FileKey = keyof typeof FILES;

export class UpstreamError extends Error {}

export interface UpstreamOptions {
  baseUrl: string;
  fetch?: typeof fetch;
  /** How long a cached file is used before it is revalidated. */
  ttlMs?: number;
  /** How long a cached file may still be served while the upstream is failing. */
  maxStaleMs?: number;
  timeoutMs?: number;
  /** Largest file accepted, in bytes. */
  maxBytes?: number;
  now?: () => number;
}

interface Entry {
  text: string;
  etag?: string;
  lastModified?: string;
  sha256?: string;
  parsed?: unknown;
  checkedAt: number;
  fetchedAt: number;
  stale: boolean;
}

const LOCAL_HOSTS = new Set(['localhost', '127.0.0.1', '[::1]']);

/** Validate the configured base URL; https only, except plain http to this machine. */
export function validateBaseUrl(raw: string | undefined): URL {
  if (!raw) throw new Error('OLN_BASE_URL is not set');
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new Error('OLN_BASE_URL is not a valid URL');
  }
  const local = LOCAL_HOSTS.has(url.hostname);
  if (url.protocol !== 'https:' && !(url.protocol === 'http:' && local)) {
    throw new Error('OLN_BASE_URL must use https (plain http is allowed for localhost only)');
  }
  if (url.username || url.password) throw new Error('OLN_BASE_URL must not contain credentials');
  if (url.search || url.hash) throw new Error('OLN_BASE_URL must not have a query or fragment');
  if (!url.pathname.endsWith('/')) url.pathname += '/';
  return url;
}

export class Upstream {
  readonly base: URL;
  readonly ttlMs: number;
  readonly maxStaleMs: number;
  private readonly fetcher: typeof fetch;
  private readonly timeoutMs: number;
  private readonly maxBytes: number;
  private readonly now: () => number;
  private readonly cache = new Map<FileKey, Entry>();
  private readonly inflight = new Map<FileKey, Promise<Entry>>();
  readonly stats = { requests: 0, notModified: 0, bytes: 0, failures: 0, staleServed: 0 };

  constructor(options: UpstreamOptions) {
    this.base = validateBaseUrl(options.baseUrl);
    this.fetcher = options.fetch ?? ((input, init) => fetch(input, init));
    this.ttlMs = options.ttlMs ?? 300_000;
    this.maxStaleMs = options.maxStaleMs ?? 3_600_000;
    this.timeoutMs = options.timeoutMs ?? 8_000;
    this.maxBytes = options.maxBytes ?? 5_000_000;
    this.now = options.now ?? Date.now;
  }

  url(key: FileKey): string {
    return new URL(FILES[key], this.base).toString();
  }

  async text(key: FileKey): Promise<string> {
    return (await this.entry(key)).text;
  }

  async json<T>(key: FileKey): Promise<T> {
    const entry = await this.entry(key);
    if (entry.parsed === undefined) {
      try {
        entry.parsed = JSON.parse(entry.text);
      } catch {
        throw new UpstreamError(`upstream ${FILES[key]} is not valid JSON`);
      }
    }
    return entry.parsed as T;
  }

  /** SHA-256 of a cached file's bytes, computed once per version; undefined if not cached. */
  async sha256(key: FileKey): Promise<string | undefined> {
    const entry = this.cache.get(key);
    if (!entry) return undefined;
    if (!entry.sha256) {
      const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(entry.text));
      entry.sha256 = [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('');
    }
    return entry.sha256;
  }

  cacheStatus(): Array<{ file: string; etag?: string; age_seconds: number;
                        checked_seconds: number; stale: boolean }> {
    const now = this.now();
    return [...this.cache.entries()].map(([key, entry]) => ({
      file: FILES[key],
      ...(entry.etag ? { etag: entry.etag } : {}),
      age_seconds: Math.round((now - entry.fetchedAt) / 1000),
      checked_seconds: Math.round((now - entry.checkedAt) / 1000),
      stale: entry.stale,
    }));
  }

  private entry(key: FileKey): Promise<Entry> {
    const cached = this.cache.get(key);
    if (cached && !cached.stale && this.now() - cached.checkedAt < this.ttlMs) {
      return Promise.resolve(cached);
    }
    const pending = this.inflight.get(key);
    if (pending) return pending;
    const request = this.refresh(key, cached).finally(() => this.inflight.delete(key));
    this.inflight.set(key, request);
    return request;
  }

  private async refresh(key: FileKey, cached: Entry | undefined): Promise<Entry> {
    const headers: Record<string, string> = { accept: 'application/json, text/plain' };
    if (cached?.etag) headers['if-none-match'] = cached.etag;
    else if (cached?.lastModified) headers['if-modified-since'] = cached.lastModified;
    try {
      this.stats.requests += 1;
      const response = await this.fetcher(this.url(key), {
        headers,
        redirect: 'manual',
        signal: AbortSignal.timeout(this.timeoutMs),
      });
      if (response.status === 304 && cached) {
        this.stats.notModified += 1;
        cached.checkedAt = this.now();
        cached.stale = false;
        return cached;
      }
      if (response.status !== 200) {
        throw new UpstreamError(`upstream ${FILES[key]} answered HTTP ${response.status}`);
      }
      const declared = Number(response.headers.get('content-length') ?? '0');
      if (declared > this.maxBytes) {
        throw new UpstreamError(`upstream ${FILES[key]} is larger than ${this.maxBytes} bytes`);
      }
      const text = await response.text();
      if (text.length > this.maxBytes) {
        throw new UpstreamError(`upstream ${FILES[key]} is larger than ${this.maxBytes} bytes`);
      }
      this.stats.bytes += text.length;
      const now = this.now();
      const entry: Entry = {
        text,
        etag: response.headers.get('etag') ?? undefined,
        lastModified: response.headers.get('last-modified') ?? undefined,
        checkedAt: now,
        fetchedAt: now,
        stale: false,
      };
      this.cache.set(key, entry);
      return entry;
    } catch (error) {
      this.stats.failures += 1;
      if (cached && this.now() - cached.checkedAt < this.maxStaleMs) {
        this.stats.staleServed += 1;
        cached.stale = true;
        return cached;
      }
      const reason = error instanceof UpstreamError ? error.message
        : `upstream ${FILES[key]} could not be fetched`;
      throw new UpstreamError(reason);
    }
  }
}
