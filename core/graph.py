"""Derived knowledge graph for a node.

Built only from the public record export (`build.records`), never from `knowledge/` directly and
never from private drafts. Structural edges come from fields a person wrote. Suggestions are a
separate list, produced by a transparent shared-feature rule; they are not relationships and are
never rendered as facts.

No database, network, AI provider or graph library is required. Output is deterministic for the
same approved public records.
"""
import hashlib
import json
import math
from collections import Counter, defaultdict, deque
from itertools import combinations
from pathlib import Path

from .build import records as public_records
from .model import safe_url, slug, source_id

SCHEMA_VERSION = 1
SUGGESTION_LIMIT = 40

# Every structural edge type build_graph can emit, published in graph/manifest.json so a reader
# of edges.json need not guess. `from` and `to` are node types; `field` is the record field the
# edge is read from. Keep this in step with build_graph: a test checks that they match.
_PUBLIC_ONLY = ' Dropped, with a manifest warning, when that record is not in the public export.'
EDGE_TYPES = {
    'asserts': {
        'from': ['record'], 'to': ['claim'], 'field': 'claims',
        'description': 'The record states this claim.'},
    'has-topic': {
        'from': ['record'], 'to': ['topic'], 'field': 'topics',
        'description': 'The record is filed under this topic.'},
    'cites': {
        'from': ['record'], 'to': ['source'], 'field': 'sources',
        'description': "The record cites this source. Each source's own position stays in the "
                       'record, not in the graph. Also links a record to the subject_url of a '
                       'relation it holds.'},
    'evidence-supports': {
        'from': ['source'], 'to': ['claim', 'record'], 'field': 'evidence',
        'description': 'Evidence from this source supports the claim it names, or the record '
                       'when it names no claim.'},
    'evidence-challenges': {
        'from': ['source'], 'to': ['claim', 'record'], 'field': 'evidence',
        'description': 'Evidence from this source challenges the claim it names, or the record '
                       'when it names no claim.'},
    'evidence-informs': {
        'from': ['source'], 'to': ['claim', 'record'], 'field': 'evidence',
        'description': 'Evidence from this source informs the claim it names, or the record '
                       'when it names no claim, without supporting or challenging it.'},
    'references': {
        'from': ['record'], 'to': ['record'], 'field': 'related',
        'description': 'The record lists the other record as related.' + _PUBLIC_ONLY},
    'investigates': {
        'from': ['record'], 'to': ['record'], 'field': 'question',
        'description': 'The experiment record investigates this question record. The field is '
                       'meant for experiments; on other record types the validator warns.'
                       + _PUBLIC_ONLY},
    'supersedes': {
        'from': ['record'], 'to': ['record'], 'field': 'supersedes',
        'description': 'The record replaces this older record, which is not edited.'
                       + _PUBLIC_ONLY},
}


from .relations import RELATION_TYPES as _RELATION_TYPES
for _kind, _meaning in _RELATION_TYPES.items():
    EDGE_TYPES[_kind] = {
        'from': ['record', 'source'], 'to': ['record', 'source'], 'field': 'relations',
        'description': _meaning + ' A typed relation (ADR 0020); the edge origin is its status: '
                       'documented, proposed or hypothesis. Only documented relations rest on '
                       'evidence. A target_url becomes a source node. With a subject_url the edge '
                       'starts at that source node, which the holding record also cites.'
                       + _PUBLIC_ONLY}
RECORD_LINK_TYPES = ('references', 'investigates', 'supersedes') + tuple(_RELATION_TYPES)


def _node(node, kind, *parts):
    return f"oln:{node}:{kind}:" + ":".join(str(part) for part in parts)


def _topic_labels(root):
    path = Path(root) / 'config/topics.json'
    if not path.exists():
        return {}
    labels = {}
    for item in json.loads(path.read_text(encoding='utf-8')).get('topics', []):
        if not isinstance(item, dict) or not item.get('id'):
            continue
        key = slug(item['id'])
        # Prefer the exact lower-case id when two labels collapse to one slug (HTML/html).
        if key not in labels or item['id'] == key:
            labels[key] = item.get('label') or item['id']
    return labels


def _generic_topics(root):
    """Topic slugs that are too broad to justify a suggestion on their own.

    This is a meaning judgement, not a frequency one: a topic can be uncommon and still be a
    poor reason to connect two records (HTML, Sustainability). Nodes mark such topics in
    config/topics.json with "generic": true.
    """
    path = Path(root) / 'config/topics.json'
    if not path.exists():
        return set()
    generic = set()
    for item in json.loads(path.read_text(encoding='utf-8')).get('topics', []):
        if not isinstance(item, dict) or not item.get('id'):
            continue
        if item.get('generic') is True:
            generic.add(slug(item['id']))
    return generic


def _source_label(titles, url):
    if titles:
        return sorted(titles)[0]
    return url


DEFAULT_RANKING = {
    'edge_weights': {
        'documented': 1.5,
        'proposed': 0.7,
        'hypothesis': 0.5,
        'references': 1.1,
        'investigates': 1.2,
        'supersedes': 1.2,
        'evidence': 1.3,
        'cites': 0.6,
        'asserts': 0.5,
        'has-topic': 0.2,
        'generic_topic': 0.05,
        'other': 0.5,
    },
    'hub_degree': 12,
    'hub_penalty': 0.4,
    'diverse_overlap_penalty': 0.6,
    'hop_penalty': 0.05,
}


def ranking_config(root):
    """The path ranking, with config/graph.json overriding the built-in defaults.

    The file is optional; a node without one ranks with the defaults. Unknown keys are kept so
    a reader can see them, but only the documented ones affect the score.
    """
    ranking = json.loads(json.dumps(DEFAULT_RANKING))
    path = Path(root) / 'config/graph.json'
    if not path.exists():
        return ranking
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except ValueError:
        return ranking
    for key, value in (data.get('path_ranking') or {}).items():
        if isinstance(value, dict) and isinstance(ranking.get(key), dict):
            ranking[key].update(value)
        else:
            ranking[key] = value
    return ranking


def build_graph(root, audience='public', suggestion_limit=SUGGESTION_LIMIT, rows=None):
    root = Path(root)
    cfg = json.loads((root / 'config/node.json').read_text(encoding='utf-8'))
    node = cfg['id']
    if rows is None:
        rows = public_records(root, preview=False, audience=audience,
                             filter_unpublished=False)
    topic_labels = _topic_labels(root)

    nodes, edge_set = {}, set()
    warnings = []
    source_urls, source_titles = {}, defaultdict(set)

    def add(nid, kind, label):
        if nid not in nodes:
            nodes[nid] = {'id': nid, 'type': kind, 'label': label}
        return nid

    def edge(source, target, kind, origin='record'):
        if source != target:
            edge_set.add((source, target, kind, origin))

    record_ids = {}
    for record in rows:
        record_ids[record['id']] = _node(node, 'record', record['id'])

    for record in rows:
        rid = record['id']
        rnode = add(record_ids[rid], 'record', record.get('title', rid))
        claim_nodes = {}
        for claim in record.get('claims') or []:
            if not isinstance(claim, dict) or not claim.get('id'):
                continue
            cnode = add(_node(node, 'claim', rid, claim['id']), 'claim',
                        claim.get('text', claim['id']))
            claim_nodes[claim['id']] = cnode
            edge(rnode, cnode, 'asserts')

        for topic in record.get('topics') or []:
            key = slug(topic)
            if not key:
                continue
            tnode = add(_node(node, 'topic', key), 'topic', topic_labels.get(key, topic))
            edge(rnode, tnode, 'has-topic')

        for source in record.get('sources') or []:
            url = source.get('url') if isinstance(source, dict) else None
            sid = source_id(url) if url and safe_url(url) else None
            if not sid:
                continue
            source_urls[sid] = url
            if source.get('title'):
                source_titles[sid].add(source['title'].strip())
            snode = add(_node(node, 'source', sid), 'source',
                        _source_label(source_titles[sid], url))
            nodes[snode]['url'] = url
            edge(rnode, snode, 'cites')

        for item in record.get('evidence') or []:
            if not isinstance(item, dict) or not item.get('url'):
                continue
            url = item['url']
            if not safe_url(url):
                continue
            sid = source_id(url)
            if not sid:
                continue
            source_urls[sid] = url
            snode = add(_node(node, 'source', sid), 'source',
                        _source_label(source_titles.get(sid, set()), url))
            nodes[snode]['url'] = url
            claim = item.get('claim')
            target = claim_nodes.get(claim, rnode)
            stance = item.get('stance') or 'informs'
            edge(snode, target, 'evidence-' + slug(stance))

        for target in record.get('related') or []:
            if target in record_ids:
                edge(rnode, record_ids[target], 'references')
            else:
                warnings.append(f'{rid}: a related target is not in the public export')

        question = record.get('question')
        if question:
            if question in record_ids:
                edge(rnode, record_ids[question], 'investigates')
            else:
                warnings.append(f'{rid}: a question target is not in the public export')

        for sup in record.get('supersedes') or []:
            target = sup.get('id') if isinstance(sup, dict) else sup
            if isinstance(target, str) and target in record_ids:
                edge(rnode, record_ids[target], 'supersedes')
            elif isinstance(target, str):
                warnings.append(f'{rid}: a supersedes target is not in the public export')

        for item in record.get('relations') or []:
            if not isinstance(item, dict) or item.get('type') not in _RELATION_TYPES:
                continue
            status = item.get('status') or 'proposed'
            target, url = item.get('target'), item.get('target_url')
            origin = rnode
            subject = item.get('subject_url')
            if isinstance(subject, str) and safe_url(subject) and source_id(subject):
                sub_id = source_id(subject)
                source_urls[sub_id] = subject
                if item.get('subject_label'):
                    source_titles[sub_id].add(item['subject_label'].strip())
                origin = add(_node(node, 'source', sub_id), 'source',
                             _source_label(source_titles[sub_id], subject))
                nodes[origin]['url'] = subject
                edge(rnode, origin, 'cites')
            if isinstance(target, str) and target in record_ids:
                edge(origin, record_ids[target], item['type'], status)
            elif isinstance(target, str):
                warnings.append(f'{rid}: a relation target is not in the public export')
            elif isinstance(url, str) and safe_url(url):
                sid = source_id(url)
                if sid:
                    source_urls[sid] = url
                    if item.get('target_label'):
                        source_titles[sid].add(item['target_label'].strip())
                    snode = add(_node(node, 'source', sid), 'source',
                                _source_label(source_titles[sid], url))
                    nodes[snode]['url'] = url
                    edge(origin, snode, item['type'], status)

    for sid, titles in source_titles.items():
        nid = _node(node, 'source', sid)
        if nid in nodes:
            nodes[nid]['label'] = _source_label(titles, source_urls.get(sid, nid))

    edges = [dict(zip(('source', 'target', 'type', 'origin'), item))
             for item in sorted(edge_set)]

    features = defaultdict(set)
    for record in rows:
        rnode = record_ids[record['id']]
        for topic in record.get('topics') or []:
            features[rnode].add(_node(node, 'topic', slug(topic)))
        for source in record.get('sources') or []:
            url = source.get('url') if isinstance(source, dict) else None
            sid = source_id(url) if url and safe_url(url) else None
            if sid:
                features[rnode].add(_node(node, 'source', sid))

    frequency = Counter(feature for values in features.values() for feature in values)
    total = len(rows)
    # Features shared by more than a tenth of the records are too broad to suggest on their own.
    rare_cutoff = max(2, total // 10)
    generic_topics = {_node(node, 'topic', key) for key in _generic_topics(root)}
    record_edges = {(item['source'], item['target']) for item in edges
                    if item['type'] in RECORD_LINK_TYPES}
    record_pairs = {frozenset(pair) for pair in record_edges}

    suggestions = []
    for left, right in combinations(sorted(record_ids.values()), 2):
        pair = frozenset((left, right))
        if pair in record_pairs:
            continue
        shared = features[left] & features[right]
        if not shared:
            continue
        specific = [feature for feature in shared
                    if frequency[feature] <= rare_cutoff and feature not in generic_topics]
        if not specific:
            continue
        weights = {feature: math.log((total + 1) / (frequency[feature] + 1)) + 1
                   for feature in shared}
        union = features[left] | features[right]
        score = sum(weights.values()) / max(1, len(union))
        reasons = [{'id': feature, 'label': nodes[feature]['label'],
                    'frequency': frequency[feature], 'weight': round(weights[feature], 4),
                    'specific': feature in specific}
                   for feature in sorted(shared)]
        suggestions.append({
            'source': left,
            'target': right,
            'type': 'candidate-association',
            'origin': 'shared-features',
            'status': 'suggested',
            'score': round(score, 6),
            'reasons': reasons,
            'explanation': 'Shared uncommon feature(s): ' + ', '.join(
                nodes[feature]['label'] for feature in sorted(specific)),
        })
    suggestions.sort(key=lambda item: (-item['score'], item['source'], item['target']))
    suggestions = suggestions[:max(0, suggestion_limit)]

    record_adj = defaultdict(set)
    for left, right in record_edges:
        record_adj[left].add(right)
        record_adj[right].add(left)
    seen, components = set(), 0
    for start in record_ids.values():
        if start in seen:
            continue
        components += 1
        stack = [start]
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.add(current)
            stack.extend(record_adj[current] - seen)

    # Distinctions the exploration amendment asks for: explicit versus inferred, direct versus
    # topic connectivity, and specific versus widely cited sources. None is a quality score.
    record_node_ids = set(record_ids.values())
    record_topics = {}
    for record in rows:
        record_topics[record_ids[record['id']]] = {
            _node(node, 'topic', slug(topic)) for topic in record.get('topics') or []
            if slug(topic)}
    direct_edges = [edge for edge in edges
                    if edge['type'] in ('references', 'investigates', 'supersedes')]
    typed_edges = [edge for edge in edges if edge['type'] in _RELATION_TYPES]
    cross_topic = 0
    for edge in edges:
        if edge['type'] not in RECORD_LINK_TYPES:
            continue
        if edge['source'] not in record_node_ids or edge['target'] not in record_node_ids:
            continue
        if not (record_topics.get(edge['source'], set())
                & record_topics.get(edge['target'], set())):
            cross_topic += 1
    evidenced_claims = {edge['target'] for edge in edges
                        if str(edge['type']).startswith('evidence-')}
    claim_node_ids = {node_id for node_id, item in nodes.items() if item['type'] == 'claim'}
    citing_records = defaultdict(set)
    for edge in edges:
        if edge['type'] == 'cites' and edge['source'] in record_node_ids:
            citing_records[edge['target']].add(edge['source'])
    specificity = Counter()
    for source_node, citers in citing_records.items():
        if nodes[source_node]['type'] != 'source':
            continue
        if len(citers) == 1:
            specificity['single-record'] += 1
        elif len(citers) <= 3:
            specificity['shared-two-or-three'] += 1
        else:
            specificity['widely-cited'] += 1
    evidence_types = Counter()
    for record in rows:
        for item in record.get('evidence') or []:
            if isinstance(item, dict) and item.get('type'):
                evidence_types[item['type']] += 1

    metrics = {
        'records': total,
        'nodes': len(nodes),
        'edges': len(edges),
        'suggestions': len(suggestions),
        'direct_record_relationships': len(direct_edges),
        'typed_relations': {
            'documented': sum(1 for edge in typed_edges if edge.get('origin') == 'documented'),
            'proposed': sum(1 for edge in typed_edges if edge.get('origin') == 'proposed'),
            'hypothesis': sum(1 for edge in typed_edges if edge.get('origin') == 'hypothesis'),
        },
        'broad_topic_edges': sum(1 for edge in edges if edge['type'] == 'has-topic'
                                and edge['target'] in generic_topics),
        'cross_topic_record_relationships': cross_topic,
        'claims_without_linked_evidence': len(claim_node_ids - evidenced_claims),
        'source_specificity': dict(sorted(specificity.items())),
        'evidence_by_type': dict(sorted(evidence_types.items())),
        'nodes_by_type': dict(sorted(Counter(item['type'] for item in nodes.values()).items())),
        'edges_by_type': dict(sorted(Counter(item['type'] for item in edges).items())),
        'claims': sum(len(record.get('claims') or []) for record in rows),
        'evidence': sum(len(record.get('evidence') or []) for record in rows),
        'questions': sum(1 for record in rows if record.get('type') == 'question'),
        'experiments': sum(1 for record in rows if record.get('type') == 'experiment'),
        'topics': sum(1 for item in nodes.values() if item['type'] == 'topic'),
        'shared_sources': sum(1 for item in nodes.values()
                              if item['type'] == 'source' and frequency[item['id']] > 1),
        'records_without_shared_features': sum(
            not any(frequency[feature] > 1 for feature in features[record_ids[record['id']]])
            for record in rows),
        'records_without_record_edges': sum(
            not record_adj[record_ids[record['id']]] for record in rows),
        'record_components': components,
    }

    content = {'schema_version': SCHEMA_VERSION, 'nodes': sorted(nodes.values(),
                                                                 key=lambda item: item['id']),
               'edges': edges, 'suggestions': suggestions, 'metrics': metrics}
    fingerprint = hashlib.sha256(
        json.dumps(content, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()
    manifest = {
        'schema_version': SCHEMA_VERSION,
        'node': node,
        'audience': audience,
        'record_count': total,
        'node_count': len(nodes),
        'edge_count': len(edges),
        'suggestion_count': len(suggestions),
        'fingerprint': fingerprint,
        'files': ['nodes.json', 'edges.json', 'suggestions.json', 'metrics.json'],
        'edge_types': EDGE_TYPES,
        'generic_topics': sorted(generic_topics),
        'warnings': sorted(set(warnings)),
    }
    return {'manifest': manifest, 'nodes': content['nodes'], 'edges': edges,
            'suggestions': suggestions, 'metrics': metrics}


def write_graph(graph, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for name in ('nodes', 'edges', 'suggestions', 'metrics'):
        (out / f'{name}.json').write_text(
            json.dumps(graph[name], indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    (out / 'manifest.json').write_text(
        json.dumps(graph['manifest'], indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return out


def load_graph(directory):
    directory = Path(directory)
    data = {}
    for name in ('manifest', 'nodes', 'edges', 'suggestions', 'metrics'):
        path = directory / f'{name}.json'
        if not path.exists():
            raise FileNotFoundError(f'{path} is missing; run graph build first')
        data[name] = json.loads(path.read_text(encoding='utf-8'))
    return data


def shortest_path(graph, start, end, max_hops=4):
    nodes = {item['id'] for item in graph['nodes']}
    if start not in nodes or end not in nodes:
        return None
    adjacency = defaultdict(list)
    for edge in graph['edges']:
        adjacency[edge['source']].append((edge['target'], edge))
        adjacency[edge['target']].append((edge['source'], edge))
    queue = deque([(start, [])])
    seen = {start}
    while queue:
        current, steps = queue.popleft()
        if current == end:
            return steps
        if len(steps) >= max_hops:
            continue
        for target, edge in adjacency[current]:
            if target in seen:
                continue
            seen.add(target)
            step = {'from': current, 'to': target, 'edge': edge}
            if edge['source'] != current:
                step['direction'] = 'reverse'
            queue.append((target, steps + [step]))
    return None


def record_node(node, record_id):
    return _node(node, 'record', record_id)


def neighborhoods(graph):
    """Per-record backlinks, shared sources and suggestions for a page section."""
    nodes = {item['id']: item for item in graph['nodes']}
    prefix = f"oln:{graph['manifest']['node']}:record:"

    def short(node_id):
        return node_id[len(prefix):] if node_id.startswith(prefix) else node_id

    record_ids = {node_id for node_id, item in nodes.items() if item['type'] == 'record'}
    cites, source_records, backlinks = defaultdict(set), defaultdict(set), defaultdict(list)
    for edge in graph['edges']:
        if edge['type'] == 'cites' and edge['source'] in record_ids:
            cites[edge['source']].add(edge['target'])
            source_records[edge['target']].add(edge['source'])
        elif (edge['type'] == 'references' and edge['source'] in record_ids
              and edge['target'] in record_ids):
            backlinks[edge['target']].append(edge['source'])

    suggestion_map = defaultdict(list)
    for suggestion in graph['suggestions']:
        if suggestion['source'] in record_ids and suggestion['target'] in record_ids:
            suggestion_map[suggestion['source']].append((suggestion, suggestion['target']))
            suggestion_map[suggestion['target']].append((suggestion, suggestion['source']))

    result = {}
    for rid in record_ids:
        shared = []
        for sid in sorted(cites[rid]):
            others = sorted(source_records[sid] - {rid})
            if not others:
                continue
            shared.append({
                'label': nodes[sid]['label'],
                'url': nodes[sid].get('url', ''),
                'records': [{'id': short(other), 'title': nodes[other]['label']}
                            for other in others],
            })
        suggestions = []
        for suggestion, other in sorted(
                suggestion_map[rid], key=lambda item: (-item[0]['score'], item[1])):
            suggestions.append({
                'id': short(other),
                'title': nodes[other]['label'],
                'score': suggestion['score'],
                'explanation': suggestion['explanation'],
            })
        result[short(rid)] = {
            'backlinks': [{'id': short(other), 'title': nodes[other]['label']}
                          for other in sorted(backlinks[rid])],
            'shared_sources': shared[:5],
            'suggestions': suggestions[:5],
        }
    return result


def neighbors(graph, record_id, limit=20):
    """Adjacent graph nodes for one record, with edge type and direction."""
    nodes = {item['id']: item for item in graph['nodes']}
    if record_id not in nodes or nodes[record_id]['type'] != 'record':
        return None
    found = []
    for edge in graph['edges']:
        if edge['source'] == record_id:
            other, direction = edge['target'], 'out'
        elif edge['target'] == record_id:
            other, direction = edge['source'], 'in'
        else:
            continue
        item = nodes.get(other)
        if item is None:
            continue
        entry = {'id': other, 'type': item['type'], 'title': item['label'],
                 'relationship': edge['type'], 'direction': direction}
        if item.get('url'):
            entry['url'] = item['url']
        found.append(entry)
    found.sort(key=lambda item: (item['type'], item['relationship'], item['id']))
    return found[:max(0, limit)]


def find_paths(graph, start, end, max_hops=4, limit=3, max_work=None, stats=None):
    """Up to `limit` simple paths, shortest first; directed edges are marked when reversed.

    Path enumeration grows quickly with depth on a graph with busy topic and source nodes.
    `max_work` caps the number of partial paths queued; once it is reached nothing new is
    queued, the paths already queued are still checked, and `stats['exhausted']` is set.
    The remote MCP server (workers/mcp) implements the same algorithm and budget, so both
    return the same paths for the same graph.
    """
    nodes = {item['id'] for item in graph['nodes']}
    if stats is not None:
        stats['exhausted'] = False
    if start not in nodes or end not in nodes:
        return []
    adjacency = defaultdict(list)
    for edge in graph['edges']:
        adjacency[edge['source']].append((edge['target'], edge))
        adjacency[edge['target']].append((edge['source'], edge))
    results = []
    queue = deque([(start, [], {start})])
    work = 1
    while queue and len(results) < limit:
        current, steps, seen = queue.popleft()
        if current == end:
            results.append(steps)
            continue
        if len(steps) >= max_hops:
            continue
        if max_work is not None and work >= max_work:
            if stats is not None:
                stats['exhausted'] = True
            continue
        for target, edge in adjacency[current]:
            if target in seen:
                continue
            if max_work is not None and work >= max_work:
                if stats is not None:
                    stats['exhausted'] = True
                break
            step = {'from': current, 'to': target, 'edge': edge}
            if edge['source'] != current:
                step['direction'] = 'reverse'
            queue.append((target, steps + [step], seen | {target}))
            work += 1
    return results


PATH_MODES = ('records', 'edges', 'alternative', 'all')


def _enumerate_paths(graph, start, end, max_hops, max_work, cap):
    """Breadth-first simple paths, shortest first, up to `cap`, with the usual work budget."""
    adjacency = defaultdict(list)
    for edge in graph['edges']:
        adjacency[edge['source']].append((edge['target'], edge))
        adjacency[edge['target']].append((edge['source'], edge))
    results = []
    queue = deque([(start, [], {start})])
    work = 1
    exhausted = False
    while queue and len(results) < cap:
        current, steps, seen = queue.popleft()
        if current == end:
            results.append(steps)
            continue
        if len(steps) >= max_hops:
            continue
        if max_work is not None and work >= max_work:
            exhausted = True
            continue
        for target, edge in adjacency[current]:
            if target in seen:
                continue
            if max_work is not None and work >= max_work:
                exhausted = True
                break
            step = {'from': current, 'to': target, 'edge': edge}
            if edge['source'] != current:
                step['direction'] = 'reverse'
            queue.append((target, steps + [step], seen | {target}))
            work += 1
    return results, exhausted, work


def _path_nodes(steps):
    if not steps:
        return []
    return [steps[0]['from']] + [step['to'] for step in steps]


def _edge_key(step):
    edge = step['edge']
    return (edge.get('source'), edge.get('target'), edge.get('type'),
            step.get('direction', 'forward'), edge.get('origin') or '')


def _degrees(graph):
    degrees = Counter()
    for edge in graph['edges']:
        degrees[edge['source']] += 1
        degrees[edge['target']] += 1
    return degrees


def score_path(steps, graph, nodes=None, degrees=None, ranking=None, generic_topics=None):
    """A score for one route, and the reasons behind it.

    The score is the sum of its edge weights divided by the square root of the hop count, with
    a penalty for passing through a hub node. It orders routes for a reader; it never removes an
    edge, and a low score is not a judgement about the records at either end.
    """
    ranking = ranking or DEFAULT_RANKING
    weights = ranking['edge_weights']
    nodes = nodes or {item['id']: item for item in graph['nodes']}
    degrees = degrees if degrees is not None else _degrees(graph)
    generic_topics = set(generic_topics or graph['manifest'].get('generic_topics') or [])
    total = 0.0
    reasons = []
    for step in steps:
        edge = step['edge']
        etype = edge.get('type')
        if etype in _RELATION_TYPES:
            status = edge.get('origin') or 'proposed'
            total += weights.get(status, weights['proposed'])
            reasons.append(f'{status} relation ({etype})')
        elif etype == 'has-topic':
            topic = str(edge['target']).rsplit(':', 1)[-1]
            if edge['target'] in generic_topics:
                total += weights['generic_topic']
                reasons.append(f'broad topic ({topic})')
            else:
                total += weights['has-topic']
                reasons.append(f'topic ({topic})')
        elif str(etype).startswith('evidence-'):
            total += weights['evidence']
            reasons.append(f'{etype} from a source')
        else:
            total += weights.get(etype, weights['other'])
            reasons.append(str(etype))
    hubs = 0
    for node_id in _path_nodes(steps)[1:-1]:
        degree = degrees.get(node_id, 0)
        if degree > ranking['hub_degree']:
            hubs += 1
            label = (nodes.get(node_id) or {}).get('label', node_id)
            reasons.append(f'hub {label} (degree {degree})')
    hops = max(1, len(steps))
    # Mean edge weight, not the sum: otherwise every extra hop would raise the score and a
    # two-hop route through a busy record would outrank a direct relationship.
    total = total / hops
    total -= ranking['hub_penalty'] * hubs
    total -= ranking['hop_penalty'] * (hops - 1)
    counts = Counter(reasons)
    explained = [f'{reason} x{count}' if count > 1 else reason
                 for reason, count in counts.items()]
    return round(total, 4), explained


def rank_paths(graph, start, end, max_hops=4, limit=3, max_work=None,
               mode='records', ranking=None, stats=None):
    """Paths between two nodes, grouped, scored and explained.

    Modes:
      records      one entry per node sequence; parallel edges and reversed directions are
                   merged into it, so two records that cite each other appear once.
      edges        one entry per directional edge sequence, so parallel edges stay separate.
      alternative  record sequences, then a greedy selection that penalises overlap between
                   routes, for a reader who wants different routes rather than the shortest.
      all          no grouping: the raw shortest-first paths, as find_paths returns them.

    Each entry keeps every underlying path in `variants`, so provenance is not lost by grouping.
    """
    nodes = {item['id']: item for item in graph['nodes']}
    if start not in nodes or end not in nodes:
        return []
    if mode not in PATH_MODES:
        raise ValueError(f'unknown mode {mode!r}; expected one of {", ".join(PATH_MODES)}')
    ranking = ranking or DEFAULT_RANKING
    cap = max(limit * 10, 40)
    raw, exhausted, work = _enumerate_paths(graph, start, end, max_hops,
                                            max_work if max_work is not None else 10000, cap)
    if stats is not None:
        stats['exhausted'] = exhausted
        stats['candidates'] = len(raw)
        stats['work'] = work
    degrees = _degrees(graph)
    generic_topics = set(graph['manifest'].get('generic_topics') or [])

    groups = {}
    order = []
    for steps in raw:
        node_seq = tuple(_path_nodes(steps))
        if mode == 'all':
            key = ('path', len(order))
        elif mode == 'edges':
            key = tuple(_edge_key(step) for step in steps)
        else:
            key = node_seq
        if key not in groups:
            groups[key] = {'steps': steps, 'records': list(node_seq),
                           'variants': [], 'merged': 0}
            order.append(key)
        groups[key]['variants'].append([_edge_key(step) for step in steps])
        groups[key]['merged'] += 1

    candidates = []
    for key in order:
        group = groups[key]
        score, reasons = score_path(group['steps'], graph, nodes, degrees, ranking,
                                    generic_topics)
        candidates.append({
            'records': group['records'],
            'hops': len(group['steps']),
            'score': score,
            'reasons': reasons,
            'merged': group['merged'],
            'edge_variants': len({tuple(variant) for variant in group['variants']}),
            'steps': group['steps'],
        })
    if stats is not None:
        stats['groups'] = len(candidates)

    candidates.sort(key=lambda item: (-item['score'], item['hops'], item['records']))
    if mode != 'alternative':
        return candidates[:max(0, limit)]

    selected = []
    overlap_penalty = ranking['diverse_overlap_penalty']
    remaining = list(candidates)
    while remaining and len(selected) < max(0, limit):
        best, best_rank = None, None
        for candidate in remaining:
            inner = set(candidate['records'][1:-1])
            penalty = 0.0
            if inner and selected:
                overlaps = []
                for chosen in selected:
                    other = set(chosen['records'][1:-1])
                    union = inner | other
                    overlaps.append(len(inner & other) / len(union) if union else 0.0)
                penalty = overlap_penalty * max(overlaps)
            rank = candidate['score'] - penalty
            if best_rank is None or rank > best_rank:
                best, best_rank = candidate, rank
        selected.append(best)
        remaining.remove(best)
    return selected


def knowledge_gaps(graph, rows):
    """Deterministic review opportunities derived from the public graph.

    These are not quality judgements: a new or specialised record may reasonably have no
    neighbours, and a claim may be intentionally record-level rather than evidence-linked.
    """
    nodes = {item['id']: item for item in graph['nodes']}
    prefix = f"oln:{graph['manifest']['node']}:record:"

    def short(node_id):
        return node_id[len(prefix):] if node_id.startswith(prefix) else node_id

    record_ids = {node_id for node_id, item in nodes.items() if item['type'] == 'record'}
    record_edges = set()
    for edge in graph['edges']:
        if (edge['type'] in RECORD_LINK_TYPES
                and edge['source'] in record_ids and edge['target'] in record_ids):
            record_edges.add(edge['source'])
            record_edges.add(edge['target'])

    by_id = {record['id']: record for record in rows}
    question_ids = {record['id'] for record in rows if record.get('type') == 'question'}
    experiment_questions = {record.get('question') for record in rows
                            if record.get('type') == 'experiment' and record.get('question')}

    claims_without_evidence = []
    for record in rows:
        evidence_claims = {item.get('claim') for item in record.get('evidence') or []
                           if isinstance(item, dict)}
        for claim in record.get('claims') or []:
            if not isinstance(claim, dict) or not claim.get('id'):
                continue
            if claim['id'] not in evidence_claims:
                claims_without_evidence.append({
                    'record': record['id'], 'claim': claim['id'],
                    'text': claim.get('text', '')})

    feature_counts = Counter()
    record_features = {}
    for record in rows:
        features = set()
        for topic in record.get('topics') or []:
            features.add('topic:' + slug(topic))
        for source in record.get('sources') or []:
            url = source.get('url') if isinstance(source, dict) else None
            sid = source_id(url) if url and safe_url(url) else None
            if sid:
                features.add('source:' + sid)
        record_features[record['id']] = features
        feature_counts.update(features)

    return {
        'records_without_edges': [record['id'] for record in rows
                                  if prefix + record['id'] not in record_edges],
        'claims_without_evidence': claims_without_evidence,
        'questions_without_experiments': [record['id'] for record in rows
                                           if record['id'] in question_ids
                                           and record['id'] not in experiment_questions],
        'experiments_without_questions': [record['id'] for record in rows
                                          if record.get('type') == 'experiment'
                                          and not record.get('question')],
        'records_without_shared_features': [
            record['id'] for record in rows
            if not any(feature_counts[feature] > 1
                       for feature in record_features[record['id']])],
    }
