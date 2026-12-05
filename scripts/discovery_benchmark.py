#!/usr/bin/env python3
"""Reproducible discovery benchmark for one OLN node.

This measures deterministic retrieval through the surfaces an agent can actually use: HTML,
JSON and the MCP protocol. It does not pretend to be an LLM benchmark: conditions that need a
particular AI client are reported as not run here, with the exact prompts in the report.

Run after `python3 scripts/oln.py build`:

    python3 scripts/discovery_benchmark.py
    python3 scripts/discovery_benchmark.py --base https://example.org/oln/
"""
import argparse
import json
import subprocess
import sys
import threading
import time
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUESTION = 'How do openEHR and FHIR complement each other?'
SEARCH = 'openEHR FHIR'


def fetch(url, timeout=20):
    started = time.perf_counter()
    with urllib.request.urlopen(url, timeout=timeout) as response:
        body = response.read()
        status = response.status
        kind = response.headers.get('Content-Type', '')
    return {'url': url, 'status': status, 'content_type': kind, 'bytes': len(body),
            'ms': round((time.perf_counter() - started) * 1000, 1), 'body': body}


def local_site():
    handler = lambda *args, **kwargs: SimpleHTTPRequestHandler(
        *args, directory=str(ROOT / 'site'), **kwargs)
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f'http://127.0.0.1:{server.server_port}/'


class Mcp:
    def __init__(self):
        self.proc = subprocess.Popen(
            [sys.executable, str(ROOT / 'scripts/oln_mcp.py'), '--root', str(ROOT)],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        self.next_id = 1

    def call(self, method, params=None):
        started = time.perf_counter()
        message = {'jsonrpc': '2.0', 'id': self.next_id, 'method': method,
                   'params': params or {}}
        self.next_id += 1
        self.proc.stdin.write(json.dumps(message) + '\n')
        self.proc.stdin.flush()
        reply = json.loads(self.proc.stdout.readline())
        reply['ms'] = round((time.perf_counter() - started) * 1000, 1)
        return reply

    def close(self):
        self.proc.stdin.close()
        self.proc.wait(timeout=10)


def html_links(body):
    import re
    text = body.decode('utf-8', 'replace')
    return re.findall(r'href="([^"]+)"', text)


def run(base=None):
    server = None
    if base is None:
        server, base = local_site()
    base = base.rstrip('/') + '/'
    report = {'question': QUESTION, 'base': base, 'conditions': {}}
    try:
        home = fetch(base)
        links = html_links(home['body'])
        report['conditions']['B_homepage'] = {
            'status': home['status'], 'bytes': home['bytes'], 'ms': home['ms'],
            'api_link': any('api/' in link for link in links),
            'record_links': sum('records/' in link for link in links),
            'mcp_endpoint_mentioned': 'oln-mcp' in home['body'].decode('utf-8', 'replace'),
        }
        api_url = base + 'api/'
        api = fetch(api_url)
        report['conditions']['C_homepage_then_api'] = {
            'status': api['status'], 'bytes': api['bytes'], 'ms': api['ms'],
            'endpoint_in_page': 'oln-mcp' in api['body'].decode('utf-8', 'replace'),
            'server_json_link': b'server.json' in api['body'],
            'record_index_link': b'records/index.json' in api['body'],
        }
        index = fetch(base + 'records/index.json')
        payload = json.loads(index['body'])
        matched = [row for row in payload['records']
                   if 'openehr' in (row.get('title', '') + ' ' + row.get('summary', '')).lower()
                   and 'fhir' in (row.get('title', '') + ' ' + row.get('summary', '')).lower()]
        report['conditions']['F_json_only'] = {
            'status': index['status'], 'ms': index['ms'], 'records': payload['count'],
            'matched_ids': [row['id'] for row in matched[:5]],
            'citation_url': matched[0]['url'] if matched else None,
        }
        mcp = Mcp()
        try:
            init = mcp.call('initialize', {'protocolVersion': '2024-11-05',
                                           'capabilities': {},
                                           'clientInfo': {'name': 'benchmark', 'version': '1'}})
            tools = mcp.call('tools/list')
            search = mcp.call('tools/call', {'name': 'search_records',
                                              'arguments': {'query': SEARCH, 'limit': 5}})
            rows = json.loads(search['result']['content'][0]['text'])
            got = mcp.call('tools/call', {'name': 'get_record',
                                          'arguments': {'id': rows[0]['id']}}) if rows else None
            record = json.loads(got['result']['content'][0]['text']) if got else {}
            report['conditions']['D_mcp_direct'] = {
                'initialize_ms': init['ms'],
                'server': init['result']['serverInfo'],
                'tools': [tool['name'] for tool in tools['result']['tools']],
                'search_ms': search['ms'],
                'result_ids': [row['id'] for row in rows],
                'first_url': rows[0]['url'] if rows else None,
                'get_record_ms': got['ms'] if got else None,
                'citation_url': record.get('citation', {}).get('url'),
                'snapshot': record.get('snapshot'),
            }
            report['conditions']['E_mcp_preconfigured'] = {
                'same_as': 'D_mcp_direct',
                'note': 'A client with the server already configured needs no discovery step.',
            }
        finally:
            mcp.close()
        report['conditions']['A_no_url'] = {
            'run': False,
            'reason': 'Without a URL there is nothing to fetch. This condition needs an AI '
                      'client and is reported with the prompt pack, not simulated here.',
            'prompt': QUESTION,
        }
        report['ok'] = bool(report['conditions']['D_mcp_direct']['result_ids'])
    finally:
        if server:
            server.shutdown()
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', help='Published base URL; default serves site/ locally.')
    parser.add_argument('--write', default='reports/discoverability-benchmark-2026-12-05.json')
    args = parser.parse_args()
    report = run(args.base)
    path = Path(args.write)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps({key: value for key, value in report.items() if key != 'conditions'},
                     indent=2))
    print('wrote', path)
    return 0 if report.get('ok') else 1


if __name__ == '__main__':
    raise SystemExit(main())
