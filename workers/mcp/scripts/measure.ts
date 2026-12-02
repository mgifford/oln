/**
 * Measure CPU time, upstream requests and response sizes for each tool, cold and warm.
 *
 *   node scripts/measure.ts <directory holding a published site>
 *
 * Runs the real app in this Node process against the files in the directory, so the numbers
 * are this machine's CPU time for the server's own work, not Cloudflare's edge figures.
 * Workers Logs reports the production CPU time per request.
 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { createApp } from '../src/app.ts';

const directory = process.argv[2];
if (!directory) {
  console.error('usage: node scripts/measure.ts <site directory>');
  process.exit(2);
}
const BASE = 'https://measure.test/';
let upstreamRequests = 0;
let upstreamBytes = 0;
const fetcher: typeof fetch = async (input) => {
  upstreamRequests += 1;
  const text = readFileSync(join(directory, String(input).slice(BASE.length)), 'utf8');
  upstreamBytes += Buffer.byteLength(text);
  return new Response(text, { headers: { etag: '"x"' } });
};
const ctx = { waitUntil() {}, passThroughOnException() {} } as unknown as ExecutionContext;

const CALLS: Array<[string, Record<string, unknown>]> = [
  ['get_record', { id: 'health-open-health-stack' }],
  ['search_records', { query: 'digital public good' }],
  ['list_topics', {}],
  ['list_sources', { query: 'digitalpublicgoods' }],
  ['get_source', { id: 'src-0000000000' }],
  ['get_manifest', {}],
  ['get_neighbors', { id: 'health-open-health-stack' }],
  ['find_shared_sources', { id: 'health-open-health-stack' }],
  ['find_paths', { start: 'gdhf-2026-summary', end: 'openehr-indigenous-lineage', max_hops: 6, limit: 10 }],
  ['get_graph_metrics', {}],
];

async function call(app: ReturnType<typeof createApp>, name: string, args: Record<string, unknown>) {
  const request = new Request('http://localhost/mcp', {
    method: 'POST',
    headers: { host: 'localhost', 'content-type': 'application/json',
               accept: 'application/json, text/event-stream', 'mcp-protocol-version': '2025-06-18' },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: args } }),
  });
  const before = process.cpuUsage();
  const response = await app.fetch(request, ctx);
  const body = await response.text();
  const used = process.cpuUsage(before);
  return { cpuMs: (used.user + used.system) / 1000, bytes: Buffer.byteLength(body) };
}

const rows: string[] = ['tool | cold CPU ms | warm CPU ms (median of 20) | upstream requests (cold) | upstream KB (cold) | response bytes'];
for (const [name, args] of CALLS) {
  const app = createApp({ env: { OLN_BASE_URL: BASE }, fetch: fetcher });
  upstreamRequests = 0;
  upstreamBytes = 0;
  const cold = await call(app, name, args);
  const coldRequests = upstreamRequests;
  const coldKb = Math.round(upstreamBytes / 1024);
  const warm: number[] = [];
  for (let index = 0; index < 20; index += 1) warm.push((await call(app, name, args)).cpuMs);
  warm.sort((a, b) => a - b);
  rows.push(`${name} | ${cold.cpuMs.toFixed(1)} | ${warm[10].toFixed(2)} | ${coldRequests} | ${coldKb} | ${cold.bytes}`);
}
console.log(rows.join('\n'));
