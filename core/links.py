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
import json, shutil, socket, subprocess, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .model import banned_host, safe_url

USER_AGENT = ('Mozilla/5.0 (compatible; OLN link check; '
              'Open Learning Network)')
# Some WAFs allow a plain curl client but block anything that looks like a custom bot.
PLAIN_AGENT = 'curl/8.7.1'
FAILURES = ('broken', 'error', 'unreachable')


def classify(status):
    if status is None:
        return 'unreachable'
    if 200 <= status < 300:
        return 'ok'
    if status in (401, 402, 403, 429):
        return 'blocked'
    if 300 <= status < 400:
        return 'blocked'
    if 400 <= status < 500:
        return 'broken'
    if 500 <= status < 600:
        return 'error'
    return 'error'


TRANSIENT = (None, 429, 500, 502, 503, 504)
# A slow host can look unreachable at the normal timeout. sparked.csiro.au answers in
# 18-35 seconds when it answers at all, which read as dead at the workflow's 20 seconds.
SLOW_RETRY_TIMEOUT = 45
EXCEPTIONS_PATH = 'config/link-check-exceptions.json'


def fetch_status(url, timeout=15):
    status, final, error = _fetch_once(url, timeout)
    if status in (403, 406):
        # Retry as a plain curl client: some sites block our descriptive agent but serve the
        # same page to an unadorned request. The fallback is not a disguise, just a second try.
        retry, retry_final, _ = _fetch_once(url, timeout, PLAIN_AGENT)
        if retry is not None and 200 <= retry < 300:
            return retry, retry_final, None
    if status in TRANSIENT:
        time.sleep(2)
        status, final, error = _fetch_once(url, timeout)
    return status, final, error


def _fetch_once(url, timeout=15, agent=USER_AGENT):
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
                 '--http1.1', '-A', agent, url],
                capture_output=True, text=True, timeout=timeout + 10)
            code, _sep, final = completed.stdout.partition('\t')
            code = code.strip()
            if not code or code == '000':
                return None, url, (completed.stderr.strip() or 'no response')
            return int(code), (final.strip() or url), None
        except subprocess.TimeoutExpired:
            return None, url, 'timeout'
    return _fetch_urllib(url, timeout, agent)


def _fetch_urllib(url, timeout=15, agent=USER_AGENT):
    request = urllib.request.Request(url, method='GET', headers={
        'User-Agent': agent,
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


def load_exceptions(root):
    path = Path(root) / EXCEPTIONS_PATH
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding='utf-8'))
    return {entry['url']: entry for entry in data.get('exceptions', [])}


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


def check(root, record_id=None, timeout=15, workers=8, fetcher=None, retry_delay=3):
    """Check every recorded URL once. Returns a result dict."""
    fetcher = fetcher or fetch_status
    exceptions = load_exceptions(root)
    targets = [(record, url) for record, url in collect(root, record_id)
               if not banned_host(url) and url not in exceptions]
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

    # One delayed second pass over the failures only. Runners see transient DNS and
    # 5xx responses often enough that a single miss is not evidence.
    retry = [url for url, info in results.items() if info['result'] in FAILURES]
    if retry and retry_delay is not None:
        if retry_delay:
            time.sleep(retry_delay)
        for url in retry:
            second = (max(timeout * 3, SLOW_RETRY_TIMEOUT)
                      if results[url]['result'] == 'unreachable' else timeout)
            status, final_url, error = fetcher(url, second)
            info = {'status': status, 'final_url': final_url, 'error': error,
                    'result': classify(status)}
            if info['result'] == 'ok':
                results[url] = info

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
        'excepted': {url: entry for url, entry in exceptions.items()
                     if any(url == target for _record, target in collect(root, record_id))},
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
    if result.get('excepted'):
        lines.append(f"Excepted by config/link-check-exceptions.json: {len(result['excepted'])}")
        for url, entry in sorted(result['excepted'].items()):
            lines.append(f"  ~ {url} ({entry.get('reason', '')})")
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
