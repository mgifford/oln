#!/usr/bin/env python3
"""Check the built public site and the local MCP server agree on discoverability.

Run after `python3 scripts/oln.py build`. It checks the files a crawler or agent actually
receives: record pages, canonical URLs, JSON-LD, sitemap, discovery manifests, llms.txt and a
real MCP search/get round trip. It exits nonzero with an actionable message on failure.
"""
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
SITEMAP_NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
JSONLD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
H1 = re.compile(r'<h1[ >]')


def fail(message):
    print('FAIL:', message)
    return 1


def main():
    problems = []
    if not SITE.is_dir():
        return fail('site/ is missing; run python3 scripts/oln.py build')
    cfg = json.loads((ROOT / 'config/node.json').read_text(encoding='utf-8'))
    base = (cfg.get('base_url') or '').rstrip('/') + '/'
    rows = json.loads((SITE / 'resources.json').read_text(encoding='utf-8'))
    if not isinstance(rows, list) or not rows:
        problems.append('resources.json is empty or not a list')
    index = json.loads((SITE / 'records/index.json').read_text(encoding='utf-8'))
    index_ids = {item['id'] for item in index.get('records', [])}
    if index_ids != {row['id'] for row in rows}:
        problems.append('records/index.json does not match resources.json')
    if any(row.get('review_status') != 'approved' for row in rows):
        problems.append('resources.json contains a record that is not approved')

    sitemap = ET.parse(SITE / 'sitemap.xml')
    locs = [item.text for item in sitemap.findall('.//s:loc', SITEMAP_NS)]
    if len(locs) != len(set(locs)):
        problems.append('sitemap.xml contains duplicate URLs')
    if any(not loc.startswith(base) for loc in locs):
        problems.append('sitemap.xml contains a URL outside the node base URL')

    for row in rows:
        record_id = row['id']
        folder = SITE / 'records' / record_id
        page = folder / 'index.html'
        if not page.is_file():
            problems.append(f'{record_id}: record page is missing')
            continue
        text = page.read_text(encoding='utf-8')
        if f'<link rel="canonical" href="{base}records/{record_id}/">' not in text:
            problems.append(f'{record_id}: canonical URL is missing or wrong')
        if len(H1.findall(text)) != 1:
            problems.append(f'{record_id}: expected exactly one h1')
        if 'Cite this record' not in text:
            problems.append(f'{record_id}: citation block is missing')
        if f'{base}records/{record_id}/' not in locs:
            problems.append(f'{record_id}: canonical page is not in sitemap.xml')
        for name in ('index.json', 'index.md'):
            if not (folder / name).is_file():
                problems.append(f'{record_id}: {name} is missing')
        for raw in JSONLD.findall(text):
            try:
                json.loads(raw.replace('<\\/', '</'))
            except ValueError:
                problems.append(f'{record_id}: invalid JSON-LD')
        data = json.loads((folder / 'index.json').read_text(encoding='utf-8'))
        if data.get('url') != f'{base}records/{record_id}/':
            problems.append(f'{record_id}: JSON URL does not match the canonical page')
        if not data.get('citation', {}).get('text'):
            problems.append(f'{record_id}: JSON citation text is missing')

    for name in ('server.json', 'server-card.json', 'discovery.json', 'mcp.json',
                 'topics.json', 'changes.json', 'snapshot.json', 'agents.md', 'llms.txt'):
        if not (SITE / name).is_file():
            problems.append(f'{name} is missing')
    server = json.loads((SITE / 'server.json').read_text(encoding='utf-8'))
    card = json.loads((SITE / 'server-card.json').read_text(encoding='utf-8'))
    endpoint = cfg.get('mcp_endpoint')
    if endpoint:
        if server.get('remotes', [{}])[0].get('url') != endpoint:
            problems.append('server.json endpoint does not match config')
        if card.get('remotes', [{}])[0].get('url') != endpoint:
            problems.append('server-card.json endpoint does not match config')
        if not re.fullmatch(r'[A-Za-z0-9.-]+/[A-Za-z0-9._-]+', server.get('name', '')):
            problems.append('server.json name is not a registry-style name')
        for name, document in (('server.json', server), ('server-card.json', card)):
            if len(document.get('description', '')) > 100:
                problems.append(f'{name} description is over the 100-character schema limit')
        # GitHub Pages runs Jekyll on a branch without .nojekyll, and Jekyll drops .well-known.
        if not (SITE / '.nojekyll').is_file():
            problems.append('.nojekyll is missing, so GitHub Pages would drop .well-known/')
        # Written only from a snapshot of the deployed server (config/mcp-deployed-tools.json).
        well_known = SITE / '.well-known/mcp.json'
        if (ROOT / 'config/mcp-deployed-tools.json').is_file():
            if not well_known.is_file():
                problems.append('.well-known/mcp.json is missing')
            else:
                published = json.loads(well_known.read_text(encoding='utf-8'))
                if published.get('transport', {}).get('url') != endpoint:
                    problems.append('.well-known/mcp.json endpoint does not match config')
                if not published.get('tools'):
                    problems.append('.well-known/mcp.json lists no tools')
        llms = (SITE / 'llms.txt').read_text(encoding='utf-8')
        if f'claude mcp add --transport http oln {endpoint}' not in llms:
            problems.append('llms.txt does not give the claude mcp add line')

    # A real MCP round trip, not just a health check.
    proc = subprocess.Popen(
        [sys.executable, str(ROOT / 'scripts/oln_mcp.py'), '--root', str(ROOT)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    def call(method, params=None):
        request = {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params or {}}
        proc.stdin.write(json.dumps(request) + '\n')
        proc.stdin.flush()
        return json.loads(proc.stdout.readline())

    try:
        init = call('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {},
                                    'clientInfo': {'name': 'check-discovery', 'version': '1'}})
        if 'tools' not in init.get('result', {}).get('capabilities', {}):
            problems.append('MCP initialize did not advertise tools')
        tools = call('tools/list')['result']['tools']
        names = {tool['name'] for tool in tools}
        for required in ('search_records', 'get_record', 'list_records', 'recent_changes'):
            if required not in names:
                problems.append(f'MCP tool {required} is missing')
        found = call('tools/call', {'name': 'search_records',
                                    'arguments': {'query': 'openEHR FHIR', 'limit': 3}})
        hits = json.loads(found['result']['content'][0]['text'])
        if not hits:
            problems.append('MCP search for the canonical openEHR/FHIR question returned nothing')
        else:
            if not hits[0].get('url', '').startswith(f'{base}records/'):
                problems.append('MCP search result URL is not a record page')
            full = call('tools/call', {'name': 'get_record',
                                       'arguments': {'id': hits[0]['id']}})
            payload = json.loads(full['result']['content'][0]['text'])
            if not payload.get('citation', {}).get('url'):
                problems.append('MCP get_record does not return a citation URL')
    finally:
        proc.stdin.close()
        proc.wait(timeout=10)

    # Internal links: a record page that links to a missing record is worse than no link.
    import re as _re
    for page in SITE.rglob('*.html'):
        text = page.read_text(encoding='utf-8')
        for href in _re.findall(r'href="([^"]+)"', text):
            if href.startswith(('http://', 'https://', 'mailto:', '#', 'javascript:', 'data:')):
                continue
            target = (page.parent / href.split('#')[0]).resolve()
            if target.is_dir():
                target = target / 'index.html'
            if not target.exists():
                problems.append(f'{page.relative_to(SITE)}: broken internal link {href}')

    if problems:
        for problem in problems:
            print('FAIL:', problem)
        return 1
    print(f'OK: {len(rows)} record pages, {len(locs)} sitemap URLs, MCP search and citation')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
