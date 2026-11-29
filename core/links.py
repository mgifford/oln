"""Link integrity for recorded sources.

A record claims a source. If the source has moved or gone, the claim is weaker than the
record implies, so this reports it. It never edits a record: a human decides whether to
replace a link, drop the claim, or accept that the page is gone.

Classification is deliberately conservative:

* ``ok``          — 2xx (after redirects)
* ``blocked``     — 401/403/429: often a bot filter, not a missing page. Needs a person.
* ``broken``      — other 4xx: the page is gone or the path changed.
* ``error``       — 5xx: the server answered, but not with the page.
* ``unreachable`` — DNS, TLS or timeout.

Only ``broken``, ``error`` and ``unreachable`` are failures. ``blocked`` is advisory,
because a check that treats every Cloudflare 403 as rot would be ignored within a week.
"""
import json, shutil, socket, subprocess, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .model import banned_host, safe_url

USER_AGENT = ('Mozilla/5.0 (compatible; OLN link check; '
              '+https://mgifford.github.io/oln/)')
FAILURES = ('broken', 'error', 'unreachable')


def classify(status):
    if status is None:
        return 'unreachable'
    if 200 <= status < 300:
        return 'ok'
    if status in (401, 403, 429):
        return 'blocked'
    if 300 <= status < 400:
        return 'blocked'
    if 400 <= status < 500:
        return 'broken'
    if 500 <= status < 600:
        return 'error'
    return 'error'


def fetch_status(url, timeout=15):
    """Return (status or None, final_url, error_message or None).

    Prefers curl, because it enforces a hard deadline (urllib can block on DNS for longer
    than its timeout) and behaves like a browser for redirects. Falls back to urllib.
    """
    curl = shutil.which('curl')
    if curl:
        try:
            completed = subprocess.run(
                [curl, '-s', '-o', '/dev/null', '-w', '%{http_code}\t%{url_effective}',
                 '-L', '--max-redirs', '5', '--max-time', str(timeout),
                 '-A', USER_AGENT, url],
                capture_output=True, text=True, timeout=timeout + 10)
            code, _sep, final = completed.stdout.partition('\t')
            code = code.strip()
            if not code or code == '000':
                return None, url, (completed.stderr.strip() or 'no response')
            return int(code), (final.strip() or url), None
        except subprocess.TimeoutExpired:
            return None, url, 'timeout'
    return _fetch_urllib(url, timeout)


def _fetch_urllib(url, timeout=15):
    request = urllib.request.Request(url, method='GET', headers={
        'User-Agent': USER_AGENT,
        'Accept': 'text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8',
    })
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            response.read(1024)
            return response.status, response.geturl(), None
    except urllib.error.HTTPError as exc:
        return exc.code, url, None
    except urllib.error.URLError as exc:
        return None, url, str(exc.reason)
    except (socket.timeout, TimeoutError):
        return None, url, 'timeout'
    except (ValueError, OSError) as exc:
        return None, url, str(exc)


def collect(root, record_id=None):
    """[(record_id, url)] for every source and evidence URL in the node."""
    targets = []
    for path in sorted((Path(root) / 'knowledge').rglob('*.json')):
        try:
            record = json.loads(path.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if not isinstance(record, dict):
            continue
        if record_id and record.get('id') != record_id:
            continue
        for source in record.get('sources') or []:
            if isinstance(source, dict) and safe_url(source.get('url')):
                targets.append((record.get('id', path.stem), source['url']))
        for item in record.get('evidence') or []:
            if isinstance(item, dict) and safe_url(item.get('url')):
                targets.append((record.get('id', path.stem), item['url']))
    return targets


def check(root, record_id=None, timeout=15, workers=8, fetcher=None):
    """Check every recorded URL once. Returns a result dict."""
    fetcher = fetcher or fetch_status
    targets = [(record, url) for record, url in collect(root, record_id)
               if not banned_host(url)]
    unique = []
    for _record_id, url in targets:
        if url not in unique:
            unique.append(url)

    def run(url):
        return url, fetcher(url, timeout)

    results = {}
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for url, (status, final_url, error) in pool.map(run, unique):
            results[url] = {
                'status': status,
                'final_url': final_url,
                'error': error,
                'result': classify(status),
            }

    owners = {}
    for record, url in targets:
        owners.setdefault(url, [])
        if record not in owners[url]:
            owners[url].append(record)

    counts = {}
    for url, info in results.items():
        counts[info['result']] = counts.get(info['result'], 0) + 1

    return {
        'checked': len(unique),
        'records': len({record for record, _url in targets}),
        'timeout': timeout,
        'counts': counts,
        'urls': {url: dict(info, records=owners.get(url, []))
                 for url, info in results.items()},
    }


def failures(result):
    return {url: info for url, info in result['urls'].items()
            if info['result'] in FAILURES}


def blocked(result):
    return {url: info for url, info in result['urls'].items()
            if info['result'] == 'blocked'}


def report(result, include_blocked=False):
    counts = result['counts']
    lines = [f"Checked {result['checked']} unique URLs from {result['records']} records "
             f"(timeout {result['timeout']}s).",
             ', '.join(f'{name}: {counts.get(name, 0)}'
                       for name in ('ok', 'blocked', 'broken', 'error', 'unreachable'))]
    broken = failures(result)
    if broken:
        lines.append('')
        lines.append('Broken, failing or unreachable:')
        for url, info in sorted(broken.items()):
            detail = info['status'] if info['status'] is not None else (info['error'] or 'no response')
            owners = ', '.join(info['records'])
            lines.append(f"  {detail}  {url}")
            lines.append(f"        recorded in: {owners}")
    if include_blocked and blocked(result):
        lines.append('')
        lines.append('Blocked (often a bot filter; check in a browser before acting):')
        for url, info in sorted(blocked(result).items()):
            lines.append(f"  {info['status']}  {url}  [{', '.join(info['records'])}]")
    if not broken and not (include_blocked and blocked(result)):
        lines.append('No failing links.')
    return '\n'.join(lines)


def write_json(result, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(result, indent=2, sort_keys=True) + '\n',
                          encoding='utf-8')
