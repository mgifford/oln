"""Peer bundles: export, import and unsubscribe.

Federation here is a file exchange between independently governed nodes, not a network. A
bundle is a directory with:

    federation.json   manifest: who exported it, what it contains, a hash of the records
    resources.json    approved public records, with provenance where they came from a peer

Import is a proposal, not a merge: received records land as `pending` public records with an
`origin` block, and go through the same review gate as anything else. The originating node's
text is never edited here; this node's readings go in `annotations`.

Nothing is trusted because it is in a bundle: the manifest version, the records hash, every
record's schema, blocked domains and contact rules all apply before a file is written.
"""
import hashlib, json, re
from pathlib import Path

from .model import (banned_host, contact_hits, iter_records, record_file, safe_url,
                    source_id, today, write_record)
from .validate import validate_record

MANIFEST_VERSION = 2
MANIFEST_NAME = 'federation.json'
RESOURCES_NAME = 'resources.json'
EXPORT_FIELDS = ('id', 'type', 'title', 'summary', 'notes', 'topics', 'relationship',
                 'next_steps', 'review_status', 'language', 'licence', 'captured_at',
                 'updated_at', 'related', 'event', 'verification', 'verification_note',
                 'question_status', 'learning', 'assisted_by', 'ai_processing',
                 'redistribution', 'outcome', 'context', 'community', 'maintainer',
                 'hypothesis', 'method', 'expected', 'observed', 'limitations', 'result',
                 'question', 'upstream', 'relations', 'research_round', 'supersedes',
                 'claims')


def bundle_records(root):
    """Approved public records in their exported shape."""
    from .build import records
    return records(root, preview=False, audience='public')


def _sha256(payload):
    return hashlib.sha256(payload).hexdigest()


def export_bundle(root, out_dir):
    """Write a bundle for peers. Returns the manifest."""
    from .model import load
    root, out_dir = Path(root), Path(out_dir)
    cfg = load(root / 'config/node.json')
    # One hop only: this node's own annotations travel, other nodes' readings do not.
    rows = [{key: value for key, value in row.items() if key != 'readings'}
            for row in bundle_records(root)]
    payload = json.dumps(rows, indent=2, ensure_ascii=False, sort_keys=True).encode('utf-8')
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / RESOURCES_NAME).write_bytes(payload + b'\n')
    from .build import source_catalogue
    catalogue = source_catalogue(rows)
    (out_dir / 'sources.json').write_text(
        json.dumps({'schema_version': 1, 'sources': catalogue},
                   indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    manifest = {
        'schema_version': MANIFEST_VERSION,
        'id': cfg['id'],
        'name': cfg['name'],
        'description': cfg.get('description', ''),
        'url': cfg.get('base_url', ''),
        'repository': cfg.get('repository', ''),
        'exported_at': today(),
        'licence': cfg.get('software_licence', cfg.get('licence', 'unknown')),
        'software_licence': cfg.get('software_licence', 'unknown'),
        'content_licence': cfg.get('content_licence', 'unknown'),
        'sharing': {'scopes': ['public'], 'annotations': 'local', 'redistribution': 'links'},
        'resources': RESOURCES_NAME,
        'sources': 'sources.json',
        'source_count': len(catalogue),
        'resources_sha256': _sha256(payload),
        'record_count': len(rows),
    }
    (out_dir / MANIFEST_NAME).write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return manifest


def read_bundle(directory):
    """Return (manifest, records, errors). Never raises for bad input."""
    directory = Path(directory)
    errors = []
    manifest_path = directory / MANIFEST_NAME
    resources_path = directory / RESOURCES_NAME
    if not manifest_path.exists() or not resources_path.exists():
        return None, [], [f'{directory} does not contain {MANIFEST_NAME} and {RESOURCES_NAME}']
    try:
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    except ValueError as exc:
        return None, [], [f'manifest is not valid JSON: {exc}']
    if manifest.get('schema_version') != MANIFEST_VERSION:
        errors.append(f'unsupported manifest version {manifest.get("schema_version")!r}; '
                      f'this node reads version {MANIFEST_VERSION}')
    raw = resources_path.read_text(encoding='utf-8')
    # The site builder hashes the final LF. The v2 CLI exporter appends it after hashing.
    payload = raw if manifest.get('snapshot_id') else raw.rstrip('\n')
    if manifest.get('resources_sha256') and _sha256(payload.encode('utf-8')) != manifest['resources_sha256']:
        errors.append('resources.json does not match the hash in the manifest')
    try:
        records = json.loads(raw)
    except ValueError as exc:
        return manifest, [], errors + [f'resources are not valid JSON: {exc}']
    if not isinstance(records, list):
        return manifest, [], errors + ['resources.json must contain a list']
    return manifest, records, errors


def _peer_record(record, manifest, local_node):
    """Convert a received record into a pending local record with provenance."""
    origin = {
        'node': manifest.get('id', 'unknown'),
        'record': record.get('id', ''),
        'revision': _sha256(json.dumps(record, sort_keys=True, ensure_ascii=False)
                            .encode('utf-8'))[:16],
        'imported_at': today(),
        'review_status': record.get('review_status', ''),
        'needs_review': record.get('needs_review') is True,
        'verification': record.get('verification', 'unverified'),
    }
    # The repository becomes a link on this node's pages, so only an http(s) URL is kept.
    if safe_url(manifest.get('repository')):
        origin['repository'] = manifest['repository']
    origin['manifest_version'] = manifest.get('schema_version', 0)
    local = {'id': record['id'], 'type': record.get('type', 'resource'),
             'title': record.get('title', ''), 'summary': record.get('summary', ''),
             'visibility': 'public', 'review_status': 'pending',
             'captured_at': record.get('captured_at') or today(),
             'sources': [], 'evidence': [], 'origin': origin}
    for key in EXPORT_FIELDS:
        if key in record and key not in ('id', 'origin', 'annotations', 'review_status'):
            local[key] = record[key]
    # Evidence is only accepted with its provenance intact and must be public and reviewed.
    local['evidence'] = [item for item in record.get('evidence', [])
                         if isinstance(item, dict)
                         and item.get('visibility') == 'public'
                         and item.get('review_status') == 'approved']
    local['sources'] = [source for source in record.get('sources', [])
                        if isinstance(source, dict) and safe_url(source.get('url'))]
    peer_annotations = [item for item in (record.get('annotations') or [])
                        if isinstance(item, dict) and isinstance(item.get('body'), str)
                        and item['body'].strip()]
    local['readings'] = [{
        'id': item.get('id') or f"{manifest.get('id', 'peer')}-{index}",
        'node': manifest.get('id', 'unknown'),
        'body': item['body'],
        'by': item.get('by', ''),
        'at': item.get('at') or today(),
        'on_revision': item.get('on_revision', ''),
        'imported_at': today(),
    } for index, item in enumerate(peer_annotations, 1)]
    local['annotations'] = []
    local['visibility'] = 'public'
    local['review_status'] = 'pending'
    return local


def import_bundle(root, directory, records=None, dry_run=False):
    """Import a peer bundle as pending records. Returns a report."""
    from .model import load
    root = Path(root)
    local_node = load(root / 'config/node.json').get('id', '')
    manifest, received, errors = read_bundle(directory)
    report = {'peer': (manifest or {}).get('id', ''), 'imported': [], 'skipped': [],
              'changed': [], 'rejected': [], 'errors': errors, 'dry_run': dry_run}
    if errors:
        return report
    if manifest and manifest.get('id') == local_node:
        report['errors'].append('this bundle was exported by this node')
        return report

    local_sources = {}
    for _path, existing_record, _error in iter_records(root):
        if not isinstance(existing_record, dict):
            continue
        for source in existing_record.get('sources') or []:
            if isinstance(source, dict) and safe_url(source.get('url')):
                local_sources.setdefault(source_id(source['url']),
                                         existing_record.get('id', ''))

    report['shared_sources'] = []
    wanted = set(records or [])
    for record in received:
        rid = record.get('id') if isinstance(record, dict) else None
        if not isinstance(record, dict) or not rid:
            report['rejected'].append(('?', 'record has no id'))
            continue
        if wanted and rid not in wanted:
            continue
        if record.get('visibility', 'public') != 'public':
            report['rejected'].append((rid, 'not a public record'))
            continue
        local = _peer_record(record, manifest, local_node)
        problems, _warnings = validate_record(local)
        if problems:
            report['rejected'].append((rid, '; '.join(problems)))
            continue
        if any(banned_host(source['url']) for source in local['sources']):
            report['rejected'].append((rid, 'blocked domain in sources'))
            continue
        text = ' '.join(str(local.get(key, '')) for key in ('title', 'summary', 'notes'))
        if contact_hits(text):
            report['rejected'].append((rid, 'contact details in public text'))
            continue

        existing = record_file(root, rid)
        if existing:
            current = json.loads(existing.read_text(encoding='utf-8'))
            origin = current.get('origin') or {}
            if origin.get('node') == local['origin']['node'] \
                    and origin.get('revision') == local['origin']['revision']:
                report['skipped'].append((rid, 'already imported at this revision'))
            elif origin.get('node'):
                peer_revision = local['origin']['revision']
                report['changed'].append({
                    'id': rid, 'node': origin['node'],
                    'local_revision': origin.get('revision', ''),
                    'peer_revision': peer_revision,
                })
                report['skipped'].append(
                    (rid, f'already imported from {origin["node"]}; peer revision '
                           f'{peer_revision} differs from local '
                           f'{origin.get("revision", "")}, review manually'))
                if not dry_run:
                    changed_origin = dict(origin)
                    changed_origin['available_revision'] = peer_revision
                    changed_origin['available_at'] = today()
                    if current.get('review_status') == 'approved':
                        from .updates import stage
                        stage(root, rid, set_fields={'origin': changed_origin},
                              origin='federation: peer revision available')
                    else:
                        current['origin'] = changed_origin
                        write_record(root / 'knowledge' / f'{rid}.json', current)
            else:
                report['skipped'].append((rid, 'a local record already uses this id'))
            continue

        for source in local['sources']:
            sid = source_id(source['url'])
            owner = local_sources.get(sid)
            if owner and owner != rid:
                report['shared_sources'].append((source['url'], owner, rid))
        if not dry_run:
            write_record(root / 'knowledge' / f'{rid}.json', local)
        report['imported'].append(rid)
    return report


def remove_peer(root, peer_id, dry_run=False):
    """Delete records imported from one peer. Returns the ids removed."""
    root = Path(root)
    removed = []
    for path in sorted((root / 'knowledge').glob('*.json')):
        try:
            record = json.loads(path.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if (record.get('origin') or {}).get('node') != peer_id:
            continue
        removed.append(record.get('id'))
        if not dry_run:
            path.unlink()
    return removed


def report_text(report):
    lines = [f"Peer: {report['peer'] or '(unknown)'}"]
    lines.append(f"Imported: {len(report['imported'])}" +
                 (' (dry run)' if report['dry_run'] else ''))
    for rid in report['imported']:
        lines.append(f'  + {rid} (pending, provenance recorded)')
    if report['skipped']:
        lines.append(f'Skipped: {len(report["skipped"])}')
        for rid, why in report['skipped']:
            lines.append(f'  = {rid}: {why}')
    if report.get('shared_sources'):
        lines.append(f"Sources already cited here: {len(report['shared_sources'])}")
        for url, owner, imported in report['shared_sources'][:5]:
            lines.append(f'  ~ {url} (also cited by {owner})')
    if report.get('changed'):
        lines.append(f"Changed peer revisions: {len(report['changed'])}")
        for item in report['changed']:
            lines.append(f"  ~ {item['id']}: {item['node']} "
                         f"{item['local_revision']} -> {item['peer_revision']} "
                         '(left unchanged; review required)')
    if report['rejected']:
        lines.append(f'Rejected: {len(report["rejected"])}')
        for rid, why in report['rejected']:
            lines.append(f'  ! {rid}: {why}')
    for error in report['errors']:
        lines.append(f'error: {error}')
    if report['imported'] and not report['dry_run']:
        lines.append('Imported records are pending: review them and add your own annotations.')
    return '\n'.join(lines)
