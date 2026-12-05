/**
 * The MCP tools and resources, answered from the node's published files.
 *
 * Each tool reads only the files it needs: a record lookup never loads the graph, and a
 * graph query never loads the records. Results follow core/mcp_server.py field for field.
 */
import {
  INTERNAL_ERROR, INVALID_PARAMS, LIMITS, ToolError, bounded, checkArguments, compact, intArg,
  pyRepr,
} from './contract.ts';
import { findPaths, neighbors, resolve, sharedSources } from './graph.ts';
import type { Graph, GraphEdge, GraphNode } from './graph.ts';
import type { Upstream } from './upstream.ts';

interface PublicRecord {
  id: string;
  title?: string;
  summary?: string;
  notes?: string;
  topics?: string[];
  type?: string;
  verification?: string;
  review_status?: string;
  question_status?: string;
  updated_at?: string;
  captured_at?: string;
  visibility?: string;
  [key: string]: unknown;
}

interface SourceEntry {
  id: string;
  url: string;
  titles: string[];
  cited_by: string[];
}

interface Maintainer { name?: string; url?: string }

interface Federation {
  url?: string;
  name?: string;
  maintainer?: Maintainer | string;
  snapshot_id?: string;
  [key: string]: unknown;
}

/**
 * Approved records only. The published resources.json holds nothing else; this is a second
 * check in case a server is pointed at a build that does.
 */
async function records(upstream: Upstream): Promise<PublicRecord[]> {
  const rows = await upstream.json<PublicRecord[]>('resources');
  if (!Array.isArray(rows)) throw new ToolError(INTERNAL_ERROR, 'upstream resources.json is not a list');
  return rows.filter((row) => row && typeof row.id === 'string'
    && (row.review_status === undefined || row.review_status === 'approved')
    && (row.visibility === undefined || row.visibility === 'public'));
}

async function graph(upstream: Upstream): Promise<Graph> {
  const [manifest, nodes, edges] = await Promise.all([
    upstream.json<Graph['manifest']>('graphManifest'),
    upstream.json<GraphNode[]>('nodes'),
    upstream.json<GraphEdge[]>('edges'),
  ]);
  return { manifest, nodes, edges };
}

function recordUrl(federation: Federation, id: string): string {
  const base = (federation.url ?? '').replace(/\/+$/, '');
  return base ? `${base}/records/${id}/` : `records/${id}/`;
}

function snapshot(federation: Federation): string | undefined {
  const value = federation.snapshot_id;
  return typeof value === 'string' && value ? value : undefined;
}

function citation(federation: Federation, record: PublicRecord): Record<string, string> {
  const maintainer = federation.maintainer;
  const author = (typeof maintainer === 'string' ? maintainer : maintainer?.name)
    ?? federation.name ?? '';
  const date = record.updated_at ?? record.captured_at ?? '';
  const suffix = date ? `, ${date}` : '';
  const url = recordUrl(federation, record.id);
  const title = String(record.title ?? record.id).replace(/[ .!?]+$/, '');
  const item: Record<string, string> = {
    text: `${author}. "${title}." ${federation.name ?? ''}${suffix}. ${url}`,
    identifier: record.id,
    url,
  };
  const snap = snapshot(federation);
  if (snap) item.snapshot = snap;
  return item;
}

function recordPayload(federation: Federation, record: PublicRecord): PublicRecord {
  const payload: PublicRecord = { ...record, url: recordUrl(federation, record.id),
                                  citation: citation(federation, record) };
  const snap = snapshot(federation);
  if (snap) payload.snapshot = snap;
  return payload;
}


interface ClaimEntry {
  id: string;
  claim: string;
  record: string;
  text: string;
  url: string;
  record_url: string;
  verification: null;
  record_verification?: string;
  record_review_status?: string;
  evidence: Array<Record<string, unknown>>;
  evidence_counts: Record<string, number>;
  has_public_evidence: boolean;
  snapshot?: string;
}

interface ClaimsIndex {
  schema_version: number;
  node: string;
  snapshot_id: string;
  claim_count: number;
  claims: ClaimEntry[];
  record_level_evidence: Record<string, Array<Record<string, unknown>>>;
}

/** Claim text and evidence summaries, as core.claims.search scores them. */
function searchClaims(index: ClaimsIndex, query: string, limit: number): ClaimEntry[] {
  const wanted = terms(query);
  if (!wanted.length) return [];
  const hits: Array<[number, number, string, ClaimEntry]> = [];
  for (const entry of index.claims ?? []) {
    const body = String(entry.text ?? '').toLowerCase();
    const evidence = (entry.evidence ?? [])
      .map((item) => String(item.summary ?? '').toLowerCase()).join(' ');
    const textScore = wanted.filter((term) => body.includes(term)).length * 2;
    const evidenceScore = wanted.filter((term) => evidence.includes(term)).length;
    if (!textScore && !evidenceScore) continue;
    hits.push([textScore + evidenceScore, textScore, entry.id, entry]);
  }
  hits.sort((a, b) => b[0] - a[0] || b[1] - a[1]
    || (a[2] < b[2] ? -1 : a[2] > b[2] ? 1 : 0));
  return hits.slice(0, Math.max(0, limit)).map((hit) => hit[3]);
}

/** Full id first, then `<record>:<claim>` or a bare local id when unambiguous. */
function claimById(index: ClaimsIndex, id: string): ClaimEntry | undefined {
  const exact = (index.claims ?? []).find((entry) => entry.id === id);
  if (exact) return exact;
  const matches = (index.claims ?? []).filter((entry) => id === `${entry.record}:${entry.claim}`
    || id === entry.claim);
  return matches.length === 1 ? matches[0] : undefined;
}

const STOPWORDS = new Set(`a an and are as at be been but by can could do does for from
how in into is it its of on or should that the their them then there these this to was were
what when where which who why will with would about each other between over under`.split(/\s+/));

function terms(query: unknown): string[] {
  const found: string[] = [];
  for (let word of String(query ?? '').toLowerCase().match(/[a-z0-9]+/g) ?? []) {
    if (STOPWORDS.has(word)) continue;
    if (word.length > 4 && word.endsWith('s') && !word.endsWith('ss')) word = word.slice(0, -1);
    found.push(word);
  }
  return found;
}

function score(record: PublicRecord, words: string[]): { score: number; matched: number } {
  const title = String(record.title ?? '').toLowerCase();
  const summary = String(record.summary ?? '').toLowerCase();
  const notes = String(record.notes ?? '').toLowerCase();
  const topics = (record.topics ?? []).map(String).join(' ').toLowerCase();
  const kind = String(record.type ?? '').toLowerCase();
  const id = record.id.toLowerCase();
  let value = 0;
  let matched = 0;
  for (const word of words) {
    if (title.includes(word)) { value += 8; matched += 1; }
    else if (summary.includes(word)) { value += 4; matched += 1; }
    else if (topics.includes(word)) { value += 3; matched += 1; }
    else if (kind.includes(word)) { value += 3; matched += 1; }
    else if (notes.includes(word)) { value += 2; matched += 1; }
    else if (id.includes(word)) { value += 2; matched += 1; }
  }
  return { score: value, matched };
}

function offsetArg(args: Record<string, unknown>, maximum: number): number {
  const value = args.offset;
  return typeof value === 'number' && Number.isInteger(value)
    ? Math.min(Math.max(value, 0), maximum) : 0;
}

function listItem(federation: Federation, record: PublicRecord): Record<string, unknown> {
  const item: Record<string, unknown> = {
    id: record.id,
    title: record.title ?? '',
    summary: record.summary ?? '',
    type: record.type ?? '',
    topics: record.topics ?? [],
    verification: record.verification ?? 'unverified',
    review_status: record.review_status ?? '',
    updated_at: record.updated_at ?? null,
    url: recordUrl(federation, record.id),
  };
  if (record.question_status) item.question_status = record.question_status;
  return item;
}

function filtered(rows: PublicRecord[], args: Record<string, unknown>): PublicRecord[] {
  const kind = String(args.type ?? '').trim().toLowerCase();
  const topic = String(args.topic ?? '').trim().toLowerCase();
  const verification = String(args.verification ?? '').trim().toLowerCase();
  const question = String(args.question_status ?? '').trim().toLowerCase();
  return rows.filter((record) => {
    if (kind && String(record.type ?? '').toLowerCase() !== kind) return false;
    if (topic && !(record.topics ?? []).some((value) => String(value).toLowerCase() === topic)) return false;
    if (verification && String(record.verification ?? '').toLowerCase() !== verification) return false;
    if (question && String(record.question_status ?? '').toLowerCase() !== question) return false;
    return true;
  });
}

function compareText(left: string, right: string): number {
  return left < right ? -1 : left > right ? 1 : 0;
}

function text(payload: unknown): string {
  return bounded(compact(payload));
}

export async function callTool(upstream: Upstream, name: string, rawArgs: unknown): Promise<string> {
  const args = checkArguments(name, rawArgs);
  switch (name) {
    case 'search_records': {
      const [rows, federation] = await Promise.all([records(upstream),
        upstream.json<Federation>('federation')]);
      const words = terms(args.query);
      const scored: { score: number; matched: number; record: PublicRecord }[] = [];
      for (const record of filtered(rows, args)) {
        const value = score(record, words);
        if (words.length && value.matched === 0) continue;
        scored.push({ score: value.score, matched: value.matched, record });
      }
      scored.sort((left, right) => (right.matched - left.matched)
        || (right.score - left.score)
        || compareText(String(left.record.title ?? '').toLowerCase(),
                       String(right.record.title ?? '').toLowerCase())
        || compareText(left.record.id, right.record.id));
      const limit = intArg(args, 'limit', LIMITS.search_default, LIMITS.search_max);
      const offset = offsetArg(args, LIMITS.offset_max);
      return text(scored.slice(offset, offset + limit)
        .map((entry) => listItem(federation, entry.record)));
    }
    case 'get_record': {
      const rows = await records(upstream);
      const federation = await upstream.json<Federation>('federation');
      const record = rows.find((row) => row.id === args.id);
      if (!record) throw new ToolError(INVALID_PARAMS, `no approved public record ${pyRepr(args.id)}`);
      return text(recordPayload(federation, record));
    }
    case 'list_records': {
      const [rows, federation] = await Promise.all([records(upstream),
        upstream.json<Federation>('federation')]);
      const found = filtered(rows, args);
      const sort = String(args.sort ?? 'recent').trim().toLowerCase();
      if (sort === 'title') {
        found.sort((left, right) => compareText(String(left.title ?? '').toLowerCase(),
                                                String(right.title ?? '').toLowerCase())
          || compareText(left.id, right.id));
      } else {
        found.sort((left, right) => compareText(String(right.updated_at ?? right.captured_at ?? ''),
                                                String(left.updated_at ?? left.captured_at ?? ''))
          || compareText(right.id, left.id));
      }
      const limit = intArg(args, 'limit', LIMITS.list_default, LIMITS.list_max);
      const offset = offsetArg(args, LIMITS.offset_max);
      return text(found.slice(offset, offset + limit)
        .map((record) => listItem(federation, record)));
    }
    case 'recent_changes': {
      const [rows, federation] = await Promise.all([records(upstream),
        upstream.json<Federation>('federation')]);
      const since = String(args.since ?? '').trim();
      const limit = intArg(args, 'limit', LIMITS.changes_default, LIMITS.changes_max);
      const ordered = [...rows].sort((left, right) => compareText(
        String(right.updated_at ?? right.captured_at ?? ''),
        String(left.updated_at ?? left.captured_at ?? '')) || compareText(right.id, left.id));
      const found = [];
      for (const record of ordered) {
        const date = record.updated_at ?? record.captured_at ?? '';
        if (since && date < since) continue;
        found.push({ id: record.id, title: record.title ?? '', type: record.type ?? '',
                     updated_at: date, url: recordUrl(federation, record.id) });
        if (found.length >= limit) break;
      }
      return text(found);
    }
    case 'list_topics': {
      const [rows, data] = await Promise.all([records(upstream),
        upstream.json<{ topics?: Array<Record<string, unknown>> }>('topics')]);
      const meta = new Map<string, Record<string, unknown>>();
      for (const item of data.topics ?? []) {
        if (item && typeof item.id === 'string') meta.set(item.id, item);
      }
      const counts = new Map<string, number>();
      for (const record of rows) {
        for (const topic of record.topics ?? []) {
          const id = String(topic).trim().toLowerCase();
          counts.set(id, (counts.get(id) ?? 0) + 1);
        }
      }
      const ids = [...new Set([...meta.keys(), ...counts.keys()])].sort();
      const base = upstream.base.toString().replace(/\/+$/, '');
      return text(ids.map((id) => {
        const entry = meta.get(id) ?? {};
        return { id, label: entry.label ?? id, description: entry.description ?? '',
                 records: counts.get(id) ?? 0,
                 url: entry.url ?? `${base}/topics/${id}.html` };
      }));
    }
    case 'list_sources':
    case 'get_source': {
      const catalogue = (await upstream.json<{ sources: SourceEntry[] }>('sources')).sources ?? [];
      if (name === 'get_source') {
        const entry = catalogue.find((item) => item.id === args.id);
        if (!entry) throw new ToolError(INVALID_PARAMS, `no source ${pyRepr(args.id)}`);
        return text(entry);
      }
      const query = String(args.query ?? '').trim().toLowerCase();
      const matched = query ? catalogue.filter((entry) => entry.url.toLowerCase().includes(query)
        || entry.titles.some((title) => title.toLowerCase().includes(query))) : catalogue;
      return text(matched.slice(0, intArg(args, 'limit', LIMITS.sources_default, LIMITS.sources_max)));
    }
    case 'search_claims': {
      const index = await upstream.json<ClaimsIndex>('claims');
      const limit = intArg(args, 'limit', LIMITS.claims_default, LIMITS.claims_max);
      return text(searchClaims(index, String(args.query ?? ''), limit));
    }
    case 'get_claim_evidence': {
      const index = await upstream.json<ClaimsIndex>('claims');
      const entry = claimById(index, String(args.id));
      if (!entry) throw new ToolError(INVALID_PARAMS, `no claim ${pyRepr(args.id)}`);
      return text({
        claim: entry,
        record_level_evidence: index.record_level_evidence?.[entry.record] ?? [],
        record_url: entry.record_url,
        snapshot: index.snapshot_id,
      });
    }
    case 'get_neighbors': {
      const g = await graph(upstream);
      const found = neighbors(g, resolve(g, String(args.id)),
        intArg(args, 'limit', LIMITS.neighbors_default, LIMITS.neighbors_max));
      if (found === null) throw new ToolError(INVALID_PARAMS, `no record ${pyRepr(args.id)}`);
      return text(found);
    }
    case 'find_paths': {
      const g = await graph(upstream);
      const { paths, exhausted } = findPaths(g, resolve(g, String(args.start)),
        resolve(g, String(args.end)),
        intArg(args, 'max_hops', LIMITS.hops_default, LIMITS.hops_max),
        intArg(args, 'limit', LIMITS.paths_default, LIMITS.paths_max),
        LIMITS.path_work_max);
      if (!paths.length && exhausted) {
        throw new ToolError(INVALID_PARAMS,
          'path search stopped at its work limit before finding a path; try fewer hops');
      }
      return text(paths);
    }
    case 'find_shared_sources': {
      const g = await graph(upstream);
      const short = resolve(g, String(args.id)).split(':').pop() ?? '';
      return text(sharedSources(g, short));
    }
    case 'get_graph_metrics': {
      const [manifest, metrics] = await Promise.all([
        upstream.json<{ fingerprint: string }>('graphManifest'), upstream.json('metrics')]);
      return text({ metrics, fingerprint: manifest.fingerprint });
    }
    case 'get_manifest':
      return text(await upstream.json('federation'));
    default:
      throw new ToolError(INVALID_PARAMS, `unknown tool ${pyRepr(name)}`);
  }
}

export async function readResource(upstream: Upstream, uri: string): Promise<{ mimeType: string; text: string }> {
  const hint = 'fetch the file from the site instead';
  switch (uri) {
    case 'oln://llms.txt':
      return { mimeType: 'text/plain', text: bounded(await upstream.text('llms'), hint) };
    case 'oln://resources.json':
      return { mimeType: 'application/json', text: bounded(compact(await records(upstream)), hint) };
    case 'oln://sources.json': {
      const catalogue = await upstream.json<{ sources: SourceEntry[] }>('sources');
      return { mimeType: 'application/json',
               text: bounded(compact({ schema_version: 1, sources: catalogue.sources }), hint) };
    }
    case 'oln://topics.json': {
      const data = await upstream.json<{ topics?: unknown[] }>('topics');
      return { mimeType: 'application/json',
               text: bounded(compact({ schema_version: 1, topics: data.topics ?? [] }), hint) };
    }
    case 'oln://snapshot.json':
      return { mimeType: 'application/json',
               text: bounded(await upstream.text('snapshot'), hint) };
    case 'oln://federation.json':
      return { mimeType: 'application/json', text: bounded(await upstream.text('federation'), hint) };
    default:
      throw new ToolError(INVALID_PARAMS, `unknown resource ${pyRepr(uri)}`);
  }
}
