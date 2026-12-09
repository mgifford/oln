#!/usr/bin/env python3
"""Run axe-core in headless Chrome under emulated print media.

The regular axe scan (``scripts/axe_scan.py``) scans the screen rendering. Print
rules are inactive there, so a print-only contrast failure can pass unnoticed.
This script drives Chrome over the DevTools Protocol with
``Emulation.setEmulatedMedia`` set to ``print``, then runs the same axe tags.

It uses only the Python standard library and the Chrome already used by
``axe_scan.py``; it does not add Playwright or another dependency.

    python3 scripts/oln.py build
    python3 scripts/axe_print.py --site site --theme dark

The result is an automated check, not a conformance claim. Print background
suppression varies by browser and by the user's print settings; inspect a
printed or PDF rendering for the final judgement.
"""
import argparse
import base64
import datetime
import json
import os
import pathlib
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = (
    'index.html',
    'search.html',
    'learning.html',
    'accessibility.html',
    'records/index.html',
    'api/index.html',
)
TAGS = ('wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22a', 'wcag22aa')


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def find_chrome(explicit):
    if explicit:
        return str(pathlib.Path(explicit).expanduser().resolve())
    for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        found = shutil.which(name)
        if found:
            return str(pathlib.Path(found).resolve())
    for path in ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                 '/Applications/Chromium.app/Contents/MacOS/Chromium',
                 '/usr/bin/google-chrome', '/usr/bin/chromium',
                 r'C:\Program Files\Google\Chrome\Application\chrome.exe'):
        if pathlib.Path(path).is_file():
            return path
    return None


class WebSocket:
    """Minimal RFC 6455 client for one localhost CDP connection."""

    def __init__(self, url):
        if not url.startswith('ws://'):
            raise ValueError(url)
        rest = url[5:]
        hostport, path = rest.split('/', 1)
        path = '/' + path
        host, port = hostport.split(':')
        self.sock = socket.create_connection((host, int(port)), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        request = (f'GET {path} HTTP/1.1\r\nHost: {hostport}\r\n'
                   'Upgrade: websocket\r\nConnection: Upgrade\r\n'
                   f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n')
        self.sock.sendall(request.encode())
        data = b''
        while b'\r\n\r\n' not in data:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise ConnectionError('the browser closed the handshake')
            data += chunk
        head, self.buffer = data.split(b'\r\n\r\n', 1)
        if b'101' not in head.split(b'\r\n')[0]:
            raise RuntimeError(head.decode(errors='replace'))

    def send(self, payload, opcode=1):
        if isinstance(payload, str):
            payload = payload.encode()
        header = bytearray([0x80 | opcode])
        length = len(payload)
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header += struct.pack('!H', length)
        else:
            header.append(0x80 | 127)
            header += struct.pack('!Q', length)
        mask = os.urandom(4)
        header += mask
        masked = bytes(byte ^ mask[index % 4] for index, byte in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _exact(self, length):
        while len(self.buffer) < length:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise ConnectionError('the browser closed the connection')
            self.buffer += chunk
        value, self.buffer = self.buffer[:length], self.buffer[length:]
        return value

    def _frame(self):
        head = self._exact(2)
        final, opcode = head[0] & 0x80, head[0] & 0x0f
        masked, length = head[1] & 0x80, head[1] & 0x7f
        if length == 126:
            length = struct.unpack('!H', self._exact(2))[0]
        elif length == 127:
            length = struct.unpack('!Q', self._exact(8))[0]
        mask = self._exact(4) if masked else None
        payload = self._exact(length)
        if mask:
            payload = bytes(byte ^ mask[index % 4] for index, byte in enumerate(payload))
        return final, opcode, payload

    def message(self):
        fragments = []
        while True:
            final, opcode, payload = self._frame()
            if opcode == 0x9:
                self.send(payload, 0xA)
                continue
            if opcode == 0x8:
                raise ConnectionError('the browser closed the websocket')
            if opcode in (0x1, 0x2):
                fragments = [payload]
            elif opcode == 0x0:
                fragments.append(payload)
            if final:
                return b''.join(fragments)


class CDP:
    def __init__(self, websocket):
        self.websocket = websocket
        self.next_id = 0

    def call(self, method, params=None):
        self.next_id += 1
        ident = self.next_id
        message = {'id': ident, 'method': method}
        if params:
            message['params'] = params
        self.websocket.send(json.dumps(message))
        while True:
            data = json.loads(self.websocket.message())
            if data.get('id') != ident:
                continue
            if 'error' in data:
                raise RuntimeError(f'{method}: {data["error"]}')
            return data.get('result', {})


def start_server(site):
    handler = partial(QuietHandler, directory=str(site))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f'http://127.0.0.1:{server.server_address[1]}'


def launch_chrome(chrome):
    profile = tempfile.mkdtemp(prefix='oln-print-')
    process = subprocess.Popen(
        [chrome, '--headless=new', '--no-sandbox', '--disable-gpu',
         '--disable-crash-reporter', '--no-first-run', '--user-data-dir=' + profile,
         '--remote-debugging-port=0', 'about:blank'],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    port_file = pathlib.Path(profile) / 'DevToolsActivePort'
    port = None
    for _ in range(120):
        if process.poll() is not None:
            raise RuntimeError('Chrome exited before opening a debugging port')
        if port_file.is_file():
            lines = [line for line in port_file.read_text().splitlines() if line]
            if lines:
                port = int(lines[0])
                break
        time.sleep(0.1)
    if port is None:
        raise RuntimeError('Chrome did not open a debugging port')
    targets = json.load(urllib.request.urlopen(
        f'http://127.0.0.1:{port}/json/list', timeout=10))
    page = next(item for item in targets if item['type'] == 'page')
    return process, profile, WebSocket(page['webSocketDebuggerUrl'])


def wait_for_page(cdp, url, timeout=20):
    end = time.time() + timeout
    while time.time() < end:
        result = cdp.call('Runtime.evaluate', {
            'expression': 'location.href + "|" + document.readyState + "|" + (typeof axe)',
            'returnByValue': True})
        value = result.get('result', {}).get('value', '')
        if value.startswith(url) and value.endswith('complete|object'):
            return
        time.sleep(0.1)
    raise RuntimeError('the page or axe did not become ready')


def scan_page(cdp, url, theme):
    cdp.call('Page.navigate', {'url': url})
    wait_for_page(cdp, url)
    expression = (
        'axe.run(document,{runOnly:{type:"tag",values:'
        + json.dumps(list(TAGS)) + '}})'
        '.then(function(result){return JSON.stringify({'
        'violations:result.violations.map(function(item){return {'
        'id:item.id,impact:item.impact,help:item.help,helpUrl:item.helpUrl,'
        'nodes:item.nodes.map(function(node){return {'
        'target:node.target,summary:node.failureSummary};})};}),'
        'passes:result.passes.length,incomplete:result.incomplete.length});})')
    result = cdp.call('Runtime.evaluate', {
        'expression': expression, 'awaitPromise': True, 'returnByValue': True})
    if result.get('exceptionDetails'):
        raise RuntimeError(result['exceptionDetails'])
    return json.loads(result['result']['value'])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=pathlib.Path, default=ROOT / 'site')
    parser.add_argument('--axe', type=pathlib.Path, default=ROOT / 'local/axe.min.js')
    parser.add_argument('--chrome', default=None)
    parser.add_argument('--pages', nargs='*', default=list(PAGES))
    parser.add_argument('--theme', choices=('light', 'dark', 'system-dark'), default='dark')
    parser.add_argument('--json', type=pathlib.Path, default=None)
    args = parser.parse_args(argv)
    site = args.site.resolve()
    if not (site / 'index.html').is_file():
        print(f'error: no built site at {site}', file=sys.stderr)
        return 2
    if not args.axe.is_file():
        print(f'error: no axe-core at {args.axe}; download axe.min.js first',
              file=sys.stderr)
        return 2
    chrome = find_chrome(args.chrome)
    if not chrome:
        print('SKIP: no Chrome or Chromium found')
        return 0
    axe_source = args.axe.read_text(encoding='utf-8')
    if args.json is None:
        args.json = ROOT / 'reports' / f'a11y-print-{datetime.date.today()}.json'
    server, base = start_server(site)
    process = profile = None
    try:
        process, profile, websocket = launch_chrome(chrome)
        cdp = CDP(websocket)
        cdp.call('Page.enable')
        cdp.call('Runtime.enable')
        cdp.call('Page.addScriptToEvaluateOnNewDocument', {'source': axe_source})
        color_scheme = 'light' if args.theme == 'light' else 'dark'
        cdp.call('Emulation.setEmulatedMedia', {
            'media': 'print',
            'features': [{'name': 'prefers-color-scheme', 'value': color_scheme}]})
        if args.theme == 'dark':
            cdp.call('Page.addScriptToEvaluateOnNewDocument', {
                'source': "try{localStorage.setItem('oln.theme','dark')}catch(e){}"})
        results = []
        for page in args.pages:
            target = site / page
            if not target.is_file():
                continue
            result = scan_page(cdp, f'{base}/{page}', args.theme)
            result['page'] = page
            result['theme'] = args.theme
            results.append(result)
    finally:
        if process is not None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
        if profile:
            shutil.rmtree(profile, ignore_errors=True)
        server.shutdown()
        server.server_close()
    report = {
        'generated_at': datetime.date.today().isoformat(),
        'site': str(site),
        'axe': 'from ' + str(args.axe),
        'media': 'print',
        'theme': args.theme,
        'color_contrast': 'enabled',
        'tags': list(TAGS),
        'pages': results,
        'summary': {
            'pages': len(results),
            'violations': sum(len(item.get('violations') or []) for item in results),
            'nodes': sum(len(rule.get('nodes') or [])
                         for item in results for rule in item.get('violations') or []),
            'pages_with_violations': sum(1 for item in results if item.get('violations')),
        },
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report['summary'], indent=2))
    return 1 if report['summary']['violations'] else 0


if __name__ == '__main__':
    sys.exit(main())
