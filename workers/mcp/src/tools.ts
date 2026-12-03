/**
 * The ten MCP tools and four resources, answered from the node's published files.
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
  verification?: string;
  review_status?: string;
  visibility?: string;
  [key: string]: unknown;
}

interface SourceEntry {
  id: string;
  url: string;
  titles: string[];
  cited_by: string[];
}

interface Federation {
  url?: string;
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
  return base ? `${base}/index.html#${id}` : `index.html#${id}`;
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
      const query = String(args.query ?? '').trim().toLowerCase();
      const topic = String(args.topic ?? '').trim().toLowerCase();
      const limit = intArg(args, 'limit', LIMITS.search_default, LIMITS.search_max);
      const found = [];
      for (const record of rows) {
        const topics = record.topics ?? [];
        if (topic && !topics.some((id) => String(id).toLowerCase() === topic)) continue;
        const haystack = ['id', 'title', 'summary', 'notes']
          .map((key) => String(record[key] ?? '')).join(' ') + ' ' + topics.join(' ');
        if (query && !haystack.toLowerCase().includes(query)) continue;
        found.push({ id: record.id, title: record.title ?? '', summary: record.summary ?? '',
                     topics, verification: record.verification ?? 'unverified',
                     url: recordUrl(federation, record.id) });
        if (found.length >= limit) break;
      }
      return text(found);
    }
    case 'get_record': {
      const record = (await records(upstream)).find((row) => row.id === args.id);
      if (!record) throw new ToolError(INVALID_PARAMS, `no approved public record ${pyRepr(args.id)}`);
      return text(record);
    }
    case 'list_topics': {
      const counts = new Map<string, number>();
      for (const record of await records(upstream)) {
        for (const topic of record.topics ?? []) {
          const id = String(topic).trim().toLowerCase();
          counts.set(id, (counts.get(id) ?? 0) + 1);
        }
      }
      return text([...counts.keys()].sort().map((id) => ({ id, records: counts.get(id) })));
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
    case 'oln://federation.json':
      return { mimeType: 'application/json', text: bounded(await upstream.text('federation'), hint) };
    default:
      throw new ToolError(INVALID_PARAMS, `unknown resource ${pyRepr(uri)}`);
  }
}
