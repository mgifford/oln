"""Reviewable updates to already-published records.

An approved record is public. Changing it must not take the published version offline, and
must not let an automated import publish new material under an earlier approval. So an
update is staged in its own file:

    knowledge/updates/<record-id>.json

It holds the base content hash, the proposed additions and changes, and its own status. It is
never read by the build, never exported, and never rendered. Applying it is an explicit
reviewer decision that re-checks the base hash first.

If the record changed after the update was staged, the update is marked `stale` and nothing
is applied: it no longer describes the version it was prepared against.
"""
import copy, hashlib, json, os
from pathlib import Path

from .model import record_file, today
from .validate import validate_record

UPDATES_DIR = 'knowledge/updates'
STATUSES = ('pending', 'stale', 'applied', 'rejected')

# Fields an update may propose. Review metadata is never staged.
#
# This list is also the input to content_hash(), so adding a field here changes every
# record's base hash and makes every already-staged update look stale. Re-baseline the
# outstanding updates in the same commit; `python3 scripts/oln.py updates` shows which
# ones no longer match.
CONTENT_FIELDS = ('type', 'title', 'summary', 'notes', 'topics', 'sources', 'media',
                  'event', 'relationship', 'next_steps', 'related', 'licence',
                  'collections',
                  'language', 'context', 'outcome', 'community', 'maintainer',
                  # Claim review and evidence revalidation are content changes: they must be
                  # reviewable on the staged-update path, never applied to a published record
                  # by an automated import.
                  'claims', 'evidence', 'verification', 'verification_note')


def content_hash(record):
    payload = {key: record.get(key) for key in CONTENT_FIELDS}
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()


def updates_dir(root):
    return Path(root) / UPDATES_DIR


def update_path(root, record_id):
    return updates_dir(root) / f'{record_id}.json'


def load_update(root, record_id):
    path = update_path(root, record_id)
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding='utf-8'))


def load_updates(root):
    directory = updates_dir(root)
    if not directory.exists():
        return []
    updates = []
    for path in sorted(directory.glob('*.json')):
        try:
            update = json.loads(path.read_text(encoding='utf-8'))
        except ValueError:
            continue
        update['path'] = path
        updates.append(update)
    return updates


def pending_updates(root):
    return [u for u in load_updates(root) if u.get('status') in ('pending', 'stale')]


def _write_json(path, payload):
    """Write atomically: a failed write must not leave a half-written file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n',
                         encoding='utf-8')
    os.replace(temporary, path)


def _archive_update(root, update):
    """Keep a finished update's wording before a new staging replaces its file.

    `load_updates()` and the validator read only `knowledge/updates/*.json`, so the archive
    subdirectory is history, not a queue.
    """
    record_id = update.get('record_id') or 'unknown'
    stamp = update.get('applied_at') or update.get('updated_at') or today()
    status = update.get('status') or 'replaced'
    directory = updates_dir(root) / 'applied'
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f'{record_id}-{stamp}-{status}.json'
    count = 1
    while path.exists():
        count += 1
        path = directory / f'{record_id}-{stamp}-{status}-{count}.json'
    _write_json(path, update)
    return path


def _merge_sources(existing, additions):
    known = {source.get('url') for source in existing}
    merged = list(existing)
    for source in additions:
        if source.get('url') and source['url'] not in known:
            merged.append(dict(source))
            known.add(source['url'])
    return merged


def stage(root, record_id, add_sources=(), set_fields=None, set_sources=(), origin=''):
    """Stage an update for an approved record. Returns the update dict.

    Staging is idempotent: staging the same change twice merges rather than duplicating, and
    the original base hash is kept so the update stays pinned to the version it described.
    A finished update (applied or rejected) is archived under `knowledge/updates/applied/`
    before a new one replaces its file, so the staged wording is not lost.
    """
    record_path = record_file(root, record_id)
    if record_path is None:
        raise ValueError(f'no record {record_id!r} to update')
    record = json.loads(record_path.read_text(encoding='utf-8'))
    if record.get('review_status') != 'approved':
        raise ValueError(f'{record_id!r} is {record.get("review_status")}, not approved; '
                         f'updates are only staged for published records')

    existing = load_update(root, record_id)
    if existing and existing.get('status') == 'pending':
        update = existing
    else:
        if existing:
            _archive_update(root, existing)
        update = {
            'record_id': record_id,
            'status': 'pending',
            'base': content_hash(record),
            'base_status': record.get('review_status'),
            'created_at': today(),
            'origin': origin,
            'add_sources': [],
            'set_sources': [],
            'set_fields': {},
        }

    update['add_sources'] = _merge_sources(
        _merge_sources(update.get('add_sources', []), record.get('sources') or []),
        list(add_sources))
    # Drop anything that is already in the record: it is not an addition.
    recorded = {source.get('url') for source in record.get('sources') or []}
    update['add_sources'] = [s for s in update['add_sources']
                             if s.get('url') and s['url'] not in recorded]

    by_url = {source.get('url'): source for source in update.get('set_sources', [])}
    for source in set_sources:
        if not source.get('url'):
            continue
        by_url[source['url']] = {**by_url.get(source['url'], {}), **source}
    update['set_sources'] = list(by_url.values())

    update.setdefault('set_fields', {}).update(set_fields or {})
    if origin and not update.get('origin'):
        update['origin'] = origin
    update['updated_at'] = today()
    _write_json(update_path(root, record_id), update)
    return update


def describe(update, record=None):
    """Human summary of what the update proposes."""
    parts = []
    for source in update.get('add_sources', []):
        label = source.get('title') or source.get('url')
        parts.append(f'add source: {label}')
    for source in update.get('set_sources', []):
        parts.append(f'revise source: {source.get("url")}')
    for key, value in (update.get('set_fields') or {}).items():
        old = (record or {}).get(key)
        if value is None:
            parts.append(f'remove {key}')
        elif isinstance(value, list):
            parts.append(f'set {key} ({len(value)} item(s))')
        elif old is None:
            parts.append(f'set {key}')
        else:
            parts.append(f'change {key}: {str(old)[:60]!r} -> {str(value)[:60]!r}')
    return parts


def apply_update(root, record_id, reviewer='', note='', review_class=''):
    """Apply a staged update to the approved record. Returns (summary, errors)."""
    update = load_update(root, record_id)
    if not update:
        return None, [f'no staged update for {record_id!r}']
    if update.get('status') != 'pending':
        return None, [f'the update for {record_id!r} is {update.get("status")}']
    path = record_file(root, record_id)
    if path is None:
        return None, [f'the record {record_id!r} no longer exists']
    record = json.loads(path.read_text(encoding='utf-8'))
    if content_hash(record) != update.get('base'):
        update['status'] = 'stale'
        update['stale_at'] = today()
        _write_json(update_path(root, record_id), update)
        return None, [f'{record_id!r} changed after this update was staged; '
                      f'the update is now stale and needs re-staging']

    summary = describe(update, record)
    proposed = copy.deepcopy(record)
    proposed['sources'] = _merge_sources(record.get('sources') or [],
                                         update.get('add_sources') or [])
    for change in update.get('set_sources') or []:
        for source in proposed['sources']:
            if source.get('url') == change.get('url'):
                for key, value in change.items():
                    if key == 'url':
                        continue
                    if value is None:
                        source.pop(key, None)
                    else:
                        source[key] = value
    for key, value in (update.get('set_fields') or {}).items():
        if value is None:
            proposed.pop(key, None)
        else:
            proposed[key] = value

    errors, _warnings = validate_record(proposed)
    if errors:
        return None, [f'the proposed record would be invalid: {e}' for e in errors]

    proposed['review_status'] = 'approved'
    proposed['updated_at'] = today()
    entry = {'status': 'approved', 'at': today(),
             'by': reviewer or 'unknown', 'note': note or 'Applied a staged update',
             'change': 'update'}
    if review_class:
        entry['class'] = review_class
    proposed.setdefault('review_history', []).append(entry)
    _write_json(path, proposed)

    update['status'] = 'applied'
    update['applied_at'] = today()
    update['applied_by'] = reviewer or 'unknown'
    _write_json(update_path(root, record_id), update)
    return summary, []


def reject_update(root, record_id, reviewer='', note=''):
    update = load_update(root, record_id)
    if not update:
        raise ValueError(f'no staged update for {record_id!r}')
    update['status'] = 'rejected'
    update['rejected_at'] = today()
    update['rejected_by'] = reviewer or 'unknown'
    if note:
        update['note'] = note
    _write_json(update_path(root, record_id), update)
    return update
