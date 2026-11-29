"""Source monitoring.

Deterministic change detection comes before any enrichment: if a tracked source has not
changed since it was last reviewed, nothing downstream needs to look at it again.

The registry is `config/sources.json` (hand-edited). The state is
`reports/source-state.json` (written by `check-sources`), so a change to a tracked source
appears as a reviewable diff and a reviewed revision is never silently replaced.

Nothing here edits a knowledge record. A changed source produces a review task, not a new
claim.
"""
import hashlib, json, os, re, urllib.error, urllib.request
from urllib.parse import quote
from pathlib import Path

from .model import safe_url, today

REGISTRY_PATH = 'config/sources.json'
STATE_PATH = 'reports/source-state.json'
SOURCE_TYPES = ('github-repo', 'github-file', 'web', 'feed')
USER_AGENT = 'Mozilla/5.0 (compatible; OLN source check; +https://mgifford.github.io/oln/)'
GITHUB_RE = re.compile(r'^https?://github\.com/([^/]+)/([^/]+?)(?:/|$)')


def load_registry(root):
    path = Path(root) / REGISTRY_PATH
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding='utf-8'))


def validate_registry(entries):
    errors, seen = [], set()
    for index, entry in enumerate(entries, 1):
        label = entry.get('id') or f'entry {index}'
        if not entry.get('id'):
            errors.append(f'{label}: missing id')
        elif entry['id'] in seen:
            errors.append(f'{label}: duplicate id')
        seen.add(entry.get('id'))
        if not safe_url(entry.get('url')):
            errors.append(f'{label}: url must be an absolute http(s) URL')
        if entry.get('type') not in SOURCE_TYPES:
            errors.append(f'{label}: type must be one of {", ".join(SOURCE_TYPES)}')
        if 'enabled' in entry and not isinstance(entry['enabled'], bool):
            errors.append(f'{label}: enabled must be true or false')
    return errors


def load_state(root):
    path = Path(root) / STATE_PATH
    if not path.exists():
        return {'sources': {}}
    return json.loads(path.read_text(encoding='utf-8'))


def save_state(root, state):
    path = Path(root) / STATE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False) + '\n',
                    encoding='utf-8')


def fetch(url, headers=None, timeout=25):
    """Return (status, headers, body bytes). Raises on transport failure."""
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.status, dict(response.headers), response.read(262144)


def github_parts(url):
    match = GITHUB_RE.match(url)
    return (match.group(1), match.group(2)) if match else (None, None)


def revision_for(source, fetcher=fetch):
    """Return (revision, detail). Raises ValueError when the source cannot be read."""
    url, kind = source.get('url', ''), source.get('type')
    token = os.environ.get('GITHUB_TOKEN', '')
    api_headers = {'Accept': 'application/vnd.github+json'}
    if token:
        api_headers['Authorization'] = f'Bearer {token}'

    if kind == 'github-repo':
        owner, repo = github_parts(url)
        if not owner:
            raise ValueError('not a github repository URL')
        status, _headers, body = fetcher(
            f'https://api.github.com/repos/{owner}/{repo}/commits?per_page=1', api_headers)
        commits = json.loads(body or b'[]')
        if not commits:
            raise ValueError('repository returned no commits')
        commit = commits[0]
        return commit['sha'], f"commit {commit['commit']['committer']['date'][:10]}"

    if kind == 'github-file':
        owner, repo = github_parts(url)
        if not owner:
            raise ValueError('not a github URL')
        path = re.sub(r'^https?://github\.com/[^/]+/[^/]+/(?:blob|raw)/[^/]+/', '', url)
        if not path or path == url:
            raise ValueError('could not read a file path from the URL')
        # The commits endpoint is smaller and more precise than the contents API,
        # which returns whole files and fails on large ones.
        query = quote(path, safe='/')
        status, _headers, body = fetcher(
            f'https://api.github.com/repos/{owner}/{repo}/commits'
            f'?path={query}&per_page=1', api_headers)
        commits = json.loads(body or b'[]')
        if not commits:
            raise ValueError('no commits touch this file')
        commit = commits[0]
        return commit['sha'], f"file {path}" + \
            f" ({commit['commit']['committer']['date'][:10]})" 

    status, headers, body = fetcher(url)
    etag = headers.get('ETag') or headers.get('etag')
    if etag:
        return etag.strip('"'), 'ETag'
    modified = headers.get('Last-Modified') or headers.get('last-modified')
    digest = hashlib.sha256(body or b'').hexdigest()[:16]
    return digest, ('content hash; Last-Modified ' + modified) if modified else 'content hash'


def check(root, fetcher=fetch, dry_run=False):
    """Detect the current revision of every enabled source. Returns a report."""
    entries = load_registry(root)
    errors = validate_registry(entries)
    if errors:
        raise ValueError('; '.join(errors))
    state = load_state(root)
    known = state.setdefault('sources', {})
    report = {'checked': 0, 'changed': [], 'unchanged': [], 'new': [], 'errors': [],
              'skipped': []}
    stamp = today()

    for entry in entries:
        if not entry.get('enabled', True):
            report['skipped'].append(entry['id'])
            continue
        try:
            revision, detail = revision_for(entry, fetcher)
        except Exception as exc:  # noqa: BLE001 - a broken source is data, not a crash
            report['errors'].append((entry['id'], str(exc)))
            continue
        report['checked'] += 1
        previous = known.get(entry['id'], {})
        entry_state = dict(previous)
        entry_state.update({'detected': revision, 'detected_at': stamp, 'detail': detail})
        if not previous:
            report['new'].append((entry['id'], revision))
        elif previous.get('detected') != revision:
            report['changed'].append((entry['id'], previous.get('detected'), revision))
        elif previous.get('reviewed') != revision:
            report['changed'].append((entry['id'], previous.get('reviewed', 'never reviewed'),
                                      revision))
        else:
            report['unchanged'].append(entry['id'])
        known[entry['id']] = entry_state

    report['affects'] = {source_id: entry.get('affects', [])
                         for source_id, entry in known.items()}
    if not dry_run:
        save_state(root, state)
    return report


def review(root, source_id, reviewer='', note='', force=False, records=None):
    """Mark the currently detected revision as reviewed.

    Refuses a stale detection: reviewing yesterday's revision while a newer one exists
    would record a review that never happened.
    """
    state = load_state(root)
    entry = state.get('sources', {}).get(source_id)
    if not entry or not entry.get('detected'):
        raise ValueError(f'no detected revision for {source_id!r}; run check-sources first')
    if not force and entry.get('detected_at') != today():
        raise ValueError(f'the detected revision for {source_id!r} is from '
                         f'{entry.get("detected_at")}; run check-sources first '
                         f'(or pass --force)')
    entry['reviewed'] = entry['detected']
    entry['reviewed_at'] = today()
    entry['reviewed_by'] = reviewer or os.environ.get('OLN_REVIEWER', 'unknown')
    if note:
        entry['note'] = note
    if records is not None:
        entry['affects'] = list(records)
    save_state(root, state)
    return entry


def pending_review(root):
    """Sources whose detected revision differs from the reviewed one. No network."""
    state = load_state(root)
    pending = []
    for source_id, entry in sorted(state.get('sources', {}).items()):
        if not entry.get('detected'):
            continue
        if entry.get('reviewed') != entry.get('detected'):
            pending.append((source_id, entry))
    return pending


def report_text(report, titles=None):
    titles = titles or {}

    def affected(source_id):
        ids = report.get('affects', {}).get(source_id) or []
        if not ids:
            return ''
        named = ', '.join(f'{record_id}' + (f' ({titles[record_id]})'
                                            if record_id in titles else '')
                          for record_id in ids)
        return '   affects ' + named

    lines = [f"Checked {report['checked']} source(s): "
             f"{len(report['changed'])} changed, {len(report['new'])} new, "
             f"{len(report['unchanged'])} unchanged, {len(report['errors'])} error(s), "
             f"{len(report['skipped'])} disabled."]
    for source_id, previous, revision in report['changed']:
        lines.append(f"  changed  {source_id}: {str(previous)[:12]} -> {str(revision)[:12]}"
                     + affected(source_id))
    for source_id, revision in report['new']:
        lines.append(f"  new      {source_id}: {str(revision)[:12]}" + affected(source_id))
    for source_id, message in report['errors']:
        lines.append(f"  error    {source_id}: {message}")
    if report['changed'] or report['new']:
        lines.append('Review a source with: python3 scripts/oln.py review-source <id>')
    return '\n'.join(lines)
