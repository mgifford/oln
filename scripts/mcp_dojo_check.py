#!/usr/bin/env python3
"""Check OLN's local and remote MCP surfaces the way an MCP Dojo profile would use them.

This is a connectivity and protocol check, not an agent experiment. It starts the local stdio
server, sends the initialize form MCP Dojo uses, lists tools, calls the research bundle, checks
an unknown-tool error, and repeats the HTTP checks against a remote endpoint. It records actual
protocol versions, tool names, byte counts, latency and errors.

    python3 scripts/mcp_dojo_check.py --local-root . \
      --remote https://oln-mcp.mike-gifford.workers.dev \
      --out reports/mcp-dojo-interop-2026-12-09.json
"""
import argparse
import datetime
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import mcp_probe  # noqa: E402

PROTOCOL = '2025-06-18'
CLIENT = {'name': 'oln-mcp-dojo-check', 'version': '1'}


def _result(response):
    return (response or {}).get('result') if isinstance(response, dict) else None


def _error(response):
    return (response or {}).get('error') if isinstance(response, dict) else None


def local_check(root, query):
    """Run the stdio server as a child process and speak newline-delimited JSON-RPC."""
    root = pathlib.Path(root).resolve()
    started = time.perf_counter()
    child = subprocess.Popen(
        [sys.executable, str(root / 'scripts/oln_mcp.py'), '--root', str(root)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, bufsize=1)
    report = {'transport': 'stdio', 'root': '<OLN_ROOT>', 'protocol_requested': PROTOCOL,
              'calls': [], 'errors': []}

    def send(method, params=None, request_id=1):
        message = {'jsonrpc': '2.0', 'id': request_id, 'method': method}
        if params is not None:
            message['params'] = params
        begin = time.perf_counter()
        child.stdin.write(json.dumps(message) + '\n')
        child.stdin.flush()
        line = child.stdout.readline()
        elapsed = round((time.perf_counter() - begin) * 1000, 1)
        try:
            return json.loads(line), elapsed, len(line.encode('utf-8'))
        except ValueError:
            return None, elapsed, len(line.encode('utf-8'))

    try:
        init, latency, size = send('initialize', {
            'protocolVersion': PROTOCOL, 'capabilities': {},
            'clientInfo': CLIENT})
        result = _result(init) or {}
        report['initialize'] = {
            'latency_ms': latency, 'response_bytes': size,
            'protocol_version': result.get('protocolVersion'),
            'server': result.get('serverInfo'),
            'capabilities': sorted((result.get('capabilities') or {}).keys()),
            'instructions_length': len(result.get('instructions') or ''),
        }
        if _error(init):
            report['errors'].append(f"initialize: {_error(init)}")
            return report
        child.stdin.write(json.dumps({'jsonrpc': '2.0',
                                      'method': 'notifications/initialized'}) + '\n')
        child.stdin.flush()

        tools, latency, size = send('tools/list', request_id=2)
        listed = _result(tools) or {}
        names = sorted(item.get('name') for item in listed.get('tools') or [])
        expected = sorted(tool['name'] for tool in
                          json.loads((pathlib.Path(__file__).resolve().parents[1]
                                      / 'schemas/mcp-tools.json').read_text())['tools'])
        report['tools'] = {
            'count': len(listed.get('tools') or []),
            'names': names,
            'expected_count': len(expected),
            'missing': sorted(set(expected) - set(names)),
            'extra': sorted(set(names) - set(expected)),
            'latency_ms': latency, 'response_bytes': size,
        }

        bundle, latency, size = send('tools/call', {
            'name': 'get_research_bundle',
            'arguments': {'query': query, 'limit': 2, 'depth': 0, 'compact': True}},
            request_id=3)
        payload = _result(bundle) or {}
        text = ((payload.get('content') or [{}])[0].get('text') or '')
        try:
            parsed = json.loads(text)
        except ValueError:
            parsed = {}
        report['calls'].append({
            'tool': 'get_research_bundle', 'latency_ms': latency,
            'result_bytes': size, 'records': len(parsed.get('records') or []),
            'claims': len(parsed.get('claims') or []),
            'snapshot': parsed.get('snapshot'), 'is_error': bundle.get('isError'),
            'compact': parsed.get('compact'),
        })

        claims, latency, size = send('tools/call', {
            'name': 'search_claims', 'arguments': {'query': 'DPG registry', 'limit': 2}},
            request_id=4)
        claim_payload = _result(claims) or {}
        claim_text = ((claim_payload.get('content') or [{}])[0].get('text') or '[]')
        try:
            claim_rows = json.loads(claim_text)
        except ValueError:
            claim_rows = []
        report['calls'].append({
            'tool': 'search_claims', 'latency_ms': latency, 'result_bytes': size,
            'claims': len(claim_rows or []), 'is_error': claims.get('isError'),
        })

        unknown, latency, size = send('tools/call', {
            'name': 'not_a_real_tool', 'arguments': {}}, request_id=5)
        report['calls'].append({
            'tool': 'not_a_real_tool', 'latency_ms': latency, 'result_bytes': size,
            'error': _error(unknown),
        })
    finally:
        child.stdin.close()
        try:
            child.wait(timeout=5)
        except subprocess.TimeoutExpired:
            child.kill()
            child.wait()
        stderr = child.stderr.read().strip()
        if stderr:
            report['stderr'] = stderr[-1000:]
    report['duration_ms'] = round((time.perf_counter() - started) * 1000, 1)
    return report


def remote_check(url, query):
    """Initialize and call the remote server over Streamable HTTP with the same protocol."""
    url = url.rstrip('/')
    endpoint = url if url.endswith('/mcp') else f'{url}/mcp'
    origin = endpoint[:-4] if endpoint.endswith('/mcp') else url
    report = {'transport': 'streamable-http', 'url': endpoint,
              'protocol_requested': PROTOCOL, 'calls': [], 'errors': []}
    session = None
    version = ''

    def rpc(method, params=None, request_id=1):
        headers = {}
        if version:
            headers['MCP-Protocol-Version'] = version
        if session:
            headers['Mcp-Session-Id'] = session
        payload = {'jsonrpc': '2.0', 'id': request_id, 'method': method}
        if params is not None:
            payload['params'] = params
        begin = time.perf_counter()
        status, response_headers, body = mcp_probe.post(endpoint, payload, headers)
        elapsed = round((time.perf_counter() - begin) * 1000, 1)
        lowered = {key.lower(): value for key, value in (response_headers or {}).items()}
        return status, mcp_probe.parse_body(response_headers, body), elapsed, lowered

    try:
        health = None
        try:
            import urllib.request
            from core.sources import USER_AGENT
            request = urllib.request.Request(f'{origin}/health',
                                             headers={'User-Agent': USER_AGENT})
            with urllib.request.urlopen(request, timeout=20) as response:
                health = json.loads(response.read().decode('utf-8'))
        except Exception as error:  # noqa: BLE001 - recorded, not raised
            report['errors'].append(f'health: {type(error).__name__}: {error}')
        if health:
            report['health'] = {'status': health.get('status'),
                                'snapshot': health.get('snapshot', {}).get('id'),
                                'record_count': health.get('snapshot', {}).get('record_count'),
                                'read_only': health.get('read_only')}
        status, message, latency, headers = rpc('initialize', {
            'protocolVersion': PROTOCOL, 'capabilities': {}, 'clientInfo': CLIENT})
        result = _result(message) or {}
        report['initialize'] = {
            'http_status': status, 'latency_ms': latency,
            'content_type': headers.get('content-type'),
            'protocol_version': result.get('protocolVersion'),
            'server': result.get('serverInfo'),
            'capabilities': sorted((result.get('capabilities') or {}).keys()),
        }
        if headers.get('mcp-session-id'):
            session = headers['mcp-session-id']
        version = result.get('protocolVersion') or PROTOCOL
        if _error(message):
            report['errors'].append(f"initialize: {_error(message)}")
            return report

        status, message, latency, _headers = rpc('tools/list', request_id=2)
        listed = _result(message) or {}
        names = sorted(item.get('name') for item in listed.get('tools') or [])
        expected = sorted(tool['name'] for tool in
                          json.loads((pathlib.Path(__file__).resolve().parents[1]
                                      / 'schemas/mcp-tools.json').read_text())['tools'])
        report['tools'] = {'count': len(listed.get('tools') or []), 'names': names,
                           'expected_count': len(expected),
                           'missing': sorted(set(expected) - set(names)),
                           'extra': sorted(set(names) - set(expected)),
                           'http_status': status, 'latency_ms': latency}

        status, message, latency, _headers = rpc('tools/call', {
            'name': 'get_research_bundle',
            'arguments': {'query': query, 'limit': 2, 'depth': 0, 'compact': True}},
            request_id=3)
        payload = _result(message) or {}
        text = ((payload.get('content') or [{}])[0].get('text') or '')
        try:
            parsed = json.loads(text)
        except ValueError:
            parsed = {}
        report['calls'].append({
            'tool': 'get_research_bundle', 'http_status': status, 'latency_ms': latency,
            'result_bytes': len(text.encode('utf-8')),
            'records': len(parsed.get('records') or []),
            'claims': len(parsed.get('claims') or []),
            'snapshot': parsed.get('snapshot'), 'is_error': payload.get('isError'),
            'compact': parsed.get('compact'), 'error': _error(message),
        })

        status, message, latency, _headers = rpc('tools/call', {
            'name': 'not_a_real_tool', 'arguments': {}}, request_id=4)
        report['calls'].append({'tool': 'not_a_real_tool', 'http_status': status,
                                'latency_ms': latency, 'error': _error(message)})
    except Exception as error:  # noqa: BLE001 - a broken endpoint is data
        report['errors'].append(f'{type(error).__name__}: {error}')
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local-root', type=pathlib.Path, default=ROOT)
    parser.add_argument('--remote', default='', help='origin or /mcp URL')
    parser.add_argument('--query', default='openEHR FHIR')
    parser.add_argument('--out', type=pathlib.Path,
                        default=ROOT / 'reports/mcp-dojo-interop-2026-12-09.json')
    parser.add_argument('--skip-local', action='store_true')
    args = parser.parse_args(argv)
    report = {
        'schema_version': 1,
        'generated_at': datetime.date.today().isoformat(),
        'purpose': 'MCP Dojo profile compatibility and protocol check; not an agent experiment.',
        'client': CLIENT,
        'protocol_requested': PROTOCOL,
        'local': None if args.skip_local else local_check(args.local_root, args.query),
        'remote': remote_check(args.remote, args.query) if args.remote else None,
        'limits': [
            'A successful initialize or tool call does not show that a model chose the tool, '
            'used the evidence, or answered correctly.',
            'Latency is one in-process or one network observation, not a benchmark.',
            'The hosted MCP Dojo is replay-only; this check did not run MCP Dojo agent mode.',
        ],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                        encoding='utf-8')
    print(json.dumps({
        'local': None if not report['local'] else {
            'initialized': bool(report['local'].get('initialize', {}).get('protocol_version')),
            'tools': report['local'].get('tools', {}).get('count'),
            'errors': report['local'].get('errors'),
        },
        'remote': None if not report['remote'] else {
            'initialized': bool(report['remote'].get('initialize', {}).get('protocol_version')),
            'tools': report['remote'].get('tools', {}).get('count'),
            'errors': report['remote'].get('errors'),
        },
        'out': str(args.out),
    }, indent=2))
    failed = [name for name in ('local', 'remote') if report[name] and (
        report[name].get('errors') or not report[name].get('initialize', {}).get('protocol_version'))]
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
