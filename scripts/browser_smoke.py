#!/usr/bin/env python3
"""Headless-browser smoke checks for the built site.

Checks that the static build cannot: search executes, Back clears the previous
results, the theme buttons change and persist the resolved theme, pages fit a
320px viewport, 200% text does not overflow, and forced-colours styling applies.

Requires Chrome or Chromium. Prints SKIP and exits 0 when none is found, so it
does not add a browser dependency to the normal test suite.

    python3 scripts/oln.py build
    python3 scripts/browser_smoke.py
    python3 scripts/browser_smoke.py --json reports/browser-smoke.json
"""
import argparse
import html
import json
import os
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


def find_chrome(explicit):
    if explicit:
        path = pathlib.Path(explicit).expanduser()
        return str(path.resolve()) if path.is_file() else None
    for name in ('CHROME', 'GOOGLE_CHROME'):
        value = os.environ.get(name)
        if value and pathlib.Path(value).is_file():
            return str(pathlib.Path(value).resolve())
    for name in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        found = shutil.which(name)
        if found:
            return str(pathlib.Path(found).resolve())
    for path in (
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        '/Applications/Chromium.app/Contents/MacOS/Chromium',
        '/usr/bin/google-chrome',
        '/usr/bin/chromium',
        r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    ):
        if pathlib.Path(path).is_file():
            return path
    return None


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def start_server(site):
    handler = partial(QuietHandler, directory=str(site))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f'http://127.0.0.1:{server.server_address[1]}'


def dump_dom(chrome, url, extra=(), budget=7000):
    profile = tempfile.mkdtemp(prefix='oln-smoke-')
    command = [
        chrome, '--headless=new', '--no-sandbox', '--disable-gpu',
        '--disable-crash-reporter', '--no-first-run',
        '--user-data-dir=' + profile,
        '--virtual-time-budget=' + str(budget),
        *extra, '--dump-dom', url,
    ]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=90)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    return result.stdout


def chrome_version(chrome):
    try:
        result = subprocess.run([chrome, '--version'], capture_output=True, text=True,
                                timeout=30)
    except OSError:
        return ''
    return (result.stdout or result.stderr).strip().splitlines()[0] if (
        result.stdout or result.stderr) else ''


def probe_value(dom, name):
    match = re.search(r'<pre id="smoke">(.*?)</pre>', dom, re.S)
    if not match:
        raise RuntimeError(f'{name}: the browser returned no probe result')
    text = html.unescape(re.sub(r'<[^>]+>', '', match.group(1))).strip()
    return json.loads(text)


SEARCH_PROBE = """<!doctype html><meta charset="utf-8"><title>search smoke</title>
<iframe id="f" src="search.html" style="width:800px;height:600px;border:0"></iframe>
<pre id="smoke">pending</pre>
<script>
var f = document.getElementById('f');
f.addEventListener('load', function () {
  setTimeout(function () {
    var w = f.contentWindow, d = f.contentDocument;
    var out = document.getElementById('smoke');
    var before = d.querySelectorAll('#search-results li').length;
    d.getElementById('q').value = 'terminology';
    var started = performance.now();
    d.getElementById('search-form').dispatchEvent(
      new Event('submit', {cancelable: true, bubbles: true}));
    var status = d.getElementById('search-status');
    var observer = new MutationObserver(function () {
      if (!/records match|No records/.test(status.textContent)) return;
      observer.disconnect();
      var matched = status.textContent;
      var elapsed = performance.now() - started;
      var results = d.querySelectorAll('#search-results li').length;
      w.history.back();
      setTimeout(function () {
        out.textContent = JSON.stringify({
          before: before,
          results: results,
          status: matched,
          elapsed_ms: Math.round(elapsed * 10) / 10,
          after_back_results: d.querySelectorAll('#search-results li').length,
          after_back_status: d.getElementById('search-status').textContent
        });
      }, 300);
    });
    observer.observe(status, {childList: true, subtree: true, characterData: true});
  }, 300);
});
</script>
"""


THEME_PROBE = """<!doctype html><meta charset="utf-8"><title>theme smoke</title>
<iframe id="f" src="index.html" style="width:800px;height:600px;border:0"></iframe>
<pre id="smoke">pending</pre>
<script>
var f = document.getElementById('f');
f.addEventListener('load', function () {
  setTimeout(function () {
    var w = f.contentWindow, d = f.contentDocument;
    var control = d.getElementById('theme-selector');
    function pressed() {
      return Array.prototype.map.call(d.querySelectorAll('.theme-mode-btn'), function (button) {
        return button.getAttribute('data-theme-value') + ':' + button.getAttribute('aria-pressed');
      });
    }
    function state() {
      return {
        mode: d.documentElement.getAttribute('data-theme-mode'),
        theme: d.documentElement.getAttribute('data-theme'),
        pressed: pressed(),
        stored: w.localStorage.getItem('oln.theme'),
        status: d.getElementById('theme-status') ? d.getElementById('theme-status').textContent : ''
      };
    }
    var before = {hidden: control.hidden, label: d.getElementById('theme-label').textContent,
                  theme: state()};
    d.querySelector('[data-theme-value="dark"]').click();
    var dark = state();
    d.querySelector('[data-theme-value="light"]').click();
    var light = state();
    d.querySelector('[data-theme-value="system"]').click();
    var system = state();
    document.getElementById('smoke').textContent = JSON.stringify({
      before: before, dark: dark, light: light, system: system
    });
  }, 300);
});
</script>
"""


REFLOW_PROBE = """<!doctype html><meta charset="utf-8"><title>reflow smoke</title>
<iframe id="f" style="width:320px;height:900px;border:0"></iframe>
<pre id="smoke">pending</pre>
<script>
var pages = __PAGES__;
var index = 0, results = [];
var f = document.getElementById('f');
function next() {
  if (index >= pages.length) {
    document.getElementById('smoke').textContent = JSON.stringify({pages: results});
    return;
  }
  var page = pages[index++];
  f.onload = function () {
    setTimeout(function () {
      var d = f.contentDocument;
      var offenders = [];
      d.querySelectorAll('*').forEach(function (element) {
        var rect = element.getBoundingClientRect();
        if (rect.right > 320.5 || rect.width > 320.5) {
          offenders.push(element.tagName.toLowerCase()
            + (element.className ? '.' + String(element.className).split(' ').join('.') : '')
            + ' w=' + Math.round(rect.width) + ' right=' + Math.round(rect.right));
        }
      });
      results.push({page: page, scroll_width: d.documentElement.scrollWidth,
                    offenders: offenders.slice(0, 5)});
      next();
    }, 250);
  };
  f.src = page;
}
next();
</script>
"""


TEXT_RESIZE_PROBE = """<!doctype html><meta charset="utf-8"><title>text resize smoke</title>
<iframe id="f" src="index.html" style="width:320px;height:900px;border:0"></iframe>
<pre id="smoke">pending</pre>
<script>
var f = document.getElementById('f');
f.addEventListener('load', function () {
  setTimeout(function () {
    var d = f.contentDocument;
    d.documentElement.style.fontSize = '32px';
    setTimeout(function () {
      var offenders = [];
      d.querySelectorAll('*').forEach(function (element) {
        var rect = element.getBoundingClientRect();
        if (rect.right > 320.5 || rect.width > 320.5) {
          offenders.push(element.tagName.toLowerCase()
            + (element.className ? '.' + String(element.className).split(' ').join('.') : '')
            + ' w=' + Math.round(rect.width) + ' right=' + Math.round(rect.right));
        }
      });
      document.getElementById('smoke').textContent = JSON.stringify({
        scroll_width: d.documentElement.scrollWidth,
        offenders: offenders.slice(0, 5)
      });
    }, 500);
  }, 300);
});
</script>
"""


FORCED_PROBE = """<!doctype html><meta charset="utf-8"><title>forced colours smoke</title>
<iframe id="f" src="index.html" style="width:800px;height:600px;border:0"></iframe>
<pre id="smoke">pending</pre>
<script>
var f = document.getElementById('f');
f.addEventListener('load', function () {
  setTimeout(function () {
    var w = f.contentWindow, d = f.contentDocument;
    var control = d.getElementById('theme-selector');
    var pressed = d.querySelector('.theme-mode-btn[aria-pressed="true"]');
    var controlStyle = w.getComputedStyle(control);
    var pressedStyle = pressed ? w.getComputedStyle(pressed) : null;
    document.getElementById('smoke').textContent = JSON.stringify({
      forced: w.matchMedia('(forced-colors: active)').matches,
      contrast: w.matchMedia('(prefers-contrast: more)').matches,
      control_border: controlStyle.borderTopWidth,
      pressed_outline: pressedStyle
        ? pressedStyle.outlineStyle + ' ' + pressedStyle.outlineWidth : ''
    });
  }, 300);
});
</script>
"""


def run(site, chrome, json_out=None):
    probes = {
        'search': SEARCH_PROBE,
        'theme': THEME_PROBE,
        'reflow': REFLOW_PROBE,
        'text_resize': TEXT_RESIZE_PROBE,
        'forced_colours': FORCED_PROBE,
    }
    prefix = f'_smoke_{os.getpid()}_'
    written = []
    server = None
    try:
        for name, body in probes.items():
            if name == 'reflow':
                candidates = ['index.html', 'search.html',
                              'how-oln-works.html',
                              'records/occ-terminology-architecture/', 'records/govstack/',
                              'events/gdhf-2026.html', 'events/fosdem-2027.html',
                              'topics/health.html',
                              'claims.html', 'questions.html', 'experiments.html',
                              'lessons.html', 'learning.html', 'learning-threads.html',
                              'rounds.html', 'authoring.html', 'api/index.html',
                              'accessibility.html']
                pages = [page for page in candidates
                         if (site / page).is_file()
                         or (site / page / 'index.html').is_file()]
                body = body.replace('__PAGES__', json.dumps(pages))
            path = site / f'{prefix}{name}.html'
            path.write_text(body, encoding='utf-8')
            written.append(path)
        server, base = start_server(site)
        checks = {}
        checks['search'] = probe_value(
            dump_dom(chrome, f'{base}/{prefix}search.html'), 'search')
        checks['theme'] = probe_value(
            dump_dom(chrome, f'{base}/{prefix}theme.html'), 'theme')
        checks['reflow'] = probe_value(
            dump_dom(chrome, f'{base}/{prefix}reflow.html'), 'reflow')
        checks['text_resize'] = probe_value(
            dump_dom(chrome, f'{base}/{prefix}text_resize.html'), 'text_resize')
        checks['forced_colours'] = probe_value(
            dump_dom(chrome, f'{base}/{prefix}forced_colours.html',
                     extra=('--force-high-contrast',)), 'forced_colours')
        payload = site / 'resources.json'
        if payload.is_file():
            checks['search']['payload_bytes'] = payload.stat().st_size
    finally:
        for path in written:
            path.unlink(missing_ok=True)
        if server:
            server.shutdown()
            server.server_close()

    failures = []
    search = checks['search']
    if search['results'] < 1:
        failures.append('search returned no results')
    if search['after_back_results'] != 0 or search['after_back_status'] != 'Enter one or more words.':
        failures.append('Back did not clear the previous search results')
    theme = checks['theme']
    if theme['before']['hidden']:
        failures.append('theme control stayed hidden')
    if theme['before']['label'] != 'Theme':
        failures.append('theme control has no visible label')
    if theme['dark']['theme'] != 'dark' or theme['dark']['stored'] != 'dark':
        failures.append('Dark did not resolve or persist')
    if theme['dark']['pressed'].count('dark:true') != 1:
        failures.append('Dark did not update the pressed state')
    if theme['light']['theme'] != 'light' or theme['light']['stored'] != 'light':
        failures.append('Light did not resolve or persist')
    if theme['system']['mode'] != 'system' or theme['system']['stored'] is not None:
        failures.append('System did not clear the site override')
    if theme['system']['theme'] is not None:
        failures.append('System should leave data-theme unset so CSS follows the device')
    if 'reset' not in theme['system']['status'].lower():
        failures.append('System did not announce the reset')
    for page in checks['reflow']['pages']:
        if page['scroll_width'] > 321:
            failures.append(f"320px reflow overflows on {page['page']}")
    if checks['text_resize']['scroll_width'] > 321:
        failures.append('200% text overflows at 320px')
    forced = checks['forced_colours']
    if forced['forced']:
        if forced['control_border'] == '0px' or forced['pressed_outline'].startswith('none'):
            failures.append('forced-colours styling did not apply')
    else:
        forced['skipped'] = 'the browser did not emulate forced colours'

    report = {'chrome': chrome, 'chrome_version': chrome_version(chrome),
              'site': str(site), 'checks': checks,
              'failures': failures, 'ok': not failures}
    if json_out:
        json_out.parent.mkdir(parents=True, exist_ok=True)
        json_out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))
    return 1 if failures else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=pathlib.Path, default=ROOT / 'site')
    parser.add_argument('--chrome', default=None)
    parser.add_argument('--json', type=pathlib.Path, default=None)
    args = parser.parse_args(argv)
    site = args.site.resolve()
    if not (site / 'index.html').is_file():
        print(f'error: no built site at {site}; run python3 scripts/oln.py build',
              file=sys.stderr)
        return 2
    chrome = find_chrome(args.chrome)
    if not chrome:
        print('SKIP: no Chrome or Chromium found; set CHROME=/path/to/chrome')
        return 0
    return run(site, chrome, args.json)


if __name__ == '__main__':
    sys.exit(main())
