/** HTTP routes: documentation page, health, MCP transport rules and abuse limits. */
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { CTX, app, fakeUpstream, fixtureText, initialize, post, rpc } from './helpers.ts';

function get(target: ReturnType<typeof app>, path: string, headers: Record<string, string> = {}) {
  return target.fetch(new Request(`http://localhost:8787${path}`, {
    headers: { host: 'localhost:8787', ...headers } }), CTX);
}

test('/ is a small, accessible HTML page that names the endpoint and tools', async () => {
  const response = await get(app(fakeUpstream()), '/');
  assert.equal(response.status, 200);
  assert.match(response.headers.get('content-type') ?? '', /text\/html/);
  assert.match(response.headers.get('content-security-policy') ?? '', /default-src 'none'/);
  const html = await response.text();
  assert.match(html, /<html lang="en">/);
  assert.match(html, /<title>OLN read-only MCP server<\/title>/);
  assert.match(html, /<h1>/);
  assert.match(html, /<a class="skip" href="#main">Skip to main content<\/a>/);
  assert.match(html, /<main id="main">/);
  assert.match(html, /forced-colors:active/);
  assert.match(html, /http:\/\/localhost:8787\/mcp/);
  assert.match(html, /<th scope="col">Tool<\/th>/);
  assert.match(html, /find_shared_sources/);
  assert.ok(!html.includes('<script'), 'no scripts');
  assert.ok(html.length < 12_000, `page is ${html.length} characters`);
});

test('/health reports version, upstream and the knowledge snapshot', async () => {
  const target = app(fakeUpstream());
  await rpc(target, 'tools/call', { name: 'get_record', arguments: { id: 'alpha' } });
  const response = await get(target, '/health');
  assert.equal(response.status, 200);
  const body = await response.json() as any;
  assert.equal(body.status, 'ok');
  assert.equal(body.service, 'oln-mcp');
  assert.equal(body.version, '0.7.0');
  assert.equal(body.read_only, true);
  assert.equal(body.upstream, 'https://fixture.test/oln/');
  assert.equal(body.mcp_endpoint, 'http://localhost:8787/mcp');
  assert.equal(body.snapshot.node, 'test-node');
  assert.equal(body.snapshot.record_count, 4);
  assert.match(body.snapshot.resources_sha256, /^[0-9a-f]{64}$/);
  assert.match(body.snapshot.graph_fingerprint, /^[0-9a-f]{64}$/);
  assert.equal(body.snapshot.resources_verified, true, 'resources.json matches the manifest hash');
  assert.ok(!JSON.stringify(body).match(/secret|token|password/i));
});

test('/health is 503 with a reason when the upstream is down', async () => {
  const fake = fakeUpstream();
  fake.fail = true;
  const response = await get(app(fake), '/health');
  assert.equal(response.status, 503);
  const body = await response.json() as any;
  assert.equal(body.status, 'unavailable');
  assert.match(body.error, /could not be fetched/);
});

test('/health is degraded when resources.json does not match the manifest', async () => {
  const rows = JSON.parse(fixtureText('site/resources.json'));
  rows[0].summary = 'changed after the manifest was built';
  const target = app(fakeUpstream({ 'resources.json': JSON.stringify(rows) }));
  await rpc(target, 'tools/call', { name: 'get_record', arguments: { id: rows[0].id } });
  const response = await get(target, '/health');
  assert.equal(response.status, 200);
  const body = await response.json() as any;
  assert.equal(body.status, 'degraded');
  assert.equal(body.snapshot.resources_verified, false);
});

test('MCP responses carry the same security headers as the other routes', async () => {
  const response = await post(app(fakeUpstream()), { jsonrpc: '2.0', id: 1, method: 'ping' });
  assert.equal(response.status, 200);
  assert.equal(response.headers.get('x-content-type-options'), 'nosniff');
  assert.equal(response.headers.get('referrer-policy'), 'no-referrer');
});

test('a misconfigured upstream URL is reported, not used', async () => {
  const target = app(fakeUpstream(), {}, { OLN_BASE_URL: 'http://example.org/' });
  const health = await get(target, '/health');
  assert.equal(health.status, 500);
  assert.match((await health.json() as any).error, /must use https/);
  const reply = await post(target, { jsonrpc: '2.0', id: 1, method: 'tools/list' });
  assert.equal(reply.status, 500);
});

test('unknown paths are 404 and GET on /mcp is 405 (stateless: no SSE stream)', async () => {
  const target = app(fakeUpstream());
  assert.equal((await get(target, '/admin')).status, 404);
  assert.equal((await get(target, '/mcp')).status, 405);
});

test('a browser Origin that is not allowed is refused; non-browser clients are not affected', async () => {
  const target = app(fakeUpstream());
  const refused = await post(target, { jsonrpc: '2.0', id: 1, method: 'tools/list' },
    { origin: 'https://evil.example' });
  assert.equal(refused.status, 403);
  const allowed = await initialize(target);
  assert.ok(allowed.result);
});

test('the rate limiter answers 429 with Retry-After once the per-minute budget is spent', async () => {
  const target = app(fakeUpstream(), {}, { RATE_LIMIT_PER_MINUTE: '3' });
  const headers = { 'cf-connecting-ip': '203.0.113.9' };
  for (let index = 0; index < 3; index += 1) {
    assert.equal((await post(target, { jsonrpc: '2.0', id: index, method: 'ping' }, headers)).status, 200);
  }
  const limited = await post(target, { jsonrpc: '2.0', id: 9, method: 'ping' }, headers);
  assert.equal(limited.status, 429);
  assert.ok(Number(limited.headers.get('retry-after')) > 0);
  const other = await post(target, { jsonrpc: '2.0', id: 10, method: 'ping' },
    { 'cf-connecting-ip': '203.0.113.10' });
  assert.equal(other.status, 200, 'other clients are unaffected');
});

test('protocol versions in use today are negotiated', async () => {
  for (const version of ['2025-03-26', '2025-06-18', '2025-11-25']) {
    const reply = await initialize(app(fakeUpstream()), version);
    assert.equal(reply.result.protocolVersion, version);
  }
});

test('server.json, the Server Card and /mcp/server-card are served from the published files', async () => {
  const server = {
    $schema: 'https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json',
    name: 'io.github.example/oln',
    description: 'Read-only test server',
    version: '0.7.0',
    remotes: [{ type: 'streamable-http', url: 'https://example.test/mcp' }],
  };
  const card = {
    $schema: 'https://static.modelcontextprotocol.io/schemas/v1/server-card.schema.json',
    name: 'io.github.example/oln',
    description: 'Read-only test server',
    version: '0.7.0',
    remotes: [{ type: 'streamable-http', url: 'https://example.test/mcp',
                supportedProtocolVersions: ['2024-11-05'] }],
  };
  const target = app(fakeUpstream({ 'server.json': JSON.stringify(server),
                                    'server-card.json': JSON.stringify(card) }));
  for (const path of ['/server.json', '/server-card', '/mcp/server-card']) {
    const response = await get(target, path);
    assert.equal(response.status, 200, path);
    assert.match(response.headers.get('content-type') ?? '', /application\/json/);
    const body = await response.json() as any;
    assert.equal(body.name, 'io.github.example/oln');
    assert.equal(body.remotes[0].url, 'https://example.test/mcp');
  }
  const postResponse = await target.fetch(new Request('http://localhost:8787/server.json', {
    method: 'POST', headers: { host: 'localhost:8787' } }), CTX);
  assert.equal(postResponse.status, 405);
});
