#!/usr/bin/env python3
"""Run axe-core in headless Chrome against built pages.

Axe is not vendored. Point at a downloaded `axe.min.js` (the 2026-12-08 run used
axe-core 4.14.0):

    curl -o local/axe.min.js https://unpkg.com/axe-core@4.14.0/axe.min.js
    python3 scripts/oln.py build
    python3 scripts/axe_scan.py --axe local/axe.min.js
    python3 scripts/axe_scan.py --axe local/axe.min.js --width 320

The scan runs the WCAG 2.0-2.2 A/AA tags. It scans the screen rendering only;
``@media print`` is inactive here. Use ``scripts/axe_print.py`` for the same
tags under emulated print media.

It is an automated check, not a conformance claim and not a substitute for
keyboard or screen-reader testing.
"""
import argparse
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = (
    'index.html',
    'search.html',
    'learning.html',
    'accessibility.html',
    'claims.html',
    'questions.html',
    'experiments.html',
    'lessons.html',
    'how-oln-works.html',
    'learning-threads.html',
    'rounds.html',
    'authoring.html',
    'records/index.html',
    'records/occ-terminology-architecture/index.html',
    'records/govstack/index.html',
    'topics/health.html',
    'events/gdhf-2026.html',
    'events/fosdem-2027.html',
    'api/index.html',
    'governance.html',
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
                 '/usr/bin/google-chrome', '/usr/bin/chromium'):
        if pathlib.Path(path).is_file():
            return path
    return None


def start_server(site):
    handler = partial(QuietHandler, directory=str(site))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f'http://127.0.0.1:{server.server_address[1]}'


def dump_dom(chrome, url, extra=(), budget=20000):
    profile = tempfile.mkdtemp(prefix='oln-axe-')
    command = [chrome, '--headless=new', '--no-sandbox', '--disable-gpu',
               '--disable-crash-reporter', '--no-first-run',
               '--user-data-dir=' + profile,
               '--virtual-time-budget=' + str(budget), *extra, '--dump-dom', url]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=120)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    return result.stdout


def scan_page(chrome, base, site, page, axe_source, theme=None, forced=False, width=0):
    target = site / page
    if width:
        wrapper = (
            '<!doctype html><meta charset="utf-8"><title>axe width</title>'
            f'<iframe id="f" src="{html.escape(target.name, quote=True)}" '
            f'style="width:{width}px;height:1000px;border:0"></iframe>'
            '<pre id="axe-result">pending</pre><script>(function(){'
            'var f=document.getElementById("f");'
            'f.addEventListener("load",function(){'
            'var d=f.contentDocument,w=f.contentWindow;'
            'var script=d.createElement("script");script.src="/_axe.min.js";'
            'script.onload=function(){'
            + ('d.documentElement.setAttribute("data-theme","dark");'
               'd.documentElement.style.colorScheme="dark";' if theme == 'dark' else '')
            + 'function report(result){var violations=result.violations.map(function(v){'
            'return {id:v.id,impact:v.impact,help:v.help,helpUrl:v.helpUrl,'
            'nodes:v.nodes.map(function(n){return {target:n.target,summary:n.failureSummary};})};});'
            'document.getElementById("axe-result").textContent=JSON.stringify({'
            'url:location.pathname,violations:violations,passes:result.passes.length,'
            'incomplete:result.incomplete.length});}'
            'var options={runOnly:{type:"tag",values:' + json.dumps(list(TAGS)) + '}};'
            + ('options.rules={"color-contrast":{enabled:false}};' if forced else '')
            + 'w.axe.run(d,options).then(report).catch(function(error){'
            'document.getElementById("axe-result").textContent=JSON.stringify({error:String(error)});});'
            '};d.head.appendChild(script);});}());</script>')
        probe_path = target.parent / f'_axe_width_{target.stem}.html'
        try:
            probe_path.write_text(wrapper, encoding='utf-8')
            dom = dump_dom(chrome, f'{base}/{probe_path.relative_to(site).as_posix()}',
                           extra=('--force-high-contrast',) if forced else ())
        finally:
            probe_path.unlink(missing_ok=True)
    else:
        theme_script = ''
        if theme == 'dark':
            theme_script = ('<script>document.documentElement.setAttribute("data-theme","dark");'
                            'document.documentElement.style.colorScheme="dark";</script>')
        probe = (
            '<pre id="axe-result">pending</pre>' + theme_script
            + '<script>' + axe_source.replace('</script', '<\\/script') + '</script>'
            '<script>(function(){'
            'function report(result){var violations=result.violations.map(function(v){'
            'return {id:v.id,impact:v.impact,help:v.help,helpUrl:v.helpUrl,'
            'nodes:v.nodes.map(function(n){return {target:n.target,summary:n.failureSummary};})};});'
            'document.getElementById("axe-result").textContent=JSON.stringify({'
            'url:location.pathname,violations:violations,passes:result.passes.length,'
            'incomplete:result.incomplete.length});}'
            'var options={runOnly:{type:"tag",values:' + json.dumps(list(TAGS)) + '}};'
            'if (' + ('true' if forced else 'false') + ') options.rules={'
            '"color-contrast":{enabled:false}};'
            'axe.run(document,options)'
            '.then(report).catch(function(error){'
            'document.getElementById("axe-result").textContent=JSON.stringify({error:String(error)});});'
            '}());</script>')
        probe_path = target.parent / f'_axe_{target.stem}.html'
        try:
            probe_path.write_text(target.read_text(encoding='utf-8').replace(
                '</body>', probe + '</body>'), encoding='utf-8')
            dom = dump_dom(chrome, f'{base}/{probe_path.relative_to(site).as_posix()}',
                           extra=('--force-high-contrast',) if forced else ())
        finally:
            probe_path.unlink(missing_ok=True)
    match = re.search(r'<pre id="axe-result">(.*?)</pre>', dom, re.S)
    if not match:
        raise RuntimeError(f'{page}: the browser returned no axe result')
    payload = json.loads(html.unescape(re.sub(r'<[^>]+>', '', match.group(1))).strip())
    payload['page'] = page
    payload['theme'] = theme or 'light'
    payload['forced_colours'] = forced
    payload['width'] = width or 'viewport'
    return payload


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=pathlib.Path, default=ROOT / 'site')
    parser.add_argument('--axe', type=pathlib.Path, default=ROOT / 'local/axe.min.js')
    parser.add_argument('--chrome', default=None)
    parser.add_argument('--json', type=pathlib.Path,
                        default=ROOT / 'reports/a11y-new-pages-2026-12-08.json')
    parser.add_argument('--pages', nargs='*', default=list(PAGES))
    parser.add_argument('--theme', choices=('light', 'dark'), default='light')
    parser.add_argument('--forced-colours', action='store_true')
    parser.add_argument('--width', type=int, default=0)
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
    width_axe = site / '_axe.min.js'
    if args.width:
        shutil.copyfile(args.axe, width_axe)
    server, base = start_server(site)
    try:
        results = [scan_page(chrome, base, site, page, axe_source,
                             theme=args.theme, forced=args.forced_colours,
                             width=args.width)
                   for page in args.pages]
    finally:
        if args.width:
            width_axe.unlink(missing_ok=True)
        server.shutdown()
        server.server_close()
    report = {
        'generated_at': '2026-12-08',
        'axe': '4.14.0',
        'tags': list(TAGS),
        'theme': args.theme,
        'forced_colours': args.forced_colours,
        'width': args.width or 'viewport',
        'color_contrast': ('excluded under forced colours (system colours are not measurable)'
                           if args.forced_colours else 'enabled'),
        'pages': results,
        'summary': {
            'pages': len(results),
            'violations': sum(len(result.get('violations') or []) for result in results),
            'pages_with_violations': sum(1 for result in results
                                         if result.get('violations')),
        },
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report['summary'], indent=2))
    return 1 if report['summary']['violations'] else 0


if __name__ == '__main__':
    sys.exit(main())
