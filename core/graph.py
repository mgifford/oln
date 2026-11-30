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


def _source_label(titles, url):
    if titles:
        return sorted(titles)[0]
    return url


def build_graph(root, audience='public', suggestion_limit=SUGGESTION_LIMIT):
    root = Path(root)
    cfg = json.loads((root / 'config/node.json').read_text(encoding='utf-8'))
    node = cfg['id']
    rows = public_records(root, preview=False, audience=audience)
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
            claim = item.get('claim')
            target = claim_nodes.get(claim, rnode)
            stance = item.get('stance') or 'informs'
            edge(snode, target, 'evidence-' + slug(stance))

        for target in record.get('related') or []:
            if target in record_ids:
                edge(rnode, record_ids[target], 'references')
            else:
                warnings.append(f'{rid}: related target {target!r} is not in the public export')

        question = record.get('question')
        if question:
            if question in record_ids:
                edge(rnode, record_ids[question], 'investigates')
            else:
                warnings.append(f'{rid}: question {question!r} is not in the public export')

        for sup in record.get('supersedes') or []:
            target = sup.get('id') if isinstance(sup, dict) else sup
            if isinstance(target, str) and target in record_ids:
                edge(rnode, record_ids[target], 'supersedes')
            elif isinstance(target, str):
                warnings.append(f'{rid}: supersedes target {target!r} is not in the public export')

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
    record_edges = {(item['source'], item['target']) for item in edges
                    if item['type'] in ('references', 'investigates', 'supersedes')}
    record_pairs = {frozenset(pair) for pair in record_edges}

    suggestions = []
    for left, right in combinations(sorted(record_ids.values()), 2):
        pair = frozenset((left, right))
        if pair in record_pairs:
            continue
        shared = features[left] & features[right]
        if not shared:
            continue
        specific = [feature for feature in shared if frequency[feature] <= rare_cutoff]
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

    metrics = {
        'records': total,
        'nodes': len(nodes),
        'edges': len(edges),
        'suggestions': len(suggestions),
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
