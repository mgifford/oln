#!/usr/bin/env node
/**
 * An independent MCP client's bounded investigation of a question, using only the general
 * tools. It searches for each term, reads the records found, follows record neighbours for a
 * limited number of hops, collects shared sources, and looks for short paths between the first
 * record found for each term. It prints a JSON transcript; it does not answer the question.
 *
 * This is deliberately generic: no term, record id or expected answer is built in. A person or
 * a model reads the transcript and answers, citing the record and source URLs it contains.
 *
 *   node scripts/investigate.mjs <origin> "term one" "term two" [--follow=1] [--max-records=40]
 */
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';

const args = process.argv.slice(2);
const options = { follow: 1, maxRecords: 40, lean: false };
const terms = [];
for (const arg of args) {
  const match = arg.match(/^--(follow|max-records)=(\d+)$/);
  if (match) {
    options[match[1] === 'follow' ? 'follow' : 'maxRecords'] = Number(match[2]);
  } else if (arg === '--lean') {
    options.lean = true;
  } else if (arg.startsWith('--')) {
    console.error(`unknown option ${arg}`);
    process.exit(2);
  } else {
    terms.push(arg);
  }
}
const origin = terms.shift();
if (!origin || !terms.length) {
  console.error('usage: node scripts/investigate.mjs <origin> <search term> [more terms...] ' +
    '[--follow=1] [--max-records=40]');
  process.exit(2);
}
if (!/^https?:\/\//.test(origin)) {
  console.error('origin must start with http:// or https://');
  process.exit(2);
}

async function health() {
  try {
    const response = await fetch(`${origin.replace(/\/+$/, '')}/health`);
    return await response.json();
  } catch (error) {
    return { error: String(error?.message ?? error) };
  }
}
const client = new Client({ name: 'oln-investigate', version: '1.0.0' });
const startHealth = await health();
const started = Date.now();
const startedAt = new Date(started).toISOString();
let calls = 0;
const timings = {};
const bytes = {};

async function call(name, toolArgs) {
  calls += 1;
  const begin = performance.now();
  try {
    const result = await client.callTool({ name, arguments: toolArgs });
    timings[name] = (timings[name] ?? 0) + (performance.now() - begin);
    const text = result.content?.find((item) => item.type === 'text')?.text;
    const size = text === undefined ? JSON.stringify(result).length : Buffer.byteLength(text);
    bytes[name] = (bytes[name] ?? 0) + size;
    return text === undefined ? result : JSON.parse(text);
  } catch (error) {
    return { error: String(error?.message ?? error) };
  }
}

await client.connect(new StreamableHTTPClientTransport(new URL(`${origin.replace(/\/+$/, '')}/mcp`)));
const server = client.getServerVersion();
const transcript = {
  origin,
  server,
  terms,
  options,
  searches: {},
  records: {},
  layers: [],
  neighbors: {},
  shared_sources: {},
  paths: [],
  graph: null,
  errors: [],
  calls: 0,
  elapsed_ms: 0,
  tool_ms: {},
};

const byTerm = {};
for (const term of terms) {
  const hits = await call('search_records', { query: term, limit: 50 });
  if (!Array.isArray(hits)) {
    transcript.errors.push({ term, search: hits });
    byTerm[term] = [];
    continue;
  }
  byTerm[term] = hits.map((hit) => hit.id);
  transcript.searches[term] = byTerm[term];
}

const seen = new Set();
let frontier = [...new Set(Object.values(byTerm).flat())];
for (let depth = 0; depth <= options.follow; depth += 1) {
  const layer = [];
  for (const id of frontier) {
    if (seen.has(id) || Object.keys(transcript.records).length >= options.maxRecords) continue;
    seen.add(id);
    const record = await call('get_record', { id });
    if (record?.error) {
      transcript.errors.push({ id, get_record: record });
      continue;
    }
    transcript.records[id] = record;
    layer.push(id);
  }
  transcript.layers.push({ depth, ids: layer });
  const next = [];
  for (const id of layer) {
    if (options.lean) continue;
    const neighbours = await call('get_neighbors', { id, limit: 100 });
    transcript.neighbors[id] = neighbours;
    if (Array.isArray(neighbours)) {
      for (const item of neighbours) {
        if (item.type === 'record' && !seen.has(item.id)) next.push(item.id.split(':').pop());
      }
    }
    transcript.shared_sources[id] = await call('find_shared_sources', { id });
  }
  frontier = options.lean ? [] : next;
}

const firsts = [...new Set(Object.values(byTerm).map((ids) => ids[0]).filter(Boolean))];
let pairs = 0;
for (let i = 0; i < firsts.length && pairs < 12; i += 1) {
  for (let j = i + 1; j < firsts.length && pairs < 12; j += 1) {
    if (firsts[i] === firsts[j]) continue;
    pairs += 1;
    const paths = await call('find_paths', { start: firsts[i], end: firsts[j], max_hops: 4, limit: 3 });
    transcript.paths.push({ from: firsts[i], to: firsts[j], paths });
  }
}
transcript.graph = await call('get_graph_metrics', {});
const endHealth = await health();
const finished = Date.now();
const startSnapshot = startHealth?.snapshot?.id ?? null;
const endSnapshot = endHealth?.snapshot?.id ?? null;
transcript.started_at = startedAt;
transcript.finished_at = new Date(finished).toISOString();
transcript.identity = {
  service: startHealth?.service,
  version: startHealth?.version,
  node: startHealth?.snapshot?.node,
  transport: startHealth?.transport,
  mcp_endpoint: startHealth?.mcp_endpoint,
};
transcript.snapshot = {
  start: startSnapshot,
  end: endSnapshot,
  graph_fingerprint: startHealth?.snapshot?.graph_fingerprint,
  resources_sha256: startHealth?.snapshot?.resources_sha256,
  resources_verified: startHealth?.snapshot?.resources_verified,
  changed: startSnapshot !== endSnapshot,
  snapshots_used: [...new Set([startSnapshot, endSnapshot].filter(Boolean))],
};
transcript.calls = calls;
transcript.bytes_by_tool = Object.fromEntries(Object.entries(bytes).sort());
transcript.bytes_total = Object.values(bytes).reduce((sum, value) => sum + value, 0);
transcript.elapsed_ms = finished - started;
transcript.tool_ms = Object.fromEntries(Object.entries(timings)
  .map(([name, ms]) => [name, Math.round(ms)]));
await client.close();
console.log(JSON.stringify(transcript, null, 1));
