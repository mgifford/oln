#!/usr/bin/env node
/**
 * An independent client's exploration of a question, using only the general tools.
 *
 * It searches for each term given, reads every record found, follows graph neighbours,
 * looks for paths between the records found for different terms, and lists the sources the
 * records share. It prints a JSON transcript of what it retrieved; it does not answer the
 * question. A person or a model reads the transcript and answers, citing record URLs.
 *
 *   node scripts/explore.mjs <origin> "term one" "term two" ...
 */
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';

const [origin, ...terms] = process.argv.slice(2);
if (!origin || !terms.length) {
  console.error('usage: node scripts/explore.mjs <origin> <search term> [more terms...]');
  process.exit(2);
}

const client = new Client({ name: 'oln-explore', version: '1.0.0' });
await client.connect(new StreamableHTTPClientTransport(new URL(`${origin.replace(/\/+$/, '')}/mcp`)));
let calls = 0;
async function call(name, args) {
  calls += 1;
  try {
    const result = await client.callTool({ name, arguments: args });
    return JSON.parse(result.content[0].text);
  } catch (error) {
    return { error: String(error?.message ?? error) };
  }
}

const transcript = { origin, terms, searches: {}, records: {}, neighbors: {}, shared_sources: {}, paths: [] };
const byTerm = {};
for (const term of terms) {
  const hits = await call('search_records', { query: term, limit: 50 });
  transcript.searches[term] = Array.isArray(hits) ? hits.map((hit) => hit.id) : hits;
  byTerm[term] = Array.isArray(hits) ? hits.map((hit) => hit.id) : [];
}
const ids = [...new Set(Object.values(byTerm).flat())];
for (const id of ids) {
  const record = await call('get_record', { id });
  transcript.records[id] = {
    title: record.title,
    type: record.type,
    event: record.event,
    verification: record.verification,
    verification_note: record.verification_note,
    summary: record.summary,
    notes: record.notes,
    claims: record.claims,
    evidence: record.evidence,
    sources: (record.sources ?? []).map((source) => ({ url: source.url, title: source.title,
                                                        position: source.position, revision: source.revision })),
    related: record.related,
    next_steps: record.next_steps,
    url: `record ${id}`,
  };
  transcript.neighbors[id] = (await call('get_neighbors', { id, limit: 100 }))
    .filter?.((item) => item.type === 'record').map((item) => `${item.relationship}/${item.direction}: ${item.id}`);
  transcript.shared_sources[id] = await call('find_shared_sources', { id });
}
const termList = Object.keys(byTerm);
for (let i = 0; i < termList.length; i += 1) {
  for (let j = i + 1; j < termList.length; j += 1) {
    const start = byTerm[termList[i]][0];
    const end = byTerm[termList[j]][0];
    if (!start || !end || start === end) continue;
    const paths = await call('find_paths', { start, end, max_hops: 4, limit: 3 });
    transcript.paths.push({ from: start, to: end, paths: Array.isArray(paths)
      ? paths.map((path) => path.map((step) => `${step.from} -[${step.edge.type}${step.direction ? ' reverse' : ''}]-> ${step.to}`))
      : paths });
  }
}
transcript.graph = await call('get_graph_metrics', {});
transcript.calls = calls;
await client.close();
console.log(JSON.stringify(transcript, null, 1));
