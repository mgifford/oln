"""A small, read-only MCP server over this node's public records.

stdio JSON-RPC, no dependencies, no writes, no network. It serves the same public shape the
site does: approved records only, with their sources, claims and verification. Pending records
and private drafts are never exposed.
"""
import json
import sys
from pathlib import Path

from .build import llms_text, records as public_records, source_catalogue
from .graph import build_graph, find_paths, neighborhoods, neighbors
from .model import load, source_id
from .version import read_version

PROTOCOL = '2024-11-05'
SERVER = 'oln'
MAX_HOPS = 6
MAX_PATHS = 10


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
    return f'{base}/index.html#{record_id}' if base else f'index.html#{record_id}'


def _record_rows(root):
    rows = []
    for record in _rows(root):
        rows.append({
            'id': record['id'],
            'title': record.get('title', ''),
            'summary': record.get('summary', ''),
            'topics': record.get('topics', []),
            'type': record.get('type', ''),
            'verification': record.get('verification', 'unverified'),
            'url': _url(root, record['id']),
        })
    return rows


def _tool(name, description, properties=None, required=()):
    return {'name': name, 'description': description,
            'inputSchema': {'type': 'object',
                            'properties': properties or {},
                            'required': list(required)}}


TOOLS = [
    _tool('search_records', 'Search approved public records by text and optional topic.',
          {'query': {'type': 'string', 'description': 'Text to look for.'},
           'topic': {'type': 'string', 'description': 'Optional topic id.'},
           'limit': {'type': 'integer', 'description': 'Maximum results (default 10).'}},
          ['query']),
    _tool('get_record', 'Get one approved public record by id.',
          {'id': {'type': 'string'}}, ['id']),
    _tool('list_topics', 'List topics with the number of approved records in each.'),
    _tool('list_sources', 'List unique sources, optionally filtered by text (default 20; '
                          'read oln://sources.json for the whole catalogue).',
          {'query': {'type': 'string'},
           'limit': {'type': 'integer', 'description': 'Maximum results (default 20).'}}),
    _tool('get_source', 'Get one source and the records that cite it.',
          {'id': {'type': 'string'}}, ['id']),
    _tool('get_manifest', 'Get the federation manifest for this node.'),
    _tool('get_neighbors', 'List graph neighbors of a record.',
          {'id': {'type': 'string'}, 'limit': {'type': 'integer'}}, ['id']),
    _tool('find_paths', 'Find simple paths between two records (default 3 paths of up to 4 '
                        'hops; at most 10 paths of 6 hops).',
          {'start': {'type': 'string'}, 'end': {'type': 'string'},
           'max_hops': {'type': 'integer'}, 'limit': {'type': 'integer'}},
          ['start', 'end']),
    _tool('find_shared_sources', 'List sources a record shares with other records.',
          {'id': {'type': 'string'}}, ['id']),
    _tool('get_graph_metrics', 'Get graph counts and the content fingerprint.'),
]


def _graph(root):
    return build_graph(root)


def _resolve(graph, value):
    if value.startswith('oln:'):
        return value
    return f"oln:{graph['manifest']['node']}:record:{value}"


def _compact(payload):
    """JSON without indentation: clients parse it, and whitespace costs model tokens."""
    return json.dumps(payload, ensure_ascii=False, separators=(',', ':'))


def _text_result(payload):
    return {'content': [{'type': 'text', 'text': _compact(payload)}]}


def _call(root, name, args):
    rows = _rows(root)
    if name == 'search_records':
        query = (args.get('query') or '').strip().lower()
        topic = (args.get('topic') or '').strip()
        limit = int(args.get('limit') or 10)
        found = []
        for record in rows:
            if topic and topic not in record.get('topics', []):
                continue
            haystack = ' '.join(str(record.get(key, '')) for key in
                                ('id', 'title', 'summary', 'notes'))
            haystack += ' ' + ' '.join(record.get('topics', []))
            if query and query not in haystack.lower():
                continue
            found.append({'id': record['id'], 'title': record.get('title', ''),
                          'summary': record.get('summary', ''),
                          'topics': record.get('topics', []),
                          'verification': record.get('verification', 'unverified'),
                          'url': _url(root, record['id'])})
        return _text_result(found[:max(1, limit)])
    if name == 'get_record':
        for record in rows:
            if record['id'] == args.get('id'):
                return _text_result(record)
        raise RpcError(-32602, f"no approved public record {args.get('id')!r}")
    if name == 'list_topics':
        counts = {}
        for record in rows:
            for topic in record.get('topics', []):
                counts[topic] = counts.get(topic, 0) + 1
        return _text_result([{'id': topic, 'records': count}
                             for topic, count in sorted(counts.items())])
    if name in ('list_sources', 'get_source'):
        catalogue = source_catalogue(rows)
        if name == 'list_sources':
            query = (args.get('query') or '').strip().lower()
            if query:
                catalogue = [entry for entry in catalogue
                             if query in entry['url'].lower()
                             or any(query in title.lower() for title in entry['titles'])]
            return _text_result(catalogue[:max(1, int(args.get('limit') or 20))])
        for entry in catalogue:
            if entry['id'] == args.get('id'):
                return _text_result(entry)
        raise RpcError(-32602, f"no source {args.get('id')!r}")
    if name == 'get_neighbors':
        graph = _graph(root)
        found = neighbors(graph, _resolve(graph, args.get('id', '')),
                          int(args.get('limit') or 20))
        if found is None:
            raise RpcError(-32602, f"no record {args.get('id')!r}")
        return _text_result(found)
    if name == 'find_paths':
        graph = _graph(root)
        # Path enumeration grows quickly with depth, so a client cannot ask for more.
        paths = find_paths(graph, _resolve(graph, args.get('start', '')),
                           _resolve(graph, args.get('end', '')),
                           min(max(int(args.get('max_hops') or 4), 1), MAX_HOPS),
                           min(max(int(args.get('limit') or 3), 1), MAX_PATHS))
        return _text_result(paths)
    if name == 'find_shared_sources':
        graph = _graph(root)
        record_id = _resolve(graph, args.get('id', ''))
        short = record_id.rsplit(':', 1)[-1]
        data = neighborhoods(graph).get(short, {})
        return _text_result(data.get('shared_sources', []))
    if name == 'get_graph_metrics':
        graph = _graph(root)
        return _text_result({'metrics': graph['metrics'],
                             'fingerprint': graph['manifest']['fingerprint']})
    if name == 'get_manifest':
        path = Path(root) / 'site/federation.json'
        if path.exists():
            return _text_result(json.loads(path.read_text(encoding='utf-8')))
        cfg = _cfg(root)
        return _text_result({'name': cfg.get('name'), 'record_count': len(rows),
                             'resource_licence': cfg.get('content_licence'),
                             'software_licence': cfg.get('software_licence')})
    raise RpcError(-32601, f'unknown tool {name!r}')


def _resources(root):
    return [
        {'uri': 'oln://llms.txt', 'name': 'llms.txt', 'mimeType': 'text/plain',
         'description': 'What to read first.'},
        {'uri': 'oln://resources.json', 'name': 'records',
         'mimeType': 'application/json', 'description': 'Approved public records.'},
        {'uri': 'oln://sources.json', 'name': 'sources',
         'mimeType': 'application/json', 'description': 'Unique sources and citing records.'},
        {'uri': 'oln://federation.json', 'name': 'manifest',
         'mimeType': 'application/json', 'description': 'Federation manifest.'},
    ]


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
    raise RpcError(-32602, f'unknown resource {uri!r}')


def handle(root, method, params):
    root = Path(root)
    if method == 'initialize':
        return {'protocolVersion': params.get('protocolVersion') or PROTOCOL,
                'capabilities': {'tools': {}, 'resources': {}},
                'serverInfo': {'name': SERVER, 'version': read_version(root)},
                'instructions': ('Approved public records only. Read AGENTS.md first. '
                                 'Use search_records and get_record, and the graph tools '
                                 'get_neighbors, find_paths and find_shared_sources to explore '
                                 'connections. Cite the record URL, and never propose writes '
                                 'through this server: changes go through an issue or a pull '
                                 'request.')}
    if method == 'ping':
        return {}
    if method == 'tools/list':
        return {'tools': TOOLS}
    if method == 'tools/call':
        return _call(root, params.get('name', ''), params.get('arguments') or {})
    if method == 'resources/list':
        return {'resources': _resources(root)}
    if method == 'resources/read':
        uri = params.get('uri', '')
        mime = 'text/plain' if uri.endswith('.txt') else 'application/json'
        return {'contents': [{'uri': uri, 'mimeType': mime,
                              'text': _read_resource(root, uri)}]}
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
                        'error': {'code': -32603, 'message': str(exc)}}
        stdout.write(json.dumps(response, ensure_ascii=False) + '\n')
        stdout.flush()
