#!/usr/bin/env node
/**
 * Verify a running server with the official MCP client: health, initialization, tool
 * discovery and a few real tool calls. Exits non-zero on any failure.
 *
 *   node scripts/verify.mjs https://oln-mcp.<account>.workers.dev
 *   node scripts/verify.mjs http://localhost:8787
 */
import { readFileSync } from 'node:fs';
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';

const flags = process.argv.slice(2).filter((arg) => arg.startsWith('--'));
const positional = process.argv.slice(2).filter((arg) => !arg.startsWith('--'));
const origin = (positional[0] ?? '').replace(/\/+$/, '');
const expected = {};
for (const flag of flags) {
  const [key, value] = flag.replace(/^--/, '').split('=');
  if (!key || value === undefined) {
    console.error(`usage: unkown option ${flag}`);
    process.exit(2);
  }
  expected[key] = value;
}
if (!/^https?:\/\//.test(origin)) {
  console.error('usage: node scripts/verify.mjs <origin of the server, e.g. https://oln-mcp.example.workers.dev>');
  process.exit(2);
}

// Expected tools come from the shared contract, so a server behind the repository fails here
// rather than looking healthy because the script hard-codes an older list.
const CONTRACT = JSON.parse(readFileSync(new URL('../../../schemas/mcp-tools.json', import.meta.url),
  'utf8'));
const EXPECTED_TOOLS = CONTRACT.tools.map((tool) => tool.name);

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
const node = health.body.snapshot?.node;
const snapshot = health.body.snapshot?.id;
console.log(`    endpoint ${origin}/mcp`);
console.log(`    service ${health.body.service} ${health.body.version} (${health.body.transport})`);
console.log(`    upstream ${health.body.upstream}`);
console.log(`    node ${node}, snapshot ${snapshot} (${health.body.snapshot?.record_count} records)`);
console.log(`    graph ${String(health.body.snapshot?.graph_fingerprint ?? '').slice(0, 16)}`);
if (expected['expect-node']) {
  check(node === expected['expect-node'],
    `node is ${expected['expect-node']} (got ${node})`);
}
if (expected['expect-version']) {
  check(health.body.version === expected['expect-version'],
    `version is ${expected['expect-version']} (got ${health.body.version})`);
}

const page = await fetch(`${origin}/`);
check(page.status === 200 && (page.headers.get('content-type') ?? '').includes('text/html'), '/ serves the documentation page');

// The MCP client does not expose the negotiated protocol version, so ask for it once.
async function negotiatedProtocol() {
  try {
    const response = await fetch(`${origin}/mcp`, {
      method: 'POST',
      headers: { 'content-type': 'application/json',
                 accept: 'application/json, text/event-stream' },
      body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'initialize',
        params: { protocolVersion: '2025-06-18', capabilities: {},
                  clientInfo: { name: 'oln-verify', version: '1.0.0' } } }),
    });
    const body = await response.text();
    const line = body.split('\n').find((item) => item.startsWith('data: ')) ?? body;
    return JSON.parse(line.replace(/^data: /, '')).result?.protocolVersion ?? 'unknown';
  } catch {
    return 'unknown';
  }
}
const protocol = await negotiatedProtocol();
console.log(`    protocol ${protocol}`);
if (expected['expect-protocol'] && protocol !== 'unknown') {
  check(protocol === expected['expect-protocol'],
    `protocol is ${expected['expect-protocol']} (got ${protocol})`);
}

const client = new Client({ name: 'oln-verify', version: '1.0.0' });
await timed('initialize', () => client.connect(new StreamableHTTPClientTransport(new URL(`${origin}/mcp`))));
const info = client.getServerVersion();
check(info?.name === 'oln', `initialized with server ${info?.name} ${info?.version}`);

const { tools } = await timed('tools/list', () => client.listTools());
const names = tools.map((tool) => tool.name);
const missing = EXPECTED_TOOLS.filter((name) => !names.includes(name));
check(names.length === EXPECTED_TOOLS.length && missing.length === 0,
  `tools/list offers all ${EXPECTED_TOOLS.length} tools`
  + (missing.length ? `; missing ${missing.join(', ')} (the server is behind the contract)` : ''));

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
