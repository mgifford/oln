"""Source monitoring.

Deterministic change detection comes before any enrichment: if a tracked source has not
changed since it was last reviewed, nothing downstream needs to look at it again.

The registry is `config/sources.json` (hand-edited). The state is
`reports/source-state.json` (written by `check-sources`), so a change to a tracked source
appears as a reviewable diff and a reviewed revision is never silently replaced.

Nothing here edits a knowledge record. A changed source produces a review task, not a new
claim.
"""
import hashlib, json, os, re
from urllib.parse import quote
from pathlib import Path

from .model import safe_url, source_id, today

REGISTRY_PATH = 'config/sources.json'
STATE_PATH = 'reports/source-state.json'
SOURCE_TYPES = ('github-repo', 'github-file', 'web', 'feed')
USER_AGENT = 'Mozilla/5.0 (compatible; OLN source check; Open Learning Network)'
GITHUB_RE = re.compile(r'^https?://github\.com/([^/]+)/([^/]+?)(?:/|$)')
DIFF_MAX_FILES = 8
DIFF_MAX_CHARS = 3500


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


def fetch(url, headers=None, timeout=25, limit=262144):
    """Return (status, headers, body bytes). Raises on transport failure."""
    import urllib.request  # here, so a build that never fetches does not load the HTTP stack
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.status, dict(response.headers), response.read(limit)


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


def _api_headers():
    headers = {'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN', '')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    return headers


def _github_path(url):
    return re.sub(r'^https?://github\.com/[^/]+/[^/]+/(?:blob|raw)/[^/]+/', '', url)


def diff_for(source, revision, fetcher=fetch):
    """A bounded, reviewable difference for a changed source.

    Only GitHub-tracked sources can be diffed: the commit API returns the files and patches.
    Web pages are not stored, so their change is reported as a revision change without
    pretending to know what changed.
    """
    kind = source.get('type')
    if kind not in ('github-repo', 'github-file'):
        return {'available': False,
                'reason': 'page content is not stored, so only the revision can be compared'}
    owner, repo = github_parts(source.get('url', ''))
    if not owner:
        return {'available': False, 'reason': 'not a GitHub URL'}
    try:
        url = f'https://api.github.com/repos/{owner}/{repo}/commits/{revision}'
        # Commit payloads carry every file's patch and are often larger than the normal cap.
        if fetcher is fetch:
            _status, _headers, body = fetch(url, _api_headers(), limit=1_048_576)
        else:
            _status, _headers, body = fetcher(url, _api_headers())
        commit = json.loads(body or b'{}')
    except Exception as exc:  # noqa: BLE001 - a missing diff is not a failure
        return {'available': False, 'reason': f'could not read the commit: {exc}'}

    files = commit.get('files') or []
    if kind == 'github-file':
        path = _github_path(source.get('url', ''))
        files = [item for item in files if item.get('filename') == path] or files[:1]
    total = len(files)
    if not files:
        return {'available': False, 'reason': 'the commit reports no changed files'}
    parts, remaining = [], DIFF_MAX_CHARS
    for item in files[:DIFF_MAX_FILES]:
        patch = item.get('patch') or '(no textual patch: binary or too large)'
        piece = (f"--- {item.get('filename')} "
                 f"(+{item.get('additions', 0)} -{item.get('deletions', 0)})\n{patch}")
        if len(piece) > remaining:
            piece = piece[:remaining] + '\n… truncated'
        remaining -= len(piece)
        parts.append(piece)
        if remaining <= 0:
            break
    return {'available': True, 'files': total,
            'summary': f'{total} file(s) changed', 'text': '\n\n'.join(parts)}


def check(root, fetcher=fetch, dry_run=False, diffs=True):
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
            failed = dict(known.get(entry['id'], {}))
            failed.update({'last_error': str(exc), 'last_error_at': stamp})
            known[entry['id']] = failed
            continue
        report['checked'] += 1
        previous = known.get(entry['id'], {})
        entry_state = dict(previous)
        entry_state.pop('last_error', None)
        entry_state.pop('last_error_at', None)
        entry_state.update({'detected': revision, 'detected_at': stamp, 'detail': detail})
        changed_now = False
        if not previous:
            report['new'].append((entry['id'], revision))
        elif previous.get('detected') != revision:
            report['changed'].append((entry['id'], previous.get('detected'), revision))
            changed_now = True
        elif previous.get('reviewed') != revision:
            report['changed'].append((entry['id'], previous.get('reviewed', 'never reviewed'),
                                      revision))
            changed_now = True
        else:
            report['unchanged'].append(entry['id'])
        if changed_now and diffs:
            report.setdefault('diffs', {})[entry['id']] = diff_for(
                entry, revision, fetcher)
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


def source_change_gaps(root, rows):
    """Review opportunities that connect tracked sources to public records.

    Returns None when no enabled source is tracked, so a node without source monitoring does
    not show coverage gaps. A changed tracked source is a review task; a record with no
    tracked source cannot produce one. Neither is a judgement about the record.
    """
    entries = [entry for entry in load_registry(root) if entry.get('enabled', True)]
    tracked_ids = {entry['id'] for entry in entries if entry.get('id')}
    if not tracked_ids:
        return None
    state = load_state(root).get('sources', {})

    url_sources = {}
    for entry in entries:
        url_id = source_id(entry.get('url'))
        if url_id and entry.get('id'):
            url_sources.setdefault(url_id, set()).add(entry['id'])

    record_sources = {}
    for record in rows:
        found = set()
        for source in record.get('sources') or []:
            url = source.get('url') if isinstance(source, dict) else None
            source_url_id = source_id(url) if url and safe_url(url) else None
            found |= url_sources.get(source_url_id, set())
        for source_key, entry in state.items():
            if source_key not in tracked_ids:
                continue
            affects = entry.get('affects') or []
            if isinstance(affects, list) and record['id'] in affects:
                found.add(source_key)
        record_sources[record['id']] = found

    changed = []
    for source_key, entry in sorted(state.items()):
        if source_key not in tracked_ids:
            continue
        detected = entry.get('detected')
        if not detected or entry.get('reviewed') == detected:
            continue
        changed.append({
            'id': source_key,
            'detail': entry.get('detail', ''),
            'detected_at': entry.get('detected_at', ''),
            'reviewed_at': entry.get('reviewed_at', ''),
            'records': sorted(record_id for record_id, ids in record_sources.items()
                              if source_key in ids),
        })

    without = [record['id'] for record in rows if not record_sources[record['id']]]
    return {
        'tracked': len(tracked_ids),
        'changed': changed,
        'records_without_tracked_source': without,
    }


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
        diff = (report.get('diffs') or {}).get(source_id)
        if diff:
            if diff.get('available'):
                lines.append(f"    {diff['summary']}")
                for line in diff['text'].splitlines():
                    lines.append(f'      {line}')
            else:
                lines.append(f"    no diff: {diff['reason']}")
    for source_id, revision in report['new']:
        lines.append(f"  new      {source_id}: {str(revision)[:12]}" + affected(source_id))
    for source_id, message in report['errors']:
        lines.append(f"  error    {source_id}: {message}")
    if report['changed'] or report['new']:
        lines.append('Review a source with: python3 scripts/oln.py review-source <id>')
    return '\n'.join(lines)
