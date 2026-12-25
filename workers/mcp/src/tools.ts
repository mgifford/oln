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
import type { Arguments } from './contract.ts';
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
  needs_review?: boolean;
  learning_kinds?: string[];
  ai_processing?: string;
  redistribution?: string;
  origin?: Record<string, unknown>;
  updated_at?: string;
  captured_at?: string;
  visibility?: string;
  collections?: string[];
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
  has_challenging_evidence?: boolean;
  review?: Record<string, unknown>;
  review_status?: string;
  review_method?: string;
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
    const textScore = wanted.filter((term) => containsTerm(body, term)).length * 2;
    const evidenceScore = wanted.filter((term) => containsTerm(evidence, term)).length;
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

interface SynonymFile { groups?: string[][] }

/** Alternative terminology published beside the records, so both servers match alike. */
async function synonymGroups(upstream: Upstream): Promise<string[][]> {
  try {
    const data = await upstream.json<SynonymFile>('synonyms');
    return (data.groups ?? []).filter((group) => Array.isArray(group)
      && group.every((item) => typeof item === 'string'));
  } catch {
    return [];
  }
}

/** Query terms plus the acronym or expansion a reader may have typed. */
function expandedTerms(groups: string[][], query: unknown): string[] {
  const base = terms(query);
  const lowered = String(query ?? '').toLowerCase();
  const extra: string[] = [];
  for (const group of groups) {
    const variants = group.map((item) => item.toLowerCase());
    const hit = variants.some((variant) => !variant.includes(' ')
      && base.includes(variant))
      || variants.some((variant) => variant.includes(' ') && lowered.includes(variant));
    if (!hit) continue;
    for (const variant of variants) {
      if (!base.includes(variant) && !extra.includes(variant)) extra.push(variant);
    }
  }
  return [...base, ...extra];
}

/** Word-start match, so "ai" does not match inside "said". A phrase stays a phrase. */
function containsTerm(text: string, term: string): boolean {
  if (!term) return false;
  if (term.includes(' ')) return text.includes(term);
  return text.split(/[^a-z0-9]+/).some((word) => word.startsWith(term));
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
    if (containsTerm(title, word)) { value += 8; matched += 1; }
    else if (containsTerm(summary, word)) { value += 4; matched += 1; }
    else if (containsTerm(topics, word)) { value += 3; matched += 1; }
    else if (containsTerm(kind, word)) { value += 3; matched += 1; }
    else if (containsTerm(notes, word)) { value += 2; matched += 1; }
    else if (containsTerm(id, word)) { value += 2; matched += 1; }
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
  if (record.needs_review === true) item.needs_review = true;
  if (record.learning_kinds && record.learning_kinds.length) {
    item.learning_kinds = record.learning_kinds;
  }
  if (record.ai_processing) item.ai_processing = record.ai_processing;
  if (record.redistribution) item.redistribution = record.redistribution;
  if (record.origin) item.origin = record.origin;
  if (record.collections && record.collections.length) item.collections = record.collections;
  return item;
}

function filtered(rows: PublicRecord[], args: Record<string, unknown>): PublicRecord[] {
  const kind = String(args.type ?? '').trim().toLowerCase();
  const topic = String(args.topic ?? '').trim().toLowerCase();
  const verification = String(args.verification ?? '').trim().toLowerCase();
  const question = String(args.question_status ?? '').trim().toLowerCase();
  const collection = String(args.collection ?? '').trim().toLowerCase();
  const learning = String(args.learning ?? '').trim().toLowerCase();
  return rows.filter((record) => {
    if (kind && String(record.type ?? '').toLowerCase() !== kind) return false;
    if (topic && !(record.topics ?? []).some((value) => String(value).toLowerCase() === topic)) return false;
    if (collection && !(record.collections ?? []).some((value) => String(value).toLowerCase() === collection)) return false;
    if (verification && String(record.verification ?? '').toLowerCase() !== verification) return false;
    if (question && String(record.question_status ?? '').toLowerCase() !== question) return false;
    if (learning && !(record.learning_kinds ?? []).some(
      (value) => String(value).toLowerCase() === learning)) return false;
    return true;
  });
}

function compareText(left: string, right: string): number {
  return left < right ? -1 : left > right ? 1 : 0;
}

function text(payload: unknown): string {
  return bounded(compact(payload));
}

function bundleItem(federation: Federation, record: PublicRecord): Record<string, unknown> {
  const item = listItem(federation, record);
  if (record.result) item.result = record.result;
  if (record.relationship) item.relationship = record.relationship;
  return item;
}

function bundleSeeds(rows: PublicRecord[], args: Arguments, limit: number,
                     groups: string[][]): { seeds: PublicRecord[]; truncated: boolean } {
  const recordId = String(args.record ?? '').trim();
  if (recordId) {
    const found = rows.find((row) => row.id === recordId);
    if (!found) throw new ToolError(INVALID_PARAMS, `no approved public record ${pyRepr(recordId)}`);
    return { seeds: [found], truncated: false };
  }
  const topic = String(args.topic ?? '').trim().toLowerCase();
  const collection = String(args.collection ?? '').trim().toLowerCase();
  let candidates = rows.filter((record) => (!topic
    || (record.topics ?? []).some((value) => String(value).toLowerCase() === topic))
    && (!collection || (record.collections ?? []).some(
      (value) => String(value).toLowerCase() === collection)));
  const raw = terms(args.query);
  const wanted = expandedTerms(groups, args.query);
  if (wanted.length) {
    const scored: Array<{ score: number; matched: number; titleMatches: number;
                          record: PublicRecord }> = [];
    const required = Math.min(2, raw.length);
    for (const record of candidates) {
      const value = score(record, wanted);
      if (value.matched < required) continue;
      const title = String(record.title ?? '').toLowerCase();
      const titleMatches = wanted.filter((term) => containsTerm(title, term)).length;
      scored.push({ ...value, titleMatches, record });
    }
    scored.sort((left, right) => (right.matched + right.titleMatches
      - (left.matched + left.titleMatches))
      || (right.matched - left.matched)
      || (right.score - left.score)
      || compareText(String(left.record.title ?? '').toLowerCase(),
                     String(right.record.title ?? '').toLowerCase())
      || compareText(left.record.id, right.record.id));
    candidates = scored.map((entry) => entry.record);
  } else {
    candidates.sort((left, right) => compareText(
      String(right.updated_at ?? right.captured_at ?? ''),
      String(left.updated_at ?? left.captured_at ?? '')) || compareText(right.id, left.id));
  }
  return { seeds: candidates.slice(0, limit), truncated: candidates.length > limit };
}

async function bundleRecordIds(upstream: Upstream, seedIds: string[], depth: number,
                               limit: number, known: Set<string>):
    Promise<{ ids: string[]; truncated: boolean }> {
  const selected = [...seedIds];
  const seen = new Set(selected);
  if (!depth || !selected.length) return { ids: selected.slice(0, limit), truncated: false };
  const g = await graph(upstream);
  let frontier = [...selected];
  let truncated = false;
  for (let step = 0; step < depth; step += 1) {
    const next: string[] = [];
    let stop = false;
    for (const recordId of frontier) {
      for (const item of neighbors(g, resolve(g, recordId), LIMITS.neighbors_max) ?? []) {
        if (item.type !== 'record') continue;
        const short = item.id.split(':').pop() ?? '';
        if (seen.has(short) || !known.has(short)) continue;
        seen.add(short);
        selected.push(short);
        next.push(short);
        if (selected.length > limit) {
          truncated = true;
          stop = true;
          break;
        }
      }
      if (stop) break;
    }
    if (stop) break;
    frontier = next;
  }
  return { ids: selected.slice(0, limit), truncated };
}

function trim(value: unknown, limit: number): string {
  const text = String(value ?? '');
  return text.length <= limit ? text : `${text.slice(0, limit).replace(/\s+$/, '')}…`;
}

/** A smaller bundle for a limited context window. Stable ids and stances stay. */
function compactBundle(bundle: Record<string, any>): Record<string, unknown> {
  const claims = (bundle.claims ?? []).map((claim: Record<string, any>) => {
    const item: Record<string, unknown> = {};
    for (const key of ['id', 'claim', 'record', 'text', 'url', 'review_status',
      'has_public_evidence', 'has_challenging_evidence', 'review_method']) {
      if (key in claim) item[key] = claim[key];
    }
    item.text = trim(claim.text, 500);
    item.evidence = (claim.evidence ?? []).map((evidence: Record<string, any>) => {
      const entry: Record<string, unknown> = {};
      for (const key of ['url', 'type', 'stance', 'summary', 'quote', 'limitations',
        'revalidation', 'review_status']) {
        if (key in evidence) {
          entry[key] = ['summary', 'quote', 'limitations'].includes(key)
            ? trim(evidence[key], 300) : evidence[key];
        }
      }
      return entry;
    });
    return item;
  });
  const records = (bundle.records ?? []).map((record: Record<string, any>) => {
    const item: Record<string, unknown> = {};
    for (const key of ['id', 'title', 'type', 'summary', 'verification', 'review_status',
      'url', 'question_status', 'result', 'relationship']) {
      if (key in record) item[key] = record[key];
    }
    item.summary = trim(record.summary, 400);
    return item;
  });
  const sources = (bundle.sources ?? []).slice(0, 8).map((source: Record<string, any>) => {
    const item: Record<string, unknown> = {};
    for (const key of ['url', 'title', 'revision']) if (key in source) item[key] = source[key];
    return item;
  });
  const limitations = (bundle.limitations ?? []).slice(0, 8).map(
    (item: Record<string, any>) => ({ ...item, text: trim(item.text, 240) }));
  const related = (bundle.related_projects ?? []).slice(0, 8).map(
    (item: Record<string, any>) => ({ id: item.id, title: item.title, type: item.type }));
  return {
    schema_version: 1,
    compact: true,
    snapshot: bundle.snapshot,
    query: bundle.query,
    topic: bundle.topic,
    collection: bundle.collection,
    record: bundle.record,
    limits: bundle.limits,
    counts: bundle.counts,
    verification: bundle.verification,
    truncated: bundle.truncated,
    reviewed_claims: bundle.reviewed_claims,
    claims,
    challenging_evidence: (bundle.challenging_evidence ?? []).slice(0, 8),
    records,
    experiments: bundle.experiments,
    lessons: bundle.lessons,
    questions: bundle.questions,
    sources,
    limitations,
    related_projects: related,
    disagreements: bundle.disagreements,
  };
}


async function researchBundle(upstream: Upstream, args: Arguments): Promise<unknown> {
  const [rows, federation, index] = await Promise.all([
    records(upstream), upstream.json<Federation>('federation'),
    upstream.json<ClaimsIndex>('claims'),
  ]);
  const limit = intArg(args, 'limit', LIMITS.bundle_default, LIMITS.bundle_max);
  const depthValue = args.depth;
  const depth = depthValue === undefined
    ? LIMITS.bundle_depth_default
    : Math.min(Math.max(Number(depthValue), 0), LIMITS.bundle_depth_max);
  const seeds = bundleSeeds(rows, args, limit, await synonymGroups(upstream));
  const byId = new Map(rows.map((record) => [record.id, record]));
  const expanded = await bundleRecordIds(upstream, seeds.seeds.map((record) => record.id),
    depth, limit, new Set(byId.keys()));
  const selectedIds = expanded.ids;
  const selectedRecords = selectedIds.map((id) => byId.get(id) as PublicRecord);
  const bundleSnapshot = snapshot(federation);
  const claimSnapshot = index.snapshot_id;
  if (bundleSnapshot && claimSnapshot && bundleSnapshot !== claimSnapshot) {
    throw new ToolError(INTERNAL_ERROR,
      `claims.json snapshot ${claimSnapshot} does not match federation snapshot ${bundleSnapshot}; `
      + 'rebuild the site');
  }
  const selected = new Set(selectedIds);
  let claims = (index.claims ?? []).filter((entry) => selected.has(entry.record))
    .sort((left, right) => compareText(left.id, right.id));
  const claimsTruncated = claims.length > LIMITS.claims_max;
  claims = claims.slice(0, LIMITS.claims_max);
  const recordLevel: Record<string, Array<Record<string, unknown>>> = {};
  for (const id of selectedIds) {
    const evidence = index.record_level_evidence?.[id];
    if (evidence && evidence.length) recordLevel[id] = evidence;
  }
  const item = (record: PublicRecord) => bundleItem(federation, record);
  const questions = selectedRecords.filter((record) => record.type === 'question').map(item);
  const experiments = selectedRecords.filter((record) => record.type === 'experiment').map(item);
  const lessons = selectedRecords.filter((record) => record.type === 'lesson').map(item);
  const disagreements = [
    ...selectedRecords.filter((record) => record.type === 'disagreement'),
    ...selectedRecords.filter((record) => record.type !== 'disagreement'
      && record.relationship === 'normative-disagreement'),
  ].map(item);

  const challenging: Array<Record<string, unknown>> = [];
  for (const claim of claims) {
    for (const evidence of claim.evidence ?? []) {
      if (evidence.stance !== 'challenges') continue;
      challenging.push({ claim: claim.id, record: claim.record, url: evidence.url,
        summary: evidence.summary, quote: evidence.quote,
        review_status: evidence.review_status });
    }
  }
  const reviewedClaims = claims
    .filter((claim) => claim.review_status === 'confirmed' || claim.review_status === 'qualified')
    .map((claim) => claim.id);
  const sources: Array<Record<string, unknown>> = [];
  const seenUrls = new Set<string>();
  for (const record of selectedRecords) {
    const list = Array.isArray(record.sources)
      ? record.sources as Array<Record<string, unknown>> : [];
    for (const source of list) {
      const url = source.url;
      if (typeof url !== 'string' || !url || seenUrls.has(url)) continue;
      seenUrls.add(url);
      sources.push({ record: record.id, url, title: source.title ?? null,
        position: source.position ?? null, revision: source.revision ?? null });
    }
  }
  const limitations: Array<Record<string, unknown>> = [];
  for (const record of selectedRecords) {
    if ((record.verification ?? 'unverified') !== 'verified') {
      for (const key of ['verification_note', 'limitations']) {
        if (record[key]) limitations.push({ record: record.id, text: record[key] });
      }
    }
  }
  for (const claim of claims) {
    const review = claim.review ?? {};
    if (review.limitations) {
      limitations.push({ record: claim.record, claim: claim.id, text: review.limitations });
    }
    for (const evidence of claim.evidence ?? []) {
      if (evidence.limitations) {
        limitations.push({ record: claim.record, claim: claim.id,
          text: evidence.limitations });
      }
    }
  }
  const relatedProjects: Array<Record<string, unknown>> = [];
  const relatedSeen = new Set<string>();
  for (const record of selectedRecords) {
    const targets = Array.isArray(record.related) ? [...record.related] as string[] : [];
    if (Array.isArray(record.relations)) {
      for (const relation of record.relations as Array<Record<string, unknown>>) {
        if (typeof relation.target === 'string') targets.push(relation.target);
      }
    }
    for (const target of targets) {
      if (relatedSeen.has(target) || !byId.has(target)) continue;
      relatedSeen.add(target);
      const related = byId.get(target) as PublicRecord;
      relatedProjects.push({ id: target, title: related.title ?? null,
        type: related.type ?? null, related_to: record.id });
    }
  }
  const unresolved = questions.filter((entry) =>
    entry.question_status === 'open' || entry.question_status === 'testing');
  const verificationCounts: Record<string, number> = {};
  for (const record of selectedRecords) {
    const key = String(record.verification ?? 'unverified');
    verificationCounts[key] = (verificationCounts[key] ?? 0) + 1;
  }
  const reviewCounts: Record<string, number> = {};
  for (const claim of claims) {
    const key = String(claim.review_status ?? 'unreviewed');
    reviewCounts[key] = (reviewCounts[key] ?? 0) + 1;
  }
  const payload: Record<string, any> = {
    schema_version: 1,
    compact: false,
    snapshot: bundleSnapshot ?? claimSnapshot ?? null,
    query: String(args.query ?? ''),
    topic: String(args.topic ?? ''),
    collection: String(args.collection ?? ''),
    record: String(args.record ?? ''),
    limits: { records: limit, depth, claims: LIMITS.claims_max },
    priority: ['reviewed_claims', 'claims', 'challenging_evidence', 'records',
      'experiments', 'lessons', 'questions', 'sources', 'limitations', 'related_projects'],
    counts: {
      records: selectedRecords.length,
      claims: claims.length,
      reviewed_claims: reviewedClaims.length,
      challenging_evidence: challenging.length,
      record_level_evidence: Object.values(recordLevel).reduce((sum, items) => sum + items.length, 0),
      questions: questions.length,
      experiments: experiments.length,
      lessons: lessons.length,
      disagreements: disagreements.length,
      sources: sources.length,
      limitations: limitations.length,
      related_projects: relatedProjects.length,
    },
    verification: {
      records: verificationCounts,
      claims: reviewCounts,
      claims_without_public_evidence: claims
        .filter((claim) => !claim.has_public_evidence).length,
    },
    truncated: { records: seeds.truncated || expanded.truncated, claims: claimsTruncated,
      sources: sources.length > 50, limitations: limitations.length > 50 },
    reviewed_claims: reviewedClaims,
    claims,
    challenging_evidence: challenging.slice(0, LIMITS.claims_max),
    records: selectedRecords.map(item),
    experiments,
    lessons,
    questions: unresolved,
    record_level_evidence: recordLevel,
    sources: sources.slice(0, 50),
    limitations: limitations.slice(0, 50),
    related_projects: relatedProjects.slice(0, 50),
    disagreements,
  };
  return Boolean(args.compact) ? compactBundle(payload) : payload;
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
    case 'list_collections':
      return text(await upstream.json('collections'));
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
    case 'get_research_bundle':
      return text(await researchBundle(upstream, args));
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
    case 'oln://collections.json':
      return { mimeType: 'application/json',
               text: bounded(compact(await upstream.json('collections')), hint) };
    case 'oln://federation.json':
      return { mimeType: 'application/json', text: bounded(await upstream.text('federation'), hint) };
    default:
      throw new ToolError(INVALID_PARAMS, `unknown resource ${pyRepr(uri)}`);
  }
}
