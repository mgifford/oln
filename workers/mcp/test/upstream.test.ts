/** The upstream reader: allowlisted files only, caching, revalidation and failures. */
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { FILES, Upstream, UpstreamError, validateBaseUrl } from '../src/upstream.ts';
import { BASE, app, fakeUpstream, rpc } from './helpers.ts';

function clock(start = 1_000_000) {
  let now = start;
  return { now: () => now, advance: (ms: number) => { now += ms; } };
}

test('base URL: https only, no credentials, query or fragment', () => {
  assert.equal(validateBaseUrl('https://example.org/oln').toString(), 'https://example.org/oln/');
  assert.equal(validateBaseUrl('http://localhost:8000/').toString(), 'http://localhost:8000/');
  assert.equal(validateBaseUrl('http://127.0.0.1:8000/site/').toString(), 'http://127.0.0.1:8000/site/');
  for (const bad of ['http://example.org/', 'https://user:pass@example.org/', 'https://example.org/?x=1',
                     'https://example.org/#x', 'ftp://example.org/', 'file:///etc/passwd', 'not a url', '']) {
    assert.throws(() => validateBaseUrl(bad), Error, bad);
  }
});

test('only the published files under the base URL are ever requested', async () => {
  const fake = fakeUpstream();
  const target = app(fake);
  for (const [name, args] of [['search_records', { query: 'a' }], ['get_record', { id: '../../secret' }],
    ['get_source', { id: 'https://evil.example/' }], ['get_neighbors', { id: 'oln:x:record:../../etc' }],
    ['find_paths', { start: 'http://169.254.169.254/', end: 'alpha' }], ['get_graph_metrics', {}],
    ['list_sources', {}], ['get_manifest', {}], ['list_topics', {}]] as const) {
    await rpc(target, 'tools/call', { name, arguments: args });
  }
  for (const uri of ['oln://llms.txt', 'oln://resources.json', 'oln://sources.json',
                     'oln://federation.json', 'oln://../../etc/passwd', 'https://evil.example/']) {
    await rpc(target, 'resources/read', { uri });
  }
  const allowed = new Set(Object.values(FILES).map((name) => BASE + name));
  assert.ok(fake.log.length > 0);
  for (const entry of fake.log) assert.ok(allowed.has(entry.url), entry.url);
});

test('a record lookup does not load the graph, and a graph query does not load the records', async () => {
  const fake = fakeUpstream();
  const target = app(fake);
  await rpc(target, 'tools/call', { name: 'get_record', arguments: { id: 'alpha' } });
  assert.deepEqual(fake.log.map((entry) => entry.url),
    [BASE + 'resources.json', BASE + 'federation.json']);
  fake.log.length = 0;
  await rpc(target, 'tools/call', { name: 'get_neighbors', arguments: { id: 'alpha' } });
  assert.deepEqual(fake.log.map((entry) => entry.url).sort(),
    [BASE + 'graph/edges.json', BASE + 'graph/manifest.json', BASE + 'graph/nodes.json']);
});

test('files are cached for the TTL, then revalidated with If-None-Match', async () => {
  const time = clock();
  const fake = fakeUpstream();
  const upstream = new Upstream({ baseUrl: BASE, fetch: fake.fetch, now: time.now, ttlMs: 60_000 });
  const first = await upstream.json('resources');
  await upstream.json('resources');
  assert.equal(fake.log.length, 1, 'served from cache within the TTL');
  time.advance(61_000);
  const second = await upstream.json('resources');
  assert.equal(fake.log.length, 2);
  assert.ok(fake.log[1].headers['if-none-match'], 'conditional request after the TTL');
  assert.equal(upstream.stats.notModified, 1);
  assert.equal(second, first, '304 reuses the parsed copy');
});

test('a changed file replaces the cached copy (cache invalidation)', async () => {
  const time = clock();
  const fake = fakeUpstream();
  const upstream = new Upstream({ baseUrl: BASE, fetch: fake.fetch, now: time.now, ttlMs: 60_000 });
  const before = await upstream.json<Array<{ id: string }>>('resources');
  const changed = JSON.parse(fake.files.get('resources.json') as string);
  changed.push({ id: 'epsilon', title: 'New', review_status: 'approved', topics: [], sources: [] });
  fake.files.set('resources.json', JSON.stringify(changed));
  time.advance(61_000);
  const after = await upstream.json<Array<{ id: string }>>('resources');
  assert.notEqual(after, before);
  assert.ok(after.some((row) => row.id === 'epsilon'));
});

test('concurrent requests for one file share a single upstream fetch', async () => {
  const fake = fakeUpstream();
  const upstream = new Upstream({ baseUrl: BASE, fetch: fake.fetch });
  await Promise.all([upstream.text('llms'), upstream.text('llms'), upstream.text('llms')]);
  assert.equal(fake.log.length, 1);
});

test('when the upstream fails, a recent copy is served and marked stale', async () => {
  const time = clock();
  const fake = fakeUpstream();
  const upstream = new Upstream({ baseUrl: BASE, fetch: fake.fetch, now: time.now, ttlMs: 60_000,
                                  maxStaleMs: 600_000 });
  await upstream.text('federation');
  fake.fail = true;
  time.advance(120_000);
  assert.ok(await upstream.text('federation'));
  assert.ok(upstream.cacheStatus().every((entry) => entry.stale));
  time.advance(600_000);
  await assert.rejects(upstream.text('federation'), UpstreamError);
});

test('an upstream outage with nothing cached gives a clear tool error', async () => {
  const fake = fakeUpstream();
  fake.fail = true;
  const reply = await rpc(app(fake), 'tools/call', { name: 'get_record', arguments: { id: 'alpha' } });
  assert.equal(reply.error.code, -32603);
  assert.match(reply.error.message, /resources\.json could not be fetched; the knowledge source is unavailable/);
});

test('an upstream HTTP error is reported, not passed through', async () => {
  const fake = fakeUpstream();
  fake.failWith = 500;
  const reply = await rpc(app(fake), 'tools/call', { name: 'list_topics', arguments: {} });
  assert.equal(reply.error.code, -32603);
  assert.match(reply.error.message, /answered HTTP 500/);
});

test('redirects are not followed, and oversized or invalid files are refused', async () => {
  const redirect = new Upstream({ baseUrl: BASE, fetch: async () =>
    new Response(null, { status: 302, headers: { location: 'https://evil.example/' } }) });
  await assert.rejects(redirect.text('llms'), /HTTP 302/);
  const big = new Upstream({ baseUrl: BASE, maxBytes: 10, fetch: async () =>
    new Response('x'.repeat(100)) });
  await assert.rejects(big.text('llms'), /larger than 10 bytes/);
  const invalid = new Upstream({ baseUrl: BASE, fetch: async () => new Response('{not json') });
  await assert.rejects(invalid.json('federation'), /not valid JSON/);
});
