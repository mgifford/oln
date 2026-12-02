/**
 * Graph queries over the published graph/{manifest,nodes,edges}.json.
 *
 * Ported from core/graph.py with the same ordering rules, so both servers return the same
 * neighbours, paths and shared sources for the same graph. Indexes are built once per
 * version of the edge list and reused while it stays cached.
 */

export interface GraphNode {
  id: string;
  type: string;
  label: string;
  url?: string;
}

export interface GraphEdge {
  source: string;
  target: string;
  type: string;
  [key: string]: unknown;
}

export interface Graph {
  manifest: { node: string; fingerprint?: string };
  nodes: GraphNode[];
  edges: GraphEdge[];
}

interface Index {
  nodes: Map<string, GraphNode>;
  adjacency: Map<string, Array<[string, GraphEdge]>>;
}

const INDEXES = new WeakMap<GraphEdge[], Index>();

function index(graph: Graph): Index {
  let found = INDEXES.get(graph.edges);
  if (!found) {
    const nodes = new Map(graph.nodes.map((node) => [node.id, node]));
    const adjacency = new Map<string, Array<[string, GraphEdge]>>();
    const add = (from: string, to: string, edge: GraphEdge) => {
      let list = adjacency.get(from);
      if (!list) adjacency.set(from, (list = []));
      list.push([to, edge]);
    };
    for (const edge of graph.edges) {
      add(edge.source, edge.target, edge);
      add(edge.target, edge.source, edge);
    }
    found = { nodes, adjacency };
    INDEXES.set(graph.edges, found);
  }
  return found;
}

/** Python's tuple ordering on strings (code-unit order, which matches for these ids). */
function compareStrings(a: string, b: string): number {
  return a < b ? -1 : a > b ? 1 : 0;
}

export function resolve(graph: Graph, value: string): string {
  return value.startsWith('oln:') ? value : `oln:${graph.manifest.node}:record:${value}`;
}

export interface Neighbor {
  id: string;
  type: string;
  title: string;
  relationship: string;
  direction: 'in' | 'out';
  url?: string;
}

/** Adjacent nodes of one record, or null when the id is not a record. */
export function neighbors(graph: Graph, recordId: string, limit: number): Neighbor[] | null {
  const { nodes } = index(graph);
  const self = nodes.get(recordId);
  if (!self || self.type !== 'record') return null;
  const found: Neighbor[] = [];
  for (const edge of graph.edges) {
    let other: string;
    let direction: 'in' | 'out';
    if (edge.source === recordId) {
      other = edge.target;
      direction = 'out';
    } else if (edge.target === recordId) {
      other = edge.source;
      direction = 'in';
    } else {
      continue;
    }
    const item = nodes.get(other);
    if (!item) continue;
    const entry: Neighbor = { id: other, type: item.type, title: item.label,
                              relationship: edge.type, direction };
    if (item.url) entry.url = item.url;
    found.push(entry);
  }
  found.sort((a, b) => compareStrings(a.type, b.type)
    || compareStrings(a.relationship, b.relationship) || compareStrings(a.id, b.id));
  return found.slice(0, Math.max(0, limit));
}

export interface Step {
  from: string;
  to: string;
  edge: GraphEdge;
  direction?: 'reverse';
}

/**
 * Up to `limit` simple paths, shortest first. `maxWork` caps the partial paths queued, as
 * in core.graph.find_paths; `exhausted` says whether the cap was reached.
 */
export function findPaths(graph: Graph, start: string, end: string, maxHops: number,
                          limit: number, maxWork: number): { paths: Step[][]; exhausted: boolean } {
  const { nodes, adjacency } = index(graph);
  if (!nodes.has(start) || !nodes.has(end)) return { paths: [], exhausted: false };
  // Each queued partial path is stored as (node, parent entry, edge, depth) rather than a copied
  // list of steps: same breadth-first order as Python, far less allocation.
  const nodeAt: string[] = [start];
  const edgeAt: Array<GraphEdge | undefined> = [undefined];
  const parentAt = new Int32Array(maxWork + 1);
  const depthAt = new Uint8Array(maxWork + 1);
  parentAt[0] = -1;
  const paths: Step[][] = [];
  let head = 0;
  let work = 1;
  let exhausted = false;
  const onPath = (entry: number, target: string) => {
    for (let at = entry; at !== -1; at = parentAt[at]) if (nodeAt[at] === target) return true;
    return false;
  };
  const steps = (entry: number) => {
    const found: Step[] = [];
    for (let at = entry; parentAt[at] !== -1; at = parentAt[at]) {
      const from = nodeAt[parentAt[at]];
      const edge = edgeAt[at] as GraphEdge;
      const step: Step = { from, to: nodeAt[at], edge };
      if (edge.source !== from) step.direction = 'reverse';
      found.push(step);
    }
    return found.reverse();
  };
  while (head < nodeAt.length && paths.length < limit) {
    const entry = head;
    head += 1;
    const current = nodeAt[entry];
    if (current === end) {
      paths.push(steps(entry));
      continue;
    }
    if (depthAt[entry] >= maxHops) continue;
    if (work >= maxWork) {
      exhausted = true;
      continue;
    }
    for (const [target, edge] of adjacency.get(current) ?? []) {
      if (onPath(entry, target)) continue;
      if (work >= maxWork) {
        exhausted = true;
        break;
      }
      nodeAt.push(target);
      edgeAt.push(edge);
      parentAt[work] = entry;
      depthAt[work] = depthAt[entry] + 1;
      work += 1;
    }
  }
  return { paths, exhausted };
}

export interface SharedSource {
  label: string;
  url: string;
  records: Array<{ id: string; title: string }>;
}

/** Sources one record shares with other records (at most five), as core.graph.neighborhoods. */
export function sharedSources(graph: Graph, short: string): SharedSource[] {
  const { nodes } = index(graph);
  const prefix = `oln:${graph.manifest.node}:record:`;
  const recordId = prefix + short;
  const isRecord = (id: string) => nodes.get(id)?.type === 'record';
  if (!isRecord(recordId)) return [];
  const mine = new Set<string>();
  for (const edge of graph.edges) {
    if (edge.type === 'cites' && edge.source === recordId) mine.add(edge.target);
  }
  const citing = new Map<string, Set<string>>();
  for (const edge of graph.edges) {
    if (edge.type === 'cites' && mine.has(edge.target) && isRecord(edge.source)) {
      let set = citing.get(edge.target);
      if (!set) citing.set(edge.target, (set = new Set()));
      set.add(edge.source);
    }
  }
  const shorten = (id: string) => (id.startsWith(prefix) ? id.slice(prefix.length) : id);
  const shared: SharedSource[] = [];
  for (const sourceId of [...mine].sort(compareStrings)) {
    const others = [...(citing.get(sourceId) ?? [])].filter((id) => id !== recordId)
      .sort(compareStrings);
    if (!others.length) continue;
    const node = nodes.get(sourceId);
    shared.push({
      label: node?.label ?? '',
      url: node?.url ?? '',
      records: others.map((other) => ({ id: shorten(other), title: nodes.get(other)?.label ?? '' })),
    });
  }
  return shared.slice(0, 5);
}
