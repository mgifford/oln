"""A small, read-only MCP server over this node's public records.

stdio JSON-RPC, no dependencies, no writes, no network. It serves the same public shape the
site does: approved records only, with their sources, claims and verification. Pending records
and private drafts are never exposed.

The tool names, descriptions, input schemas and limits live in schemas/mcp-tools.json, which
the remote server in workers/mcp loads too. Both are checked against the same fixtures in
tests/fixtures/mcp, so the local and remote servers answer the same way.
"""
import json
import re
import sys
from pathlib import Path

from .build import llms_text, records as public_records, source_catalogue
from .claims import build_claims, by_id as claim_by_id, search as search_claim_index
from .graph import build_graph, find_paths, neighborhoods, neighbors
from .model import load
from .version import read_version

CONTRACT_PATH = Path(__file__).resolve().parent.parent / 'schemas/mcp-tools.json'
CONTRACT = json.loads(CONTRACT_PATH.read_text(encoding='utf-8'))
LIMITS = CONTRACT['limits']

PROTOCOL = CONTRACT['fallback_protocol_version']
SERVER = CONTRACT['server_name']
MAX_HOPS = LIMITS['hops_max']
MAX_PATHS = LIMITS['paths_max']
TOOLS = CONTRACT['tools']
TOOL_SCHEMAS = {tool['name']: tool['inputSchema'] for tool in TOOLS}
RESOURCES = CONTRACT['resources']

INVALID_PARAMS = -32602
INTERNAL_ERROR = -32603


class RpcError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code
        self.message = message


def _cfg(root):
    return load(Path(root) / 'config/node.json')


def _rows(root):
    return public_records(Path(root))


def _url(root, record_id):
    base = (_cfg(root).get('base_url') or '').rstrip('/')
    return f'{base}/records/{record_id}/' if base else f'records/{record_id}/'


def _snapshot(root):
    path = Path(root) / 'site/federation.json'
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding='utf-8')).get('snapshot_id')
    except ValueError:
        return None


def _citation(root, record):
    cfg = _cfg(root)
    author = cfg.get('maintainer')
    if isinstance(author, dict):
        author = author.get('name')
    author = author or cfg.get('name', '')
    date = record.get('updated_at') or record.get('captured_at') or ''
    suffix = f', {date}' if date else ''
    title = str(record.get('title', record['id'])).rstrip(' .!?')
    text = (f'{author}. "{title}." {cfg.get("name", "")}'
            f'{suffix}. {_url(root, record["id"])}')
    citation = {'text': text, 'identifier': record['id'], 'url': _url(root, record['id'])}
    snapshot = _snapshot(root)
    if snapshot:
        citation['snapshot'] = snapshot
    return citation


def _claims(root):
    path = Path(root) / 'site/claims.json'
    if path.exists():
        try:
            return json.loads(path.read_text(encoding='utf-8'))
        except ValueError:
            pass
    cfg = _cfg(root)
    return build_claims(cfg['id'], _rows(root), cfg.get('base_url', ''), _snapshot(root))


def _record_payload(root, record):
    payload = dict(record)
    payload['url'] = _url(root, record['id'])
    payload['citation'] = _citation(root, record)
    snapshot = _snapshot(root)
    if snapshot:
        payload['snapshot'] = snapshot
    return payload


STOPWORDS = frozenset('''a an and are as at be been but by can could do does for from
how in into is it its of on or should that the their them then there these this to was
were what when where which who why will with would about each other between over under'''.split())


def _terms(query):
    terms = []
    for term in re.findall(r'[a-z0-9]+', (query or '').lower()):
        if term in STOPWORDS:
            continue
        if len(term) > 4 and term.endswith('s') and not term.endswith('ss'):
            term = term[:-1]
        terms.append(term)
    return terms


def _score(record, terms):
    """Return (weighted score, number of query terms matched).

    A partial match is still useful for a natural-language question; the caller ranks
    records by how many terms matched before the weighted score.
    """
    title = str(record.get('title') or '').lower()
    summary = str(record.get('summary') or '').lower()
    notes = str(record.get('notes') or '').lower()
    topics = ' '.join(str(item) for item in record.get('topics') or []).lower()
    kind = str(record.get('type') or '').lower()
    rid = str(record.get('id') or '').lower()
    score = 0
    matched = 0
    for term in terms:
        if term in title:
            score += 8
            matched += 1
        elif term in summary:
            score += 4
            matched += 1
        elif term in topics:
            score += 3
            matched += 1
        elif term in kind:
            score += 3
            matched += 1
        elif term in notes:
            score += 2
            matched += 1
        elif term in rid:
            score += 2
            matched += 1
    return score, matched


def _offset(args, maximum):
    value = args.get('offset', 0)
    if not isinstance(value, int) or isinstance(value, bool):
        value = 0
    return min(max(value, 0), maximum)


def _list_item(root, record):
    item = {'id': record['id'], 'title': record.get('title', ''),
            'summary': record.get('summary', ''), 'type': record.get('type', ''),
            'topics': record.get('topics', []),
            'verification': record.get('verification', 'unverified'),
            'review_status': record.get('review_status', ''),
            'updated_at': record.get('updated_at'), 'url': _url(root, record['id'])}
    if record.get('question_status'):
        item['question_status'] = record['question_status']
    return item


def _filtered(rows, args):
    kind = str(args.get('type') or '').strip().lower()
    topic = str(args.get('topic') or '').strip().lower()
    verification = str(args.get('verification') or '').strip().lower()
    question = str(args.get('question_status') or '').strip().lower()
    for record in rows:
        if kind and str(record.get('type', '')).lower() != kind:
            continue
        if topic and topic not in [str(value).lower() for value in record.get('topics') or []]:
            continue
        if verification and str(record.get('verification', '')).lower() != verification:
            continue
        if question and str(record.get('question_status', '')).lower() != question:
            continue
        yield record


def _topics_payload(root):
    cfg = _cfg(root)
    base = (cfg.get('base_url') or '').rstrip('/')
    meta = {}
    path = Path(root) / 'site/topics.json'
    if path.exists():
        try:
            for item in json.loads(path.read_text(encoding='utf-8')).get('topics', []):
                if isinstance(item, dict) and item.get('id'):
                    meta[item['id']] = item
        except ValueError:
            pass
    labels = {}
    topic_path = Path(root) / 'config/topics.json'
    if topic_path.exists():
        try:
            data = json.loads(topic_path.read_text(encoding='utf-8'))
            labels = {item['id']: item for item in data.get('topics', [])
                      if isinstance(item, dict) and item.get('id')}
        except ValueError:
            pass
    counts = {}
    for record in _rows(root):
        for topic in record.get('topics') or []:
            key = str(topic).strip().lower()
            counts[key] = counts.get(key, 0) + 1
    result = []
    for topic in sorted(set(meta) | set(counts) | set(labels)):
        entry = meta.get(topic, {})
        label = entry.get('label') or labels.get(topic, {}).get('label') or topic
        description = entry.get('description') or labels.get(topic, {}).get('description', '')
        result.append({'id': topic, 'label': label, 'description': description,
                       'records': counts.get(topic, 0),
                       'url': entry.get('url') or (f'{base}/topics/{topic}.html' if base
                                                   else f'topics/{topic}.html')})
    return result


def _arguments(name, args):
    """Check arguments against the shared schema; unknown names are ignored.

    The remote server applies exactly these rules (workers/mcp/src/contract.ts).
    """
    schema = TOOL_SCHEMAS[name]
    if args is None:
        args = {}
    if not isinstance(args, dict):
        raise RpcError(INVALID_PARAMS, 'arguments must be an object')
    for key in schema.get('required', []):
        if args.get(key) is None:
            raise RpcError(INVALID_PARAMS, f'missing required argument {key!r}')
    checked = {}
    for key, spec in schema.get('properties', {}).items():
        value = args.get(key)
        if value is None:
            continue
        if spec['type'] == 'string':
            if not isinstance(value, str):
                raise RpcError(INVALID_PARAMS, f'argument {key!r} must be a string')
            if len(value) > spec.get('maxLength', len(value)):
                raise RpcError(INVALID_PARAMS,
                               f"argument {key!r} is longer than {spec['maxLength']} characters")
        elif spec['type'] == 'integer':
            if not isinstance(value, int) or isinstance(value, bool):
                raise RpcError(INVALID_PARAMS, f'argument {key!r} must be an integer')
        checked[key] = value
    return checked


def _int(args, key, default, maximum, minimum=1):
    """Missing or 0 means the default; anything else is clamped into range."""
    value = args.get(key) or default
    return min(max(value, minimum), maximum)


def _compact(payload):
    """JSON without indentation: clients parse it, and whitespace costs model tokens."""
    return json.dumps(payload, ensure_ascii=False, separators=(',', ':'))


def _bounded(text, hint='narrow the request'):
    if len(text) > LIMITS['result_max_chars']:
        raise RpcError(INTERNAL_ERROR,
                       f"result is {len(text)} characters, over the limit of "
                       f"{LIMITS['result_max_chars']}; {hint}")
    return text


def _text_result(payload):
    return {'content': [{'type': 'text', 'text': _bounded(_compact(payload))}]}


def _graph(root):
    return build_graph(root)


def _resolve(graph, value):
    if value.startswith('oln:'):
        return value
    return f"oln:{graph['manifest']['node']}:record:{value}"


def _call(root, name, args):
    if name not in TOOL_SCHEMAS:
        raise RpcError(INVALID_PARAMS, f'unknown tool {name!r}')
    args = _arguments(name, args)
    if name == 'search_records':
        limit = _int(args, 'limit', LIMITS['search_default'], LIMITS['search_max'])
        offset = _offset(args, LIMITS['offset_max'])
        terms = _terms(args.get('query', ''))
        scored = []
        for record in _filtered(_rows(root), args):
            score, matched = _score(record, terms)
            if terms and matched == 0:
                continue
            scored.append((matched, score, record))
        scored.sort(key=lambda item: (-item[0], -item[1], item[2].get('title', '').lower(),
                                      item[2]['id']))
        return _text_result([_list_item(root, record)
                             for _matched, _score_value, record in scored[offset:offset + limit]])
    if name == 'list_records':
        rows = list(_filtered(_rows(root), args))
        sort = str(args.get('sort') or 'recent').strip().lower()
        if sort == 'title':
            rows.sort(key=lambda record: (record.get('title', '').lower(), record['id']))
        else:
            rows.sort(key=lambda record: (record.get('updated_at')
                                          or record.get('captured_at') or '', record['id']),
                      reverse=True)
        limit = _int(args, 'limit', LIMITS['list_default'], LIMITS['list_max'])
        offset = _offset(args, LIMITS['offset_max'])
        return _text_result([_list_item(root, record) for record in rows[offset:offset + limit]])
    if name == 'recent_changes':
        limit = _int(args, 'limit', LIMITS['changes_default'], LIMITS['changes_max'])
        since = str(args.get('since') or '').strip()
        rows = sorted(_rows(root),
                      key=lambda record: (record.get('updated_at')
                                          or record.get('captured_at') or '', record['id']),
                      reverse=True)
        found = []
        for record in rows:
            date = record.get('updated_at') or record.get('captured_at') or ''
            if since and date < since:
                continue
            found.append({'id': record['id'], 'title': record.get('title', ''),
                          'type': record.get('type', ''), 'updated_at': date,
                          'url': _url(root, record['id'])})
            if len(found) >= limit:
                break
        return _text_result(found)
    if name == 'get_record':
        for record in _rows(root):
            if record['id'] == args['id']:
                return _text_result(_record_payload(root, record))
        raise RpcError(INVALID_PARAMS, f"no approved public record {args['id']!r}")
    if name == 'list_topics':
        return _text_result(_topics_payload(root))
    if name in ('list_sources', 'get_source'):
        catalogue = source_catalogue(_rows(root))
        if name == 'list_sources':
            query = args.get('query', '').strip().lower()
            if query:
                catalogue = [entry for entry in catalogue
                             if query in entry['url'].lower()
                             or any(query in title.lower() for title in entry['titles'])]
            limit = _int(args, 'limit', LIMITS['sources_default'], LIMITS['sources_max'])
            return _text_result(catalogue[:limit])
        for entry in catalogue:
            if entry['id'] == args['id']:
                return _text_result(entry)
        raise RpcError(INVALID_PARAMS, f"no source {args['id']!r}")
    if name in ('search_claims', 'get_claim_evidence'):
        index = _claims(root)
        if name == 'search_claims':
            limit = _int(args, 'limit', LIMITS['claims_default'], LIMITS['claims_max'])
            return _text_result(search_claim_index(index, args['query'], limit))
        entry = claim_by_id(index, args['id'])
        if entry is None:
            raise RpcError(INVALID_PARAMS, f"no claim {args['id']!r}")
        return _text_result({
            'claim': entry,
            'record_level_evidence': (index.get('record_level_evidence') or {}).get(
                entry['record'], []),
            'record_url': entry['record_url'],
            'snapshot': index.get('snapshot_id'),
        })
    if name == 'get_neighbors':
        graph = _graph(root)
        found = neighbors(graph, _resolve(graph, args['id']),
                          _int(args, 'limit', LIMITS['neighbors_default'],
                               LIMITS['neighbors_max']))
        if found is None:
            raise RpcError(INVALID_PARAMS, f"no record {args['id']!r}")
        return _text_result(found)
    if name == 'find_paths':
        graph = _graph(root)
        stats = {}
        # Path enumeration grows quickly with depth, so a client cannot ask for more.
        paths = find_paths(graph, _resolve(graph, args['start']),
                           _resolve(graph, args['end']),
                           _int(args, 'max_hops', LIMITS['hops_default'], MAX_HOPS),
                           _int(args, 'limit', LIMITS['paths_default'], MAX_PATHS),
                           max_work=LIMITS['path_work_max'], stats=stats)
        if not paths and stats.get('exhausted'):
            raise RpcError(INVALID_PARAMS, 'path search stopped at its work limit before '
                                           'finding a path; try fewer hops')
        return _text_result(paths)
    if name == 'find_shared_sources':
        graph = _graph(root)
        short = _resolve(graph, args['id']).rsplit(':', 1)[-1]
        data = neighborhoods(graph).get(short, {})
        return _text_result(data.get('shared_sources', []))
    if name == 'get_graph_metrics':
        graph = _graph(root)
        return _text_result({'metrics': graph['metrics'],
                             'fingerprint': graph['manifest']['fingerprint']})
    # get_manifest
    path = Path(root) / 'site/federation.json'
    if path.exists():
        return _text_result(json.loads(path.read_text(encoding='utf-8')))
    cfg = _cfg(root)
    return _text_result({'name': cfg.get('name'), 'record_count': len(_rows(root)),
                         'resource_licence': cfg.get('content_licence'),
                         'software_licence': cfg.get('software_licence')})


def _read_resource(root, uri):
    rows = _rows(root)
    if uri == 'oln://llms.txt':
        return llms_text(_cfg(root), rows)
    if uri == 'oln://resources.json':
        return _compact(rows)
    if uri == 'oln://sources.json':
        return _compact({'schema_version': 1, 'sources': source_catalogue(rows)})
    if uri == 'oln://federation.json':
        path = Path(root) / 'site/federation.json'
        if path.exists():
            return path.read_text(encoding='utf-8')
        return json.dumps({'record_count': len(rows)}, indent=2)
    if uri == 'oln://topics.json':
        return _compact({'schema_version': 1, 'topics': _topics_payload(root)})
    if uri == 'oln://snapshot.json':
        path = Path(root) / 'site/snapshot.json'
        if path.exists():
            return path.read_text(encoding='utf-8')
        return _compact({'record_count': len(rows)})
    raise RpcError(INVALID_PARAMS, f'unknown resource {uri!r}')


def handle(root, method, params):
    root = Path(root)
    if method == 'initialize':
        return {'protocolVersion': params.get('protocolVersion') or PROTOCOL,
                'capabilities': {'tools': {}, 'resources': {}},
                'serverInfo': {'name': SERVER, 'version': read_version(root)},
                'instructions': CONTRACT['instructions']}
    if method == 'ping':
        return {}
    if method == 'tools/list':
        return {'tools': TOOLS}
    if method == 'tools/call':
        return _call(root, params.get('name', ''), params.get('arguments'))
    if method == 'resources/list':
        return {'resources': RESOURCES}
    if method == 'resources/read':
        uri = params.get('uri', '')
        mime = 'text/plain' if uri.endswith('.txt') else 'application/json'
        text = _bounded(_read_resource(root, uri), 'fetch the file from the site instead')
        return {'contents': [{'uri': uri, 'mimeType': mime, 'text': text}]}
    raise RpcError(-32601, f'unknown method {method!r}')


def serve(root, stdin=None, stdout=None):
    stdin = stdin or sys.stdin
    stdout = stdout or sys.stdout
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        message = None
        try:
            message = json.loads(line)
            if 'id' not in message:
                continue  # a notification gets no response
            response = {'jsonrpc': '2.0', 'id': message.get('id'),
                        'result': handle(root, message.get('method', ''),
                                         message.get('params') or {})}
        except RpcError as exc:
            response = {'jsonrpc': '2.0', 'id': (message or {}).get('id'),
                        'error': {'code': exc.code, 'message': exc.message}}
        except Exception as exc:  # noqa: BLE001 - never take the server down
            response = {'jsonrpc': '2.0', 'id': (message or {}).get('id'),
                        'error': {'code': INTERNAL_ERROR, 'message': str(exc)}}
        stdout.write(json.dumps(response, ensure_ascii=False) + '\n')
        stdout.flush()
