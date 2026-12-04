"""Probe a remote MCP server's advertised surface, without calling any of its tools.

A community may advertise an MCP server. What it advertises and what answers are different
facts, and both change. This probe records the second: whether the endpoint initialises over
Streamable HTTP, which protocol versions it accepts, and the tools, resources and prompts it
lists. It never sends `tools/call`, so it cannot search, ask, or write anything upstream; a tool
that is not marked read-only is flagged, not exercised.

Tool descriptions are the publisher's text and can carry instructions for an agent. The report
keeps each description's length and SHA-256 so a change is visible, not the text itself; a
person reads the text before deciding anything.

The report is deterministic apart from `probed_at`, so a second run with no upstream change
produces the same fingerprint.
"""
import hashlib, json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

from .sources import USER_AGENT

SCHEMA_VERSION = 1
DEFAULT_OUT = 'reports/mcp'
PROTOCOL_VERSIONS = ('2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05')
LIST_METHODS = (('tools', 'tools/list'), ('resources', 'resources/list'),
                ('prompts', 'prompts/list'))
CLIENT = {'name': 'oln-mcp-probe', 'version': '1'}


def post(url, payload, headers=None, timeout=60):
    """POST one JSON-RPC message. Returns (status, headers, body bytes)."""
    import urllib.error, urllib.request
    data = json.dumps(payload).encode('utf-8')
    request = urllib.request.Request(url, data=data, method='POST', headers={
        'User-Agent': USER_AGENT, 'Content-Type': 'application/json',
        'Accept': 'application/json, text/event-stream', **(headers or {})})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, dict(response.headers), response.read(4 * 1024 * 1024)
    except urllib.error.HTTPError as error:
        return error.code, dict(error.headers or {}), error.read(65536)


def parse_body(headers, body):
    """Return the first JSON-RPC message in a JSON or server-sent-events body, or None."""
    text = body.decode('utf-8', errors='replace').strip()
    if not text:
        return None
    content_type = (headers.get('Content-Type') or headers.get('content-type') or '').lower()
    if 'text/event-stream' in content_type or text.startswith(('event:', 'data:')):
        for line in text.splitlines():
            if line.startswith('data:'):
                try:
                    return json.loads(line[5:].strip())
                except ValueError:
                    continue
        return None
    try:
        return json.loads(text)
    except ValueError:
        return None


def _sha(text):
    return 'sha256:' + hashlib.sha256((text or '').encode('utf-8')).hexdigest()


def _tool(entry):
    annotations = entry.get('annotations') or {}
    schema = entry.get('inputSchema') or {}
    read_only = annotations.get('readOnlyHint')
    return {
        'name': entry.get('name', ''),
        'title': entry.get('title') or annotations.get('title') or '',
        'read_only_hint': read_only,
        'destructive_hint': annotations.get('destructiveHint'),
        'open_world_hint': annotations.get('openWorldHint'),
        'arguments': sorted((schema.get('properties') or {}).keys()),
        'required': sorted(schema.get('required') or []),
        'description_length': len(entry.get('description') or ''),
        'description_sha256': _sha(entry.get('description')),
        'writes': read_only is not True,
    }


def _named(entry):
    return {'name': entry.get('name') or entry.get('uri') or '',
            'description_sha256': _sha(entry.get('description'))}


def probe(url, poster=post):
    """Return the probe report for one endpoint. Network errors are recorded, not raised."""
    report = {'url': url, 'transport': 'streamable-http', 'initialize': {},
              'protocol_versions': {}, 'lists': {}, 'tools': [], 'resources': [],
              'prompts': [], 'errors': []}

    def rpc(method, params=None, request_id=1, version=''):
        payload = {'jsonrpc': '2.0', 'id': request_id, 'method': method}
        if params is not None:
            payload['params'] = params
        headers = {'MCP-Protocol-Version': version} if version else {}
        if report.get('session_header'):
            headers['Mcp-Session-Id'] = report['_session']
        try:
            status, response_headers, body = poster(url, payload, headers)
        except Exception as error:  # transport failure: record it and stop
            report['errors'].append(f'{method}: {type(error).__name__}: {error}')
            return None, None, {}
        return status, parse_body(response_headers, body), response_headers

    def initialize(version, request_id):
        return rpc('initialize', {'protocolVersion': version, 'capabilities': {},
                                  'clientInfo': CLIENT}, request_id)

    status, message, headers = initialize(PROTOCOL_VERSIONS[1], 1)
    lowered = {k.lower(): v for k, v in (headers or {}).items()}
    report['initialize'] = {'http_status': status,
                            'content_type': (lowered.get('content-type') or '').split(';')[0],
                            'authentication_challenge': 'www-authenticate' in lowered}
    if 'mcp-session-id' in lowered:
        report['session_header'] = True
        report['_session'] = lowered['mcp-session-id']
    result = (message or {}).get('result') if isinstance(message, dict) else None
    if not result:
        error = (message or {}).get('error') if isinstance(message, dict) else None
        report['errors'].append(f'initialize: HTTP {status}'
                                + (f', {error.get("message")}' if error else ''))
        report.pop('_session', None)
        return report
    server = result.get('serverInfo') or {}
    report['initialize'].update({
        'protocol_version': result.get('protocolVersion', ''),
        'server_name': server.get('name', ''), 'server_title': server.get('title', ''),
        'server_version': server.get('version', ''),
        'capabilities': sorted((result.get('capabilities') or {}).keys()),
        'instructions_sha256': _sha(result['instructions']) if result.get('instructions') else '',
    })
    rpc('notifications/initialized', version=result.get('protocolVersion', ''))
    for index, version in enumerate(PROTOCOL_VERSIONS + ('1900-01-01',), 10):
        _status, reply, _headers = initialize(version, index)
        agreed = ((reply or {}).get('result') or {}).get('protocolVersion', '') \
            if isinstance(reply, dict) else ''
        report['protocol_versions'][version] = agreed or 'refused'
    agreed_version = result.get('protocolVersion', '')
    for index, (key, method) in enumerate(LIST_METHODS, 20):
        items, cursor, pages = [], None, 0
        while pages < 10:
            params = {'cursor': cursor} if cursor else None
            _status, reply, _headers = rpc(method, params, index * 10 + pages, agreed_version)
            pages += 1
            if not isinstance(reply, dict) or 'error' in reply or 'result' not in reply:
                error = (reply or {}).get('error') if isinstance(reply, dict) else None
                report['lists'][key] = (f'error {error.get("code")}: {error.get("message")}'
                                        if error else 'no answer')
                break
            items.extend(reply['result'].get(key) or [])
            cursor = reply['result'].get('nextCursor')
            if not cursor:
                report['lists'][key] = f'{len(items)} listed'
                break
        if key == 'tools':
            report['tools'] = sorted((_tool(t) for t in items), key=lambda t: t['name'])
        else:
            report[key] = sorted((_named(e) for e in items), key=lambda e: e['name'])
    report.pop('_session', None)
    return report


def fingerprint(report):
    keys = ('initialize', 'protocol_versions', 'lists', 'tools', 'resources', 'prompts')
    canonical = json.dumps({k: report.get(k) for k in keys}, sort_keys=True)
    return 'sha256:' + hashlib.sha256(canonical.encode('utf-8')).hexdigest()


def write_probe(root, url, out_dir=None, poster=post, as_of=''):
    """Probe and write reports/mcp/<host>.json. Returns (path, report, changed)."""
    host = urlsplit(url).hostname or 'endpoint'
    directory = Path(out_dir) if out_dir else Path(root) / DEFAULT_OUT
    target = directory / f'{host}.json'
    result = probe(url, poster)
    report = {'schema_version': SCHEMA_VERSION, 'kind': 'mcp-probe',
              'probed_at': as_of or date.today().isoformat(),
              'note': 'Lists what the server advertised when probed. No tool was called.',
              **result}
    report['fingerprint'] = fingerprint(report)
    previous = None
    if target.exists():
        previous = json.loads(target.read_text(encoding='utf-8'))
    changed = not previous or previous.get('fingerprint') != report['fingerprint']
    if changed:
        directory.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                          encoding='utf-8')
    return target, report, changed


def summary(report):
    init = report.get('initialize', {})
    if report.get('errors') and not init.get('protocol_version'):
        return 'did not initialise: ' + '; '.join(report['errors'])
    writes = [t['name'] for t in report.get('tools', []) if t['writes']]
    return (f'{init.get("server_title") or init.get("server_name")} '
            f'{init.get("server_version", "")}, protocol {init.get("protocol_version")}; '
            + ', '.join(f'{k} {v}' for k, v in report.get('lists', {}).items())
            + (f'; not marked read-only: {", ".join(writes)}' if writes else ''))
