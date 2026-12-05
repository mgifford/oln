#!/usr/bin/env node
/**
 * Verify a running server with the official MCP client: health, initialization, tool
 * discovery and a few real tool calls. Exits non-zero on any failure.
 *
 *   node scripts/verify.mjs https://oln-mcp.<account>.workers.dev
 *   node scripts/verify.mjs http://localhost:8787
 */
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';

const origin = (process.argv[2] ?? '').replace(/\/+$/, '');
if (!/^https?:\/\//.test(origin)) {
  console.error('usage: node scripts/verify.mjs <origin of the server, e.g. https://oln-mcp.example.workers.dev>');
  process.exit(2);
}

const EXPECTED_TOOLS = ['search_records', 'get_record', 'list_records', 'recent_changes',
  'list_topics', 'list_sources', 'get_source', 'get_manifest', 'get_neighbors', 'find_paths',
  'find_shared_sources', 'get_graph_metrics'];

function check(condition, message) {
  if (!condition) throw new Error(message);
  console.log(`ok  ${message}`);
}

const timings = {};
async function timed(label, run) {
  const started = performance.now();
  const result = await run();
  timings[label] = Math.round(performance.now() - started);
  return result;
}

const health = await timed('health', async () => {
  const response = await fetch(`${origin}/health`);
  return { status: response.status, body: await response.json() };
});
check(health.status === 200, `/health answers 200 (status: ${health.body.status})`);
check(health.body.read_only === true, '/health says the service is read-only');
console.log(`    upstream ${health.body.upstream}`);
console.log(`    snapshot ${health.body.snapshot?.id} (${health.body.snapshot?.record_count} records)`);

const page = await fetch(`${origin}/`);
check(page.status === 200 && (page.headers.get('content-type') ?? '').includes('text/html'), '/ serves the documentation page');

const client = new Client({ name: 'oln-verify', version: '1.0.0' });
await timed('initialize', () => client.connect(new StreamableHTTPClientTransport(new URL(`${origin}/mcp`))));
const info = client.getServerVersion();
check(info?.name === 'oln', `initialized with server ${info?.name} ${info?.version}`);

const { tools } = await timed('tools/list', () => client.listTools());
const names = tools.map((tool) => tool.name);
check(names.length === EXPECTED_TOOLS.length && EXPECTED_TOOLS.every((name) => names.includes(name)),
  `tools/list offers all ${EXPECTED_TOOLS.length} tools`);

const metrics = await timed('get_graph_metrics', () => client.callTool({ name: 'get_graph_metrics', arguments: {} }));
const parsed = JSON.parse(metrics.content[0].text);
check(typeof parsed.fingerprint === 'string' && parsed.fingerprint.length === 64, `get_graph_metrics returns a fingerprint (${parsed.metrics.records} records)`);
check(parsed.fingerprint === health.body.snapshot?.graph_fingerprint, 'tool and /health report the same snapshot');

const search = await timed('search_records', () => client.callTool({ name: 'search_records',
  arguments: { query: 'openEHR FHIR', limit: 3 } }));
const hits = JSON.parse(search.content[0].text);
check(Array.isArray(hits) && hits.length > 0 && hits.length <= 3,
  `search_records finds the openEHR/FHIR question (${hits.length} results)`);
check(hits.every((hit) => typeof hit.url === 'string' && hit.url.includes('/records/')),
  'search results carry canonical record URLs');
if (hits.length) {
  const record = await timed('get_record', () => client.callTool({ name: 'get_record', arguments: { id: hits[0].id } }));
  const payload = JSON.parse(record.content[0].text);
  check(payload.id === hits[0].id, `get_record returns ${hits[0].id}`);
  check(typeof payload.url === 'string' && payload.url.includes('/records/'),
    'get_record returns a canonical record URL');
  check(typeof payload.citation?.text === 'string' && payload.citation.text.length > 0,
    'get_record returns citation text');
  check(payload.snapshot === health.body.snapshot?.id, 'get_record carries the current snapshot');
}

const list = await timed('list_records', () => client.callTool({ name: 'list_records',
  arguments: { type: 'project', limit: 3 } }));
check(Array.isArray(JSON.parse(list.content[0].text)), 'list_records returns a list');
const changes = await timed('recent_changes', () => client.callTool({ name: 'recent_changes',
  arguments: { limit: 3 } }));
check(Array.isArray(JSON.parse(changes.content[0].text)), 'recent_changes returns a list');

let refused = false;
try {
  await client.callTool({ name: 'get_record', arguments: { id: 'no-such-record-xyz' } });
} catch (error) {
  refused = /no approved public record/.test(String(error?.message ?? error));
}
check(refused, 'a missing record is refused with a clear error');

const llms = await timed('resources/read', () => client.readResource({ uri: 'oln://llms.txt' }));
check(llms.contents[0].text.includes('resources.json'), 'resources/read returns llms.txt');

const serverJson = await fetch(`${origin}/server.json`);
check(serverJson.status === 200, '/server.json answers 200');
const registry = await serverJson.json();
check(Array.isArray(registry.remotes) && registry.remotes[0]?.type === 'streamable-http',
  '/server.json advertises the streamable-http remote');
const serverCard = await fetch(`${origin}/server-card`);
check(serverCard.status === 200 && (await serverCard.json()).name === registry.name,
  '/server-card agrees with /server.json');

await client.close();
console.log(`\nwall-clock ms from this client (network included): ${JSON.stringify(timings)}`);
console.log('verified');
