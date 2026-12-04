"""Offline reading pack: copies of the sources a reviewer needs where there is no network.

Before approving, a reviewer checks that a record's summary matches what its sources say
(governance/GOVERNANCE.md). On a plane that needs a copy of each source. `offline-pack` saves
one copy of every source and evidence URL cited by the records waiting for review, and by
staged updates, into `local/offline/` with an index page that links each record to its copies.

- On demand only, and the only step that needs a network. Nothing reads the pack during a
  build, and `local/` is gitignored: copies are for the reviewer's own reading, are never
  committed or published, and keep their own licences.
- A site that refuses the request is recorded as not saved, with the reason. The pack does not
  retry with another identity; the index lists those URLs so a person can save them by hand.
- Files larger than the limit are skipped after reading at most one byte past it.
- A rerun fetches only what is missing, so it can be resumed on a slow connection.
- It does not show that a source is still reachable when the record is approved. Run
  `check-links` after landing for that.
"""
import json, os, re, socket, urllib.error, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit

from .model import esc, iter_records, safe_url, today
from .updates import pending_updates

AGENT = 'Mozilla/5.0 (compatible; OLN offline reading pack; Open Learning Network)'
EXTENSIONS = {
    'application/pdf': '.pdf', 'text/html': '.html', 'application/xhtml+xml': '.html',
    'application/json': '.json', 'text/plain': '.txt', 'text/markdown': '.md',
    'text/csv': '.csv', 'application/xml': '.xml', 'text/xml': '.xml',
    'image/png': '.png', 'image/jpeg': '.jpg', 'image/webp': '.webp',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
}
PAGE_CSS = ('body{font:1.1rem/1.6 system-ui;max-width:78ch;margin:auto;padding:1rem;'
            'color-scheme:light dark;background:Canvas;color:CanvasText;overflow-wrap:break-word}'
            'a{overflow-wrap:anywhere;color:LinkText}:focus-visible{outline:3px solid;outline-offset:3px}'
            '.meta{font-size:1rem}')


def _urls(items):
    for item in items or []:
        url = item.get('url') if isinstance(item, dict) else None
        if safe_url(url):
            yield url.strip()


def record_urls(record):
    """Source and evidence URLs of one record, in order, without repeats."""
    seen = []
    for url in list(_urls(record.get('sources'))) + list(_urls(record.get('evidence'))):
        if url not in seen:
            seen.append(url)
    return seen


def update_urls(update):
    """URLs a staged update would add: new sources, replaced sources, and set evidence or sources."""
    fields = update.get('set_fields') or {}
    found = (list(_urls(update.get('add_sources'))) + list(_urls(update.get('set_sources')))
             + list(_urls(fields.get('sources'))) + list(_urls(fields.get('evidence'))))
    seen = []
    for url in found:
        if url not in seen:
            seen.append(url)
    return seen


def select(root, ids=()):
    """What to pack: the records named, or every pending record and every staged update.

    Returns (items, missing): items are dicts with id, title, review_status, reason and urls.
    """
    records = {r['id']: r for _p, r, _e in iter_records(root)
               if isinstance(r, dict) and isinstance(r.get('id'), str)}
    updates = {u.get('record_id'): u for u in pending_updates(root)}
    wanted = list(ids) if ids else sorted(
        {i for i, r in records.items() if r.get('review_status') == 'pending'} | set(updates))
    items, missing = [], []
    for record_id in wanted:
        record = records.get(record_id)
        if record is None:
            missing.append(record_id)
            continue
        reasons, urls = [], record_urls(record)
        if record.get('review_status') == 'pending':
            reasons.append('pending review')
        update = updates.get(record_id)
        if update:
            reasons.append(f'staged update ({update.get("status")}): {update.get("origin") or "no description"}')
            urls += [u for u in update_urls(update) if u not in urls]
        items.append({'id': record_id, 'title': record.get('title') or record_id,
                      'review_status': record.get('review_status', ''),
                      'reason': '; '.join(reasons) or 'named on the command line', 'urls': urls})
    return items, missing


def filename(url, content_type=''):
    """A stable, readable file name: a short hash, the host and path, and a type extension."""
    parts = urlsplit(url)
    stem = re.sub(r'[^a-z0-9]+', '-', f'{parts.hostname or ""} {parts.path}'.lower()).strip('-')
    ext = EXTENSIONS.get(content_type.split(';')[0].strip().lower(), '')
    if not ext:
        match = re.search(r'\.([a-z0-9]{2,5})$', parts.path.lower())
        ext = f'.{match.group(1)}' if match else '.html'
    return f'{sha256(url.encode()).hexdigest()[:10]}-{stem[:70] or "source"}{ext}'


def fetch(url, timeout=30, max_bytes=25 * 2 ** 20):
    """Return (content_type, body). Reads at most max_bytes + 1 bytes; errors propagate."""
    request = urllib.request.Request(url, headers={'User-Agent': AGENT, 'Accept': '*/*'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.headers.get('Content-Type', ''), response.read(max_bytes + 1)


def _reason(error):
    if isinstance(error, urllib.error.HTTPError):
        return f'HTTP {error.code}'
    if isinstance(error, (socket.timeout, TimeoutError)):
        return 'timed out'
    if isinstance(error, urllib.error.URLError):
        return f'unreachable: {error.reason}'
    return f'{type(error).__name__}: {error}'


def _size(count):
    return f'{count / 2 ** 20:.1f} MB' if count >= 2 ** 20 else f'{max(1, round(count / 1024))} KB'


def pack(root, ids=(), out=None, fetcher=None, max_mb=25, workers=6, refresh=False, as_of=None):
    """Save copies, write manifest.json and index.html. Returns (out, items, missing, counts)."""
    root = Path(root)
    out = Path(out) if out else root / 'local' / 'offline'
    files = out / 'files'
    files.mkdir(parents=True, exist_ok=True)
    manifest_path = out / 'manifest.json'
    manifest = {}
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        except ValueError:
            manifest = {}
    items, missing = select(root, ids)
    urls = []
    for item in items:
        urls += [u for u in item['urls'] if u not in urls]
    max_bytes = int(max_mb * 2 ** 20)
    fetcher = fetcher or (lambda url: fetch(url, max_bytes=max_bytes))
    stamp = as_of or today()

    def one(url):
        entry = manifest.get(url) or {}
        if (not refresh and entry.get('status') == 'saved'
                and (files / entry.get('file', '')).is_file()):
            return url, entry
        try:
            content_type, body = fetcher(url)
        except Exception as error:  # every network failure is recorded, never raised
            return url, {'status': 'not saved', 'reason': _reason(error), 'tried_at': stamp}
        if len(body) > max_bytes:
            return url, {'status': 'not saved', 'reason': f'larger than {max_mb:g} MB',
                         'tried_at': stamp}
        name = filename(url, content_type)
        (files / name).write_bytes(body)
        return url, {'status': 'saved', 'file': name, 'bytes': len(body),
                     'content_type': content_type.split(';')[0].strip(), 'saved_at': stamp}

    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for url, entry in pool.map(one, urls):
            manifest[url] = entry
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n',
                             encoding='utf-8')
    (out / 'index.html').write_text(index_html(root, out, items, manifest, stamp),
                                    encoding='utf-8')
    counts = Counter(manifest[u]['status'] for u in urls)
    counts['bytes'] = sum(manifest[u].get('bytes', 0) for u in urls)
    return out, items, missing, counts


def index_html(root, out, items, manifest, stamp):
    """One accessible page, no script: each record, why it is here, and its saved copies."""
    preview = os.path.relpath(Path(root) / 'preview' / 'index.html', out).replace(os.sep, '/')
    urls = {u for item in items for u in item['urls']}
    saved = sum(1 for u in urls if manifest.get(u, {}).get('status') == 'saved')
    parts = [
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>Offline reading pack</title><style>{PAGE_CSS}</style></head><body><main>'
        '<h1>Offline reading pack</h1>'
        f'<p>Made {esc(stamp)} for {len(items)} record(s). {saved} of {len(urls)} sources saved. '
        'These copies are for your own reading: <code>local/</code> is never committed or '
        'published, and each source keeps its own licence. A saved copy does not show that the '
        'source is still reachable: run <code>python3 scripts/oln.py check-links</code> after '
        'landing, before you approve.</p>'
        f'<p>Record cards: <a href="{esc(preview)}">the preview build</a> (run '
        '<code>python3 scripts/oln.py preview</code> first). Review steps: '
        '<code>docs/REVIEW-ON-FLIGHT.md</code>.</p>']
    for item in items:
        anchor = esc(item['id'])
        parts.append(f'<section aria-labelledby="h-{anchor}"><h2 id="h-{anchor}">{esc(item["title"])}</h2>'
                     f'<p class="meta"><code>{anchor}</code>, {esc(item["reason"])}. '
                     f'<a href="{esc(preview)}#{anchor}">Card in the preview</a>.</p>')
        if not item['urls']:
            parts.append('<p>No source URLs.</p></section>')
            continue
        parts.append('<ul>')
        for url in item['urls']:
            entry = manifest.get(url, {})
            if entry.get('status') == 'saved':
                kind = (entry.get('content_type') or 'file').split('/')[-1].upper()
                parts.append(f'<li><a href="files/{esc(entry["file"])}">Saved copy</a> '
                             f'({esc(kind)}, {_size(entry.get("bytes", 0))}) of '
                             f'<a href="{esc(url)}">{esc(url)}</a></li>')
            else:
                parts.append(f'<li>Not saved ({esc(entry.get("reason", "not tried"))}): '
                             f'<a href="{esc(url)}">{esc(url)}</a>. Save it from a browser before '
                             'you leave, if you need it.</li>')
        parts.append('</ul></section>')
    parts.append('</main></body></html>\n')
    return ''.join(parts)
