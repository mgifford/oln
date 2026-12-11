"""Selective import from a Research Archive Template installation.

The adapter reads the archive's public JSONL files, never writes to them, and creates pending
OLN proposals. It does not translate the archive's verification vocabulary into OLN's: the
original status, type and limitations are kept verbatim under `upstream.status`, and every
imported claim is `unreviewed` in OLN until a person reviews it.

Mapping (validated against the upstream schemas at the revision in UPSTREAM_REVISION):

    Research Archive     OLN
    source               resource record (one source URL and position)
    key point            claim plus evidence carrying the exact quotation
    fact                 claim candidate; its point quotations become evidence
    question             question record
    conflict             disagreement record

Only explicitly selected ids are imported. The smallest useful experiment is one source and
one point; importing a whole archive is deliberately not offered.

Attribution: Research Archive Template by Dan Goodwin, MIT licence. See docs/ATTRIBUTION.md.
"""
import hashlib
import json
import re
from pathlib import Path

from .model import ID_RE, record_file, safe_url, slug, today, write_record

UPSTREAM_PROJECT = 'Research Archive Template'
UPSTREAM_URL = 'https://github.com/dcgoodwin2112/research-archive-template'
UPSTREAM_REVISION = '540083ad27bf6714876650100b4e146f596f823e'
UPSTREAM_LICENSE = 'MIT'
UPSTREAM_LICENSE_URL = (f'{UPSTREAM_URL}/blob/{UPSTREAM_REVISION}/LICENSE')
FORMAT = 'research-archive-jsonl'

# The archive's source types describe reliability; they are not OLN evidence categories. This
# map is a proposal for review, not a claim that the two vocabularies mean the same thing.
EVIDENCE_TYPES = {
    'government': 'primary-documentation',
    'academic': 'research',
    'industry': 'practice-guidance',
    'practitioner': 'professional-assessment',
    'press': 'research',
    'reference': 'research',
}
QUESTION_STATUS = {'open': 'open', 'answered': 'answered', 'dropped': 'abandoned'}


def read_jsonl(path):
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            value = json.loads(line)
        except ValueError as exc:
            raise ValueError(f'{path.name}: invalid JSON line: {exc}') from exc
        if isinstance(value, dict):
            rows.append(value)
    return rows


def load_archive(directory):
    data = Path(directory) / 'data'
    if not data.is_dir():
        raise ValueError(f'no data/ directory under {directory}')
    return {name: read_jsonl(data / f'{name}.jsonl') for name in
            ('sources', 'points', 'facts', 'questions', 'conflicts')}


def _by_id(rows):
    return {row.get('id'): row for row in rows if isinstance(row.get('id'), str)}


def _capture(source):
    captures = [item for item in source.get('captures') or [] if isinstance(item, dict)]
    if not captures:
        return {}
    return max(captures, key=lambda item: (item.get('fetched') or '', item.get('sha256') or ''))


def _revision(source):
    capture = _capture(source)
    return capture.get('sha256') or ''


def _source_position(source):
    text = source.get('credibility_note') or source.get('summary') or ''
    return text[:500]


def _status(source):
    return {key: source[key] for key in
            ('verification', 'type', 'date', 'link_only_reason', 'flags', 'themes',
             'checked', 'batch') if key in source}


def _record_id(root, original, prefix):
    base = original if isinstance(original, str) and ID_RE.fullmatch(original) else slug(original)
    if not base:
        base = prefix
    if record_file(root, base) is None:
        return base
    candidate, number = f'{prefix}-{base}', 2
    while record_file(root, candidate) is not None:
        candidate = f'{prefix}-{base}-{number}'
        number += 1
    return candidate


def _upstream(ids, status, content_hash):
    return {
        'project': UPSTREAM_PROJECT,
        'url': UPSTREAM_URL,
        'revision': UPSTREAM_REVISION,
        'license': UPSTREAM_LICENSE,
        'license_url': UPSTREAM_LICENSE_URL,
        'ids': ids,
        'format': FORMAT,
        'content_hash': content_hash,
        'status': status,
    }


def _claim_review(row, label):
    status = row.get('status') or 'unrecorded'
    by = row.get('checked_by') or row.get('extracted_by') or 'Research Archive Template'
    at = row.get('added') or today()
    note = (f'Upstream {label} status recorded as {status!r} by {by}. '
            f'This is preserved terminology, not an OLN review and not a finding.')
    review = {'status': 'unreviewed', 'method': 'other', 'by': by, 'at': at,
              'note': note, 'independent': False}
    return review


def _evidence(row, source, claim_id):
    capture = _capture(source)
    evidence = {
        'url': source.get('url'),
        'type': EVIDENCE_TYPES.get(source.get('type'), 'research'),
        'stance': 'supports',
        'claim': claim_id,
        'summary': row.get('point') or row.get('fact') or '',
        'visibility': 'public',
        'review_status': 'pending',
        'retrieval_status': 'not-checked',
    }
    for key, target in (('quote', 'quote'), ('where', 'locator')):
        if row.get(key):
            evidence[target] = str(row[key])
    if capture.get('sha256'):
        evidence['content_hash'] = capture['sha256']
    if capture.get('fetched'):
        evidence['accessed'] = capture['fetched']
    if source.get('checked'):
        evidence['last_checked'] = source['checked']
    if source.get('date'):
        evidence['revision'] = source['date']
    status = row.get('status')
    limitations = []
    if status:
        limitations.append(f'Upstream status: {status}; not independently reviewed in OLN.')
    if source.get('verification') not in (None, 'verified'):
        limitations.append(f"Upstream source verification: {source.get('verification')}.")
    if limitations:
        evidence['limitations'] = ' '.join(limitations)
    return {key: value for key, value in evidence.items() if value not in (None, '')}


def _source_record(root, source, points, facts, now, all_points=None):
    sid = source['id']
    points = [point for point in points if point.get('source_id') == sid]
    facts = [fact for fact in facts if sid in (fact.get('source_ids') or [])]
    all_points = all_points or points
    rid = _record_id(root, sid, 'ra-source')
    claims, evidence = [], []
    for point in points:
        cid = point['id'] if ID_RE.fullmatch(str(point.get('id', ''))) else slug(point['id'])
        claims.append({'id': cid, 'text': point.get('point', ''),
                       'review': _claim_review(point, 'point')})
        item = _evidence(point, source, cid)
        if safe_url(item.get('url')):
            evidence.append(item)
    for fact in facts:
        cid = f"fact-{fact['id']}" if ID_RE.fullmatch(str(fact.get('id', ''))) else 'fact'
        claim = {'id': cid, 'text': fact.get('fact', ''),
                 'review': _claim_review(fact, 'fact')}
        if fact.get('caveat'):
            claim['review']['limitations'] = fact['caveat']
        claims.append(claim)
        for point_id in fact.get('point_ids') or []:
            point = next((row for row in all_points if row.get('id') == point_id), None)
            if point:
                item = _evidence(point, source, cid)
                item['summary'] = fact.get('fact', '')
                if safe_url(item.get('url')):
                    evidence.append(item)
    record = {
        'id': rid,
        'type': 'resource',
        'title': source.get('title') or sid,
        'summary': (source.get('summary') or source.get('credibility_note')
                    or f'Research Archive source {sid}.')[:1000],
        'topics': [],
        'visibility': 'public',
        'review_status': 'pending',
        'captured_at': now,
        'licence': 'Upstream software is MIT; the source content keeps its own licence.',
        'sources': [{'url': source.get('url'), 'title': source.get('title'),
                     'position': _source_position(source),
                     'revision': source.get('checked') or source.get('date')}],
        'claims': claims,
        'evidence': evidence,
        'notes': (f'Imported from the Research Archive Template at revision '
                  f'{UPSTREAM_REVISION[:12]} by an explicit selection. The upstream record is '
                  f'unchanged. Upstream verification is preserved, not translated.'),
        'upstream': _upstream({'sources': [sid], 'points': [p['id'] for p in points],
                               'facts': [f['id'] for f in facts]},
                              _status(source), ''),
    }
    return record


def _question_record(root, question, sources_by_id, now):
    rid = _record_id(root, question['id'], 'ra-question')
    urls = []
    for source_id in question.get('source_ids') or []:
        source = sources_by_id.get(source_id)
        if source and safe_url(source.get('url')):
            urls.append({'url': source['url'], 'title': source.get('title'),
                         'position': 'A lead for the question, not an answer.'})
    text = question.get('question') or question['id']
    record = {
        'id': rid,
        'type': 'question',
        'title': text[:120],
        'summary': question.get('why') or text,
        'question': text,
        'question_status': QUESTION_STATUS.get(question.get('status'), 'open'),
        'next_steps': question.get('would_settle') or '',
        'context': question.get('answer') or '',
        'topics': [],
        'visibility': 'public',
        'review_status': 'pending',
        'captured_at': now,
        'sources': urls,
        'notes': f'Imported from the Research Archive Template at revision '
                 f'{UPSTREAM_REVISION[:12]}; the upstream question is unchanged.',
        'upstream': _upstream({'questions': [question['id']]},
                              {key: question[key] for key in ('status', 'theme')
                               if key in question}, ''),
    }
    return record


def _conflict_record(root, conflict, points_by_id, sources_by_id, now):
    rid = _record_id(root, conflict['id'], 'ra-conflict')
    urls, seen = [], set()
    for point_id in conflict.get('point_ids') or []:
        point = points_by_id.get(point_id)
        source = sources_by_id.get(point.get('source_id')) if point else None
        if not source or not safe_url(source.get('url')) or source['url'] in seen:
            continue
        seen.add(source['url'])
        urls.append({'url': source['url'], 'title': source.get('title'),
                     'position': f'Upstream point {point_id}.'})
    about = conflict.get('about') or conflict['id']
    record = {
        'id': rid,
        'type': 'disagreement',
        'relationship': 'normative-disagreement',
        'title': about[:120],
        'summary': about,
        'topics': [],
        'visibility': 'public',
        'review_status': 'pending',
        'captured_at': now,
        'sources': urls,
        'notes': (f'Imported from the Research Archive Template at revision '
                  f'{UPSTREAM_REVISION[:12]}. Upstream status: {conflict.get("status")}. '
                  + (f'Resolution: {conflict.get("resolution")}' if conflict.get('resolution')
                     else 'Unresolved upstream.')),
        'upstream': _upstream({'conflicts': [conflict['id']]},
                              {key: conflict[key] for key in ('status', 'resolution')
                               if key in conflict}, ''),
    }
    return record


def _hash_record(record):
    payload = {key: value for key, value in record.items() if key != 'captured_at'}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False)
                          .encode('utf-8')).hexdigest()


def _existing_for(root, record):
    """An existing record with the same upstream ids, whatever its local id is."""
    from .model import iter_records
    wanted = record['upstream']['ids']
    for _path, existing, _error in iter_records(root):
        if not isinstance(existing, dict):
            continue
        upstream = existing.get('upstream') or {}
        if upstream.get('project') != UPSTREAM_PROJECT:
            continue
        found = upstream.get('ids') or {}
        for key, values in wanted.items():
            if any(value in (found.get(key) or []) for value in values):
                return existing
    return None


def _comparable_hash(record, record_id):
    copy = {key: value for key, value in record.items() if key != 'captured_at'}
    copy['id'] = record_id
    copy['upstream'] = dict(copy['upstream'])
    copy['upstream']['content_hash'] = ''
    return _hash_record(copy)


def _existing_problem(root, record):
    existing = _existing_for(root, record)
    if existing is not None:
        existing_hash = (existing.get('upstream') or {}).get('content_hash')
        return 'duplicate' if existing_hash == record['upstream']['content_hash'] else 'changed'
    path = record_file(root, record['id'])
    if path is None:
        return None
    try:
        existing = json.loads(path.read_text(encoding='utf-8'))
    except ValueError:
        return 'changed'
    existing_hash = (existing.get('upstream') or {}).get('content_hash')
    return 'duplicate' if existing_hash == record['upstream']['content_hash'] else 'changed'


def import_selection(root, directory, sources=(), points=(), facts=(), questions=(),
                     conflicts=(), now=None):
    """Import explicitly selected ids. Returns a deterministic report; writes nothing on dry run."""
    now = now or today()
    archive = load_archive(directory)
    sources_by_id = _by_id(archive['sources'])
    points_by_id = _by_id(archive['points'])
    facts_by_id = _by_id(archive['facts'])
    questions_by_id = _by_id(archive['questions'])
    conflicts_by_id = _by_id(archive['conflicts'])
    unknown = []
    for label, values, table in (('source', sources, sources_by_id),
                                 ('point', points, points_by_id),
                                 ('fact', facts, facts_by_id),
                                 ('question', questions, questions_by_id),
                                 ('conflict', conflicts, conflicts_by_id)):
        unknown += [f'{label} {value!r} is not in the archive' for value in values
                    if value not in table]
    source_ids = list(sources)
    skipped = []
    selected_points = []
    for value in points:
        point = points_by_id.get(value)
        if not point:
            continue
        if point.get('source_id') not in source_ids:
            skipped.append(f'point {value} needs its source {point.get("source_id")!r} '
                           f'selected with --source')
            continue
        selected_points.append(point)
    selected_facts = []
    for value in facts:
        fact = facts_by_id.get(value)
        if not fact:
            continue
        if not any(source_id in source_ids for source_id in fact.get('source_ids') or []):
            skipped.append(f'fact {value} needs one of its sources selected with --source')
            continue
        selected_facts.append(fact)
    candidates = []
    for source_id in source_ids:
        source = sources_by_id.get(source_id)
        if source:
            candidates.append(_source_record(root, source, selected_points, selected_facts, now,
                                             all_points=archive['points']))
    for value in questions:
        if value in questions_by_id:
            candidates.append(_question_record(root, questions_by_id[value], sources_by_id, now))
    for value in conflicts:
        if value in conflicts_by_id:
            candidates.append(_conflict_record(root, conflicts_by_id[value], points_by_id,
                                               sources_by_id, now))
    for record in candidates:
        record['upstream']['content_hash'] = _hash_record(record)
    report = {'upstream': {'project': UPSTREAM_PROJECT, 'url': UPSTREAM_URL,
                           'revision': UPSTREAM_REVISION, 'license': UPSTREAM_LICENSE},
              'selected': {'sources': source_ids, 'points': list(points),
                           'facts': list(facts), 'questions': list(questions),
                           'conflicts': list(conflicts)},
              'created': [], 'duplicates': [], 'changed': [], 'unknown': unknown,
              'skipped': skipped,
              'records': {}}
    for record in sorted(candidates, key=lambda item: item['id']):
        existing = _existing_for(root, record)
        if existing is not None:
            same = ((existing.get('upstream') or {}).get('content_hash')
                    == _comparable_hash(record, existing['id']))
            report['duplicates' if same else 'changed'].append(existing['id'])
            continue
        problem = _existing_problem(root, record)
        if problem == 'duplicate':
            report['duplicates'].append(record['id'])
            continue
        if problem == 'changed':
            report['changed'].append(record['id'])
            continue
        report['created'].append(record['id'])
        report['records'][record['id']] = record
    return report, candidates


def write_import(root, report, candidates):
    """Write the pending records named in the report. Existing records are never replaced."""
    written = []
    for record in sorted(candidates, key=lambda item: item['id']):
        if record['id'] not in report['created']:
            continue
        write_record(Path(root) / 'knowledge' / f"{record['id']}.json", record)
        written.append(record['id'])
    return written
