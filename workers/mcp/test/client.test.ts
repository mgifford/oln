/**
 * The official MCP client against the app, in both protocol eras the SDK serves: the current
 * stateless revision (2026-07-28) and the 2025 era most clients still use. Also the
 * Cloudflare Rate Limiting binding and its fallback.
 */
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import { TOOLS } from '../src/contract.ts';
import { CTX, app, fakeUpstream, post } from './helpers.ts';

function connectedClient(target: ReturnType<typeof app>, pin?: string) {
  const client = new Client({ name: 'oln-test', version: '1.0.0' },
    pin ? { versionNegotiation: { mode: { pin } } } : undefined);
  const transport = new StreamableHTTPClientTransport(new URL('http://localhost:8787/mcp'), {
    fetch: (input, init) => {
      const request = new Request(input, init);
      const headers = new Headers(request.headers);
      headers.set('host', 'localhost:8787');
      return target.fetch(new Request(request, { headers }), CTX);
    },
  });
  return { client, transport };
}

for (const [era, pin, expected] of [['2025 era (default client)', undefined, '2025-11-25'],
                                    ['current 2026-07-28 era', '2026-07-28', '2026-07-28']] as const) {
  test(`official client, ${era}: discovery, a tool call, a refusal and a resource`, async () => {
    const { client, transport } = connectedClient(app(fakeUpstream()), pin);
    await client.connect(transport);
    assert.equal(client.getNegotiatedProtocolVersion(), expected);
    assert.equal(client.getServerVersion()?.name, 'oln');
    const { tools } = await client.listTools();
    assert.deepEqual(tools.map((tool) => tool.name), TOOLS.map((tool) => tool.name));
    const result = await client.callTool({ name: 'search_records', arguments: { query: 'FHIR' } });
    const hits = JSON.parse((result.content as Array<{ text: string }>)[0].text);
    assert.deepEqual(hits.map((hit: { id: string }) => hit.id), ['alpha']);
    await assert.rejects(client.callTool({ name: 'get_record', arguments: { id: 'secret' } }),
      /no approved public record 'secret'/);
    const llms = await client.readResource({ uri: 'oln://llms.txt' });
    assert.match((llms.contents[0] as { text: string }).text, /resources\.json/);
    await client.close();
  });
}

test('the Cloudflare rate-limit binding is used when present, keyed by client address', async () => {
  const keys: string[] = [];
  let allow = true;
  const binding = { limit: async ({ key }: { key: string }) => { keys.push(key); return { success: allow }; } };
  const target = app(fakeUpstream(), {}, {});
  const bound = (await import('../src/app.ts')).createApp({
    env: { OLN_BASE_URL: 'https://fixture.test/oln/', MCP_RATE_LIMITER: binding as unknown as RateLimit },
    fetch: fakeUpstream().fetch,
  });
  const headers = { 'cf-connecting-ip': '198.51.100.7' };
  assert.equal((await post(bound, { jsonrpc: '2.0', id: 1, method: 'ping' }, headers)).status, 200);
  allow = false;
  const limited = await post(bound, { jsonrpc: '2.0', id: 2, method: 'ping' }, headers);
  assert.equal(limited.status, 429);
  assert.equal(limited.headers.get('retry-after'), '60');
  assert.deepEqual(keys, ['198.51.100.7', '198.51.100.7']);
  assert.equal((await post(target, { jsonrpc: '2.0', id: 3, method: 'ping' })).status, 200);
});

test('if the rate-limit binding fails, the fallback limiter keeps the service up', async () => {
  const broken = { limit: async () => { throw new Error('binding unavailable'); } };
  const target = (await import('../src/app.ts')).createApp({
    env: { OLN_BASE_URL: 'https://fixture.test/oln/', MCP_RATE_LIMITER: broken as unknown as RateLimit,
           RATE_LIMIT_PER_MINUTE: '2' },
    fetch: fakeUpstream().fetch,
  });
  const headers = { 'cf-connecting-ip': '198.51.100.8' };
  assert.equal((await post(target, { jsonrpc: '2.0', id: 1, method: 'ping' }, headers)).status, 200);
  assert.equal((await post(target, { jsonrpc: '2.0', id: 2, method: 'ping' }, headers)).status, 200);
  assert.equal((await post(target, { jsonrpc: '2.0', id: 3, method: 'ping' }, headers)).status, 429);
});
