"""Local drafts: detailed private notes that are condensed into public records.

The detailed note is canonical and stays local (gitignored). A public record is a
*reduction* of it: promotion never copies the body, it requires the author to write
`public_summary`. The link runs one way, from the local draft to the public record, so a
public file never points at a private path.

Draft format is deliberately plain text, so it is fast to type at a conference:

    # Session title

    id: session-title
    type: lesson
    captured_at: 2026-11-29
    topics: health, accessibility
    source: https://example.org/talk
    public_summary: One or two sentences safe to publish.

    ## Context
    ...
    ## Learnings
    ...
"""
import hashlib, json, re
from pathlib import Path

from .model import (ID_RE, banned_host, contact_hits, record_file, safe_url, slug,
                    today, write_record, PERMISSIONS)

KEY_RE = re.compile(r'^(?P<key>[a-z_][a-z_0-9]*):\s*(?P<value>.*)$')
FRONT_KEYS = ('id', 'type', 'captured_at', 'outcome', 'relationship', 'public_summary',
              'public_title', 'public_id', 'public_context',
              'topics', 'event', 'series', 'source_revision', 'assisted_by',
              'ai_processing', 'redistribution', 'licence', 'limitations',
              'hypothesis', 'method', 'expected', 'observed', 'result', 'question',
              'handoff', 'handoff_sha256')
PUBLIC_SECTION = 'Public notes'
SKELETON = """## Context

## Learnings

## Evidence

## Open questions
"""


def draft_dir(root, cfg=None):
    root = Path(root)
    if cfg and cfg.get('drafts_dir'):
        return root / cfg['drafts_dir']
    return root / 'local' / 'drafts'


def draft_file(root, draft_id, cfg=None):
    return draft_dir(root, cfg) / f'{draft_id}.md'


def parse_draft(text):
    title, meta, body, in_body = '', {'sources': [], 'topics': []}, [], False
    for line in text.replace('\r\n', '\n').split('\n'):
        if line.startswith('## '):
            in_body = True
        if in_body:
            body.append(line)
            continue
        if line.startswith('# ') and not title:
            title = line[2:].strip()
            continue
        match = KEY_RE.match(line)
        if match:
            key, value = match.group('key'), match.group('value').strip()
            if key == 'source' and value:
                meta['sources'].append(value)
            elif key == 'topics':
                meta['topics'] = [t.strip() for t in value.split(',') if t.strip()]
            elif value:
                meta[key] = value
    return {'title': title, 'meta': meta, 'body': '\n'.join(body).strip('\n')}


def render_draft(draft):
    meta, lines = draft['meta'], [f"# {draft['title']}", '']
    for key in FRONT_KEYS:
        if key == 'topics':
            continue
        if meta.get(key):
            lines.append(f'{key}: {meta[key]}')
    if meta.get('topics'):
        lines.append('topics: ' + ', '.join(meta['topics']))
    for source in meta['sources']:
        lines.append('source: ' + source)
    for key in ('published_as', 'published_record', 'published_summary'):
        if meta.get(key):
            lines.append(f'{key}: {meta[key]}')
    lines += ['', draft['body'] or '', '']
    return '\n'.join(lines)


def read_draft(root, draft_id, cfg=None):
    path = draft_file(root, draft_id, cfg)
    if not path.exists():
        raise FileNotFoundError(f'no draft named {draft_id!r} in {path.parent}')
    parsed = parse_draft(path.read_text(encoding='utf-8'))
    parsed['id'] = parsed['meta'].get('id') or path.stem
    return parsed


def list_drafts(root, cfg=None):
    directory = draft_dir(root, cfg)
    if not directory.exists():
        return []
    drafts = []
    for path in sorted(directory.glob('*.md')):
        parsed = parse_draft(path.read_text(encoding='utf-8'))
        parsed['id'] = parsed['meta'].get('id') or path.stem
        parsed['path'] = path
        drafts.append(parsed)
    return drafts


def create_draft(root, title, sources=(), topics=(), public_summary='',
                 kind='lesson', cfg=None, event=''):
    directory = draft_dir(root, cfg)
    directory.mkdir(parents=True, exist_ok=True)
    existing = {d['id'] for d in list_drafts(root, cfg)}
    base, candidate, n = slug(title), slug(title), 2
    while candidate in existing:
        candidate = f'{base}-{n}'
        n += 1
    draft = {'title': title or 'Untitled', 'body': SKELETON,
             'meta': {'id': candidate, 'type': kind, 'captured_at': today(),
                      'topics': list(topics), 'sources': list(sources)}}
    if public_summary:
        draft['meta']['public_summary'] = public_summary
    if event:
        draft['meta']['event'] = event
    path = directory / f'{candidate}.md'
    path.write_text(render_draft(draft), encoding='utf-8')
    return candidate, path


def public_section(body, name=PUBLIC_SECTION):
    """Return one named '## section' from the draft body, or ''.

    Only this section is ever copied to a public record. Everything else in the body
    stays local, which is what keeps the detailed note and the public record from
    duplicating each other.
    """
    captured, keep = [], False
    for line in (body or '').split('\n'):
        if line.startswith('## '):
            keep = line[3:].strip().lower() == name.lower()
            continue
        if keep:
            captured.append(line)
    return '\n'.join(captured).strip()


def public_shape(record):
    """The part of a public record a draft is responsible for."""
    return {key: record.get(key) for key in
            ('title', 'summary', 'notes', 'topics', 'sources', 'relationship')}


def _hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False)
                          .encode('utf-8')).hexdigest()


def _parse_assisted_by(value):
    """Turn the draft's JSON/YAML-like string into a validated assisted_by list."""
    if value in (None, ''):
        return None, []
    if isinstance(value, dict):
        items = [value]
    elif isinstance(value, list):
        items = value
    elif isinstance(value, str):
        try:
            decoded = json.loads(value)
        except ValueError:
            return None, ['assisted_by must be a JSON object or list of objects']
        items = [decoded] if isinstance(decoded, dict) else decoded
        if not isinstance(items, list):
            return None, ['assisted_by must be a JSON object or list of objects']
    else:
        return None, ['assisted_by must be a JSON object or list of objects']
    errors, cleaned = [], []
    for index, item in enumerate(items, 1):
        if not isinstance(item, dict):
            errors.append(f'assisted_by[{index}] must be an object')
            continue
        tool = item.get('tool')
        if not isinstance(tool, str) or not tool.strip():
            errors.append(f'assisted_by[{index}].tool is required')
            continue
        cleaned.append({key: item[key] for key in ('tool', 'model', 'role', 'at')
                        if isinstance(item.get(key), str) and item[key].strip()})
    return cleaned or None, errors


def promote(root, draft_id, cfg=None):
    """Condense a draft into a pending public record. Returns (record_id, errors)."""
    draft = read_draft(root, draft_id, cfg)
    meta = draft['meta']
    errors = []
    linked = bool(meta.get('handoff') or meta.get('handoff_sha256'))
    title = meta.get('public_title') or draft['title']
    if linked and not meta.get('public_title'):
        errors.append('set public_title above ## Context to keep the handoff heading private')
    if meta.get('series') and not ID_RE.fullmatch(meta['series']):
        errors.append('series must match [a-z0-9][a-z0-9-]*')
    if not draft['title'].strip():
        errors.append('draft has no title')
    summary = (meta.get('public_summary') or '').strip()
    if not summary:
        errors.append('draft has no public_summary; write the sentence(s) that are safe to publish')
    sources = [s for s in meta['sources'] if safe_url(s)]
    if not sources:
        errors.append('draft has no absolute http(s) source URL')
    banned = [url for url in sources if banned_host(url)]
    if banned:
        errors.append('these domains are not linked from this node: ' + ', '.join(banned))
    if meta.get('published_as'):
        errors.append(f'already promoted as {meta["published_as"]!r}')
    public_bits = ' '.join((title, summary, meta.get('public_context', ''),
                            public_section(draft['body'])))
    if contact_hits(public_bits):
        errors.append('the public text looks like it contains an email address or phone '
                      'number; remove contact details before promoting')
    if meta.get('public_notes'):
        errors.append('use a "## Public notes" section in the draft instead of a '
                      'public_notes field, so the text is kept')
    for blocked in ('review_status', 'visibility'):
        if meta.get(blocked):
            errors.append(f'{blocked} is not a draft field; promotion always creates a '
                          'pending public record and a person approves it')
    assisted_by, assisted_errors = _parse_assisted_by(meta.get('assisted_by'))
    errors.extend(assisted_errors)
    for field in ('ai_processing', 'redistribution'):
        if meta.get(field) and meta[field] not in PERMISSIONS:
            errors.append(f'{field} must be one of {", ".join(PERMISSIONS)}')
    source_revision = (meta.get('source_revision') or '').strip()
    source_entries = [
        {'url': url, **({'revision': source_revision} if source_revision else {})}
        for url in sources]
    extra_fields = {field: meta[field] for field in (
        'licence', 'limitations', 'hypothesis', 'method', 'expected', 'observed',
        'result', 'question', 'ai_processing', 'redistribution') if meta.get(field)}
    record_id = meta.get('public_id') or (slug(title) if linked else meta.get('id') or slug(title))
    if not ID_RE.fullmatch(record_id):
        errors.append(f'{record_id!r} is not a valid record id')
    existing_path = record_file(root, record_id)
    existing = None
    if existing_path is not None:
        existing = json.loads(existing_path.read_text(encoding='utf-8'))
        if existing.get('review_status') != 'approved':
            errors.append(f'a record with id {record_id!r} already exists and is '
                          f'{existing.get("review_status")}; edit it directly instead')
    if errors:
        return None, errors

    if existing:
        # A published record is never rewritten by a draft: stage a reviewable update.
        from . import updates as update_store
        fields = {'title': title, 'summary': summary}
        if meta.get('public_context'):
            fields['context'] = meta['public_context']
        if meta.get('topics'):
            fields['topics'] = meta['topics']
        if meta.get('event'):
            fields['event'] = meta['event']
        if meta.get('series'):
            fields['series'] = meta['series']
        if meta.get('relationship'):
            fields['relationship'] = meta['relationship']
        fields.update(extra_fields)
        if assisted_by:
            fields['assisted_by'] = assisted_by
        notes_body = public_section(draft['body'])
        if notes_body:
            fields['notes'] = notes_body
        recorded = {source.get('url') for source in existing.get('sources') or []}
        add_sources = [entry for entry in source_entries if entry['url'] not in recorded]
        update_store.stage(root, record_id, add_sources=add_sources, set_fields=fields,
                           origin='handoff draft' if linked else f'draft: {draft_id}')
        meta['published_as'] = record_id
        draft_file(root, draft_id, cfg).write_text(render_draft(draft), encoding='utf-8')
        return record_id, []

    record = {
        'id': record_id,
        'type': meta.get('type', 'lesson'),
        'title': title,
        'summary': summary,
        'topics': meta['topics'],
        'visibility': 'public',
        'review_status': 'pending',
        'captured_at': meta.get('captured_at') or today(),
        'sources': source_entries,
        'evidence': [],
    }
    if meta.get('public_context'):
        record['context'] = meta['public_context']
    if meta.get('relationship'):
        record['relationship'] = meta['relationship']
    notes = public_section(draft['body'])
    if notes:
        record['notes'] = notes
    if meta.get('event'):
        record['event'] = meta['event']
    if meta.get('series'):
        record['series'] = meta['series']
    if meta.get('outcome'):
        record['outcome'] = meta['outcome']
    record.update(extra_fields)
    if assisted_by:
        record['assisted_by'] = assisted_by

    path = Path(root) / 'knowledge' / f'{record_id}.json'
    write_record(path, record)

    meta['published_as'] = record_id
    meta['published_record'] = _hash(public_shape(record))
    meta['published_summary'] = _hash(summary)
    draft_file(root, draft_id, cfg).write_text(render_draft(draft), encoding='utf-8')
    return record_id, []


def drift(root, cfg=None):
    """Report drafts and public records that have diverged since promotion."""
    findings = []
    for draft in list_drafts(root, cfg):
        record_id = draft['meta'].get('published_as')
        if not record_id:
            continue
        path = Path(root) / 'knowledge' / f'{record_id}.json'
        if not path.exists():
            findings.append((draft['id'], f'promoted record {record_id!r} no longer exists'))
            continue
        record = json.loads(path.read_text(encoding='utf-8'))
        if _hash(public_shape(record)) != draft['meta'].get('published_record'):
            findings.append((draft['id'], f'public record {record_id!r} changed after promotion'))
        if _hash((draft['meta'].get('public_summary') or '').strip()) != draft['meta'].get('published_summary'):
            findings.append((draft['id'], 'draft public_summary changed; re-promote to publish it'))
    return findings
