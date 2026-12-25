"""Dependency-free validation for knowledge records.

The validator is deliberately conservative: it fails on structural problems that
would corrupt a public export, and warns about everything else. Unknown fields are
warnings, not errors, so a node can extend its own records without forking shared
software.
"""
import json
from pathlib import Path
from .model import (ID_RE, DATE_RE, TYPES, VISIBILITIES, REVIEW_STATUSES,
                    VERIFICATIONS, EVIDENCE_TYPES, EVIDENCE_STANCES,
                    QUESTION_STATUSES, EXPERIMENT_RESULTS, EXPERIMENT_FIELDS,
                    RECONCILIATION_STATUSES,
                    CLAIM_REVIEW_STATUSES, CLAIM_REVIEW_METHODS, REVALIDATION_STATES,
                    RETRIEVAL_STATUSES, VISIBILITIES,
                    PERMISSIONS, KNOWN_FIELDS, SOURCE_ROLES, is_public, iter_records, slug,
                    contact_hits, banned_host, safe_url)
from .terminology import term_hits
from .learning import LEARNING_IDS


def _is_text(value):
    return isinstance(value, str) and bool(value.strip())


def _supersedes_errors(record):
    """Local rules for one record's supersedes list (ADR 0015)."""
    errors = []
    value = record['supersedes']
    if not isinstance(value, list) or not value:
        return ['supersedes must be a non-empty list']
    public = record.get('visibility', 'public') == 'public'
    seen = set()
    for index, edge in enumerate(value, 1):
        label = f'supersedes item {index}'
        if not isinstance(edge, dict):
            errors.append(f'{label} must be an object')
            continue
        target = edge.get('id')
        if not isinstance(target, str) or not ID_RE.fullmatch(target):
            errors.append(f'{label} needs an id matching [a-z0-9][a-z0-9-]*')
        elif target == record.get('id'):
            errors.append('supersedes must not name the record itself')
        elif target in seen:
            errors.append(f'supersedes names {target!r} twice')
        else:
            seen.add(target)
        at = edge.get('at')
        if at is not None and (not isinstance(at, str) or not DATE_RE.fullmatch(at)):
            errors.append(f'{label}: at must be an ISO date (YYYY-MM-DD)')
        note = edge.get('note')
        if note is not None and not isinstance(note, str):
            errors.append(f'{label}: note must be a string')
        if public and not (isinstance(note, str) and note.strip()):
            errors.append(f'{label}: note is required when the record is public')
    return errors


def validate_record(record, topic_ids=None, collection_ids=None):
    """Return (errors, warnings) for one record."""
    errors, warnings = [], []
    if not isinstance(record, dict):
        return ['record must be a JSON object'], warnings

    rid = record.get('id')
    if not isinstance(rid, str) or not ID_RE.fullmatch(rid):
        errors.append('id must match [a-z0-9][a-z0-9-]*')

    for key in ('type', 'title', 'summary'):
        if not isinstance(record.get(key), str):
            errors.append(f'{key} must be a string')
    if record.get('type') not in TYPES:
        warnings.append(f'type {record.get("type")!r} is not a recommended type'
                        f' ({", ".join(TYPES)})')
    if isinstance(record.get('title'), str) and not record['title'].strip():
        errors.append('title must not be empty')

    if record.get('visibility') not in VISIBILITIES:
        errors.append(f'visibility must be one of {", ".join(VISIBILITIES)}')
    if record.get('review_status') not in REVIEW_STATUSES:
        errors.append(f'review_status must be one of {", ".join(REVIEW_STATUSES)}')
    if record.get('review_status') == 'approved' and not _is_text(record.get('summary')):
        errors.append('an approved record needs a non-empty summary')

    topics = record.get('topics')
    if topics is not None:
        if not isinstance(topics, list) or not all(_is_text(t) for t in topics):
            errors.append('topics must be a list of non-empty strings')
        elif len(set(t.lower() for t in topics)) != len(topics):
            warnings.append('topics contains duplicates')
        if topic_ids is not None and isinstance(topics, list):
            unknown = [t for t in topics if isinstance(t, str) and slug(t) not in topic_ids]
            if unknown:
                warnings.append('topics not in config/topics.json: ' + ', '.join(unknown))

    if 'series' in record:
        if not _is_text(record.get('series')):
            errors.append('series must be a non-empty string')
        elif not ID_RE.fullmatch(record['series']):
            errors.append('series must match [a-z0-9][a-z0-9-]*')
    if 'collections' in record:
        collections = record.get('collections')
        if not isinstance(collections, list) or not collections or \
                not all(isinstance(item, str) for item in collections):
            errors.append('collections must be a non-empty list of collection ids')
        elif len(set(collections)) != len(collections):
            errors.append('collections names the same collection twice')
        else:
            for item in collections:
                if not ID_RE.fullmatch(item):
                    errors.append('collections ids must match [a-z0-9][a-z0-9-]*')
                elif collection_ids is not None and item not in collection_ids:
                    errors.append(f'collection {item!r} is not in config/collections.json')
    if 'supersedes' in record:
        errors.extend(_supersedes_errors(record))
    if 'relations' in record:
        from .relations import relation_errors
        errors.extend(relation_errors(record))

    verification = record.get('verification', 'unverified')
    if verification not in VERIFICATIONS:
        errors.append(f'verification must be one of {", ".join(VERIFICATIONS)}')
    if 'verification_note' in record and not isinstance(record['verification_note'], str):
        errors.append('verification_note must be a string')
    if verification != 'unverified':
        if not record.get('evidence'):
            errors.append('a record that is not unverified needs at least one evidence item')
        if not _is_text(record.get('verification_note')):
            errors.append('a record that is not unverified needs a verification_note saying '
                          'what was and was not checked')

    if 'needs_review' in record and not isinstance(record['needs_review'], bool):
        errors.append('needs_review must be true or false')

    if 'question_status' in record:
        if record['question_status'] not in QUESTION_STATUSES:
            errors.append(f'question_status must be one of {", ".join(QUESTION_STATUSES)}')
        elif record.get('type') != 'question':
            errors.append('question_status only applies to a record of type question')

    if 'learning' in record:
        learning = record['learning']
        if not isinstance(learning, list):
            errors.append('learning must be a list of learning view ids')
        else:
            unknown = [kind for kind in learning if kind not in LEARNING_IDS]
            if unknown:
                errors.append('learning values must be one of '
                              f'{", ".join(LEARNING_IDS)}')
            if len(learning) != len(set(learning)):
                errors.append('learning must not repeat a value')

    if record.get('type') == 'experiment':
        if 'result' in record and record['result'] not in EXPERIMENT_RESULTS:
            errors.append(f'result must be one of {", ".join(EXPERIMENT_RESULTS)}')
        if record.get('result') in ('supported', 'refuted', 'mixed') \
                and not _is_text(record.get('observed')):
            errors.append('a completed experiment result needs an observed field; use '
                          'result incomplete while the check has not run')
        if 'question' in record and not (isinstance(record['question'], str)
                                         and ID_RE.fullmatch(record['question'])):
            errors.append('question must be the id of a question record')
        for key in EXPERIMENT_FIELDS:
            if key in record and not isinstance(record[key], str):
                errors.append(f'{key} must be a string')
    elif any(key in record for key in EXPERIMENT_FIELDS + ('question',)):
        warnings.append('experiment fields are only used on a record of type experiment')

    origin = record.get('origin')
    if origin is not None:
        if not isinstance(origin, dict):
            errors.append('origin must be an object')
        else:
            for key in ('node', 'record', 'revision', 'imported_at'):
                if not _is_text(origin.get(key)):
                    errors.append(f'origin.{key} must be a non-empty string')
            if 'repository' in origin and not safe_url(origin['repository']):
                errors.append('origin.repository must be an absolute http(s) URL')
            if 'review_status' in origin and origin['review_status'] not in REVIEW_STATUSES:
                errors.append('origin.review_status must be a known review state')
            if 'needs_review' in origin and not isinstance(origin['needs_review'], bool):
                errors.append('origin.needs_review must be true or false')
            if 'verification' in origin and origin['verification'] not in VERIFICATIONS:
                errors.append('origin.verification must be a known verification state')

    for field in ('annotations', 'readings'):
        items = record.get(field)
        if items is None:
            continue
        if not isinstance(items, list):
            errors.append(f'{field} must be a list')
            continue
        for index, item in enumerate(items, 1):
            if not isinstance(item, dict):
                errors.append(f'{field}[{index}] must be an object')
                continue
            for key in ('id', 'node', 'body', 'at'):
                if not _is_text(item.get(key)):
                    errors.append(f'{field}[{index}].{key} is required')
            for key in sorted(set(item) - {'id', 'node', 'body', 'by', 'at',
                                           'on_revision', 'imported_at'}):
                warnings.append(f'{field}[{index}] has unknown field {key!r}')

    claims = record.get('claims')
    claim_ids = set()
    if claims is not None:
        if not isinstance(claims, list):
            errors.append('claims must be a list')
        else:
            for index, item in enumerate(claims, 1):
                if not isinstance(item, dict):
                    errors.append(f'claims[{index}] must be an object')
                    continue
                if not _is_text(item.get('id')):
                    errors.append(f'claims[{index}].id is required')
                elif item['id'] in claim_ids:
                    errors.append(f'claims[{index}].id {item["id"]!r} is a duplicate')
                else:
                    claim_ids.add(item['id'])
                if not _is_text(item.get('text')):
                    errors.append(f'claims[{index}].text is required')
                if 'reconciliation' in item:
                    errors.extend(
                        f'claims[{index}]: {message}'
                        for message in _reconciliation_errors(item['reconciliation']))
                for key in ('review', 'review_history'):
                    if key in item:
                        errors.extend(_claim_review_errors(item[key],
                                                           f'claims[{index}].{key}'))
                if isinstance(item.get('review'), dict):
                    review = item['review']
                    if review.get('status') in ('qualified', 'challenged', 'rejected') \
                            and not _is_text(review.get('note')):
                        errors.append(f'claims[{index}].review needs a note when its status is '
                                      f'{review.get("status")}')
                    if review.get('method') == 'ai-assisted' \
                            and review.get('independent') is True:
                        warnings.append(f'claims[{index}].review: an AI-assisted review is not '
                                        f'independent by default; record how the reviewer was '
                                        f'isolated from the original conclusion')
                for key in sorted(set(item) - {'id', 'text', 'reconciliation', 'review',
                                               'review_history'}):
                    warnings.append(f'claims[{index}] has unknown field {key!r}')

    for index, item in enumerate(record.get('evidence') or [], 1):
        if isinstance(item, dict) and item.get('claim') and claims is not None:
            if item['claim'] not in claim_ids:
                errors.append(f'evidence[{index}].claim {item["claim"]!r} is not one of '
                              f'this record\'s claims')

    reconciliation = record.get('reconciliation')
    if reconciliation is not None:
        errors.extend(_reconciliation_errors(reconciliation))

    if 'event' in record and not isinstance(record['event'], str):
        errors.append('event must be an event id from config/events.json')

    media = record.get('media')
    if media is not None:
        if not isinstance(media, list):
            errors.append('media must be a list')
        else:
            for index, item in enumerate(media, 1):
                if not isinstance(item, dict):
                    errors.append(f'media[{index}] must be an object')
                    continue
                path = item.get('path')
                if not (isinstance(path, str) and path.startswith('media/')
                        and '..' not in path.split('/')):
                    errors.append(f'media[{index}].path must be a relative path under media/')
                if not _is_text(item.get('alt')):
                    errors.append(f'media[{index}] needs non-empty alt text')

    for key in ('language', 'licence', 'relationship', 'next_steps', 'notes',
                'context', 'outcome', 'community', 'maintainer'):
        if key in record and not isinstance(record[key], str):
            errors.append(f'{key} must be a string')

    for key in ('captured_at', 'updated_at'):
        value = record.get(key)
        if value is not None and not (isinstance(value, str) and DATE_RE.fullmatch(value)):
            errors.append(f'{key} must be an ISO date (YYYY-MM-DD)')

    for key in ('ai_processing', 'redistribution'):
        if key in record and record[key] not in PERMISSIONS:
            errors.append(f'{key} must be one of {", ".join(PERMISSIONS)}')

    related = record.get('related')
    if related is not None and (not isinstance(related, list)
                                or not all(isinstance(r, str) and ID_RE.fullmatch(r) for r in related)):
        errors.append('related must be a list of record ids')

    for field in ('sources', 'evidence'):
        items = record.get(field)
        if not isinstance(items, list):
            continue
        for index, item in enumerate(items, 1):
            if not isinstance(item, dict):
                continue
            if field == 'evidence':
                if item.get('type') not in EVIDENCE_TYPES:
                    errors.append(f'evidence[{index}].type must be one of '
                                  f'{", ".join(EVIDENCE_TYPES)}')
                if item.get('stance') not in EVIDENCE_STANCES:
                    errors.append(f'evidence[{index}].stance must be one of '
                                  f'{", ".join(EVIDENCE_STANCES)}')
            banned = banned_host(item.get('url'))
            if banned:
                errors.append(f'{field}[{index}].url points at {banned}, a domain this '
                              f'node does not link to')

    warnings.extend(_validate_sources(record.get('sources')))
    if record.get('type') == 'skill':
        sources = [s for s in (record.get('sources') or []) if isinstance(s, dict)]
        if sources and not any(s.get('revision') for s in sources):
            warnings.append('a skill record should pin the revision one source was reviewed '
                            'at: add sources[N].revision, so a guidance sheet can say which '
                            'version of the skill it describes')
    warnings.extend(_validate_evidence(record.get('evidence')))
    warnings.extend(_validate_history(record.get('review_history')))
    if 'upstream' in record:
        errors.extend(_validate_upstream(record['upstream']))
    if 'research_round' in record:
        errors.extend(_validate_research_round(record['research_round']))

    for key in ('title', 'summary', 'notes'):
        if contact_hits(record.get(key)):
            warnings.append(f'{key} looks like it contains an email address or phone '
                            f'number; contact details must not be published')
        for term, guidance in term_hits(record.get(key)):
            warnings.append(f'{key} contains {term!r}: {guidance}')

    assisted = record.get('assisted_by')
    if assisted is not None:
        if not isinstance(assisted, list):
            errors.append('assisted_by must be a list')
        else:
            for index, item in enumerate(assisted, 1):
                if not isinstance(item, dict):
                    errors.append(f'assisted_by[{index}] must be an object')
                    continue
                if not _is_text(item.get('tool')):
                    errors.append(f'assisted_by[{index}].tool is required')
                if 'at' in item and not (isinstance(item['at'], str)
                                         and DATE_RE.fullmatch(item['at'])):
                    errors.append(f'assisted_by[{index}].at must be an ISO date')
                for key in sorted(set(item) - {'tool', 'model', 'role', 'at'}):
                    warnings.append(f'assisted_by[{index}] has unknown field {key!r}')

    for key in sorted(set(record) - KNOWN_FIELDS):
        warnings.append(f'unknown field {key!r} is not exported or validated')

    return errors, warnings


def _reconciliation_errors(value, where='reconciliation'):
    errors = []
    if not isinstance(value, dict):
        return [f'{where} must be an object']
    if value.get('status') not in RECONCILIATION_STATUSES:
        errors.append(f'{where}.status must be one of '
                      f'{", ".join(RECONCILIATION_STATUSES)}')
    if value.get('status') != 'open' and not _is_text(value.get('note')):
        errors.append(f'a settled {where} needs a note saying why')
    if 'at' in value and not (isinstance(value['at'], str)
                              and DATE_RE.fullmatch(value['at'])):
        errors.append(f'{where}.at must be an ISO date')
    return errors


def _validate_sources(sources):
    warnings = []
    if sources is None:
        return warnings
    if not isinstance(sources, list):
        return ['sources must be a list']
    for index, source in enumerate(sources, 1):
        if not isinstance(source, dict):
            warnings.append(f'sources[{index}] must be an object')
            continue
        from .model import safe_url
        if not safe_url(source.get('url')):
            warnings.append(f'sources[{index}].url must be an absolute http(s) URL')
        if 'position' in source and not isinstance(source['position'], str):
            warnings.append(f'sources[{index}].position must be a string')
        if 'title' in source and not isinstance(source['title'], str):
            warnings.append(f'sources[{index}].title must be a string')
        role = source.get('role')
        if role is not None and role not in SOURCE_ROLES:
            warnings.append(f'sources[{index}].role must be one of '
                            f'{", ".join(SOURCE_ROLES)}')
        for key in sorted(set(source) - {'url', 'title', 'position', 'revision', 'role'}):
            warnings.append(f'sources[{index}] has unknown field {key!r}')
    return warnings


def _validate_evidence(evidence):
    warnings = []
    if evidence is None:
        return warnings
    if not isinstance(evidence, list):
        return ['evidence must be a list']
    from .model import safe_url
    for index, item in enumerate(evidence, 1):
        if not isinstance(item, dict):
            warnings.append(f'evidence[{index}] must be an object')
            continue
        if not safe_url(item.get('url')):
            warnings.append(f'evidence[{index}].url must be an absolute http(s) URL')
        if not _is_text(item.get('summary')):
            warnings.append(f'evidence[{index}] needs a summary saying what it shows')
        if item.get('visibility') not in VISIBILITIES:
            warnings.append(f'evidence[{index}].visibility is required and must be'
                            f' one of {", ".join(VISIBILITIES)} (evidence is not exported without it)')
        if item.get('review_status') not in REVIEW_STATUSES:
            warnings.append(f'evidence[{index}].review_status is required for export')
        for key in ('accessed', 'last_checked'):
            if key in item and not (isinstance(item[key], str)
                                    and DATE_RE.fullmatch(item[key])):
                warnings.append(f'evidence[{index}].{key} must be an ISO date (YYYY-MM-DD)')
        if 'quote' in item and not _is_text(item.get('quote')):
            warnings.append(f'evidence[{index}].quote must be a non-empty string when present')
        if item.get('retrieval_status') not in (None, *RETRIEVAL_STATUSES):
            warnings.append(f'evidence[{index}].retrieval_status must be one of '
                            f'{", ".join(RETRIEVAL_STATUSES)}')
        revalidation = item.get('revalidation')
        if revalidation is not None:
            if not isinstance(revalidation, dict):
                warnings.append(f'evidence[{index}].revalidation must be an object')
            else:
                if revalidation.get('state') not in REVALIDATION_STATES:
                    warnings.append(f'evidence[{index}].revalidation.state must be one of '
                                    f'{", ".join(REVALIDATION_STATES)}')
                for key in ('checked_at',):
                    if key in revalidation and not (
                            isinstance(revalidation[key], str)
                            and DATE_RE.fullmatch(revalidation[key])):
                        warnings.append(f'evidence[{index}].revalidation.{key} must be an '
                                        f'ISO date (YYYY-MM-DD)')
                for key in sorted(set(revalidation) - {'state', 'checked_at', 'checked_by',
                                                       'method', 'note',
                                                       'previous_revision'}):
                    warnings.append(f'evidence[{index}].revalidation has unknown field {key!r}')
        for key in sorted(set(item) - {'url', 'type', 'stance', 'summary', 'limitations',
                                       'visibility', 'review_status', 'revision',
                                       'origin', 'claim', 'quote', 'locator', 'accessed',
                                       'content_hash', 'last_checked', 'retrieval_status',
                                       'revalidation'}):
            warnings.append(f'evidence[{index}] has unknown field {key!r}')
    return warnings


def _claim_review_errors(review, label):
    """Validate one claim review or a claim's review history."""
    errors = []
    entries = review if isinstance(review, list) else [review]
    if isinstance(review, list) and not review:
        return [f'{label} must not be empty when present']
    for index, entry in enumerate(entries, 1):
        where = label if not isinstance(review, list) else f'{label}[{index}]'
        if not isinstance(entry, dict):
            errors.append(f'{where} must be an object')
            continue
        if entry.get('status') not in CLAIM_REVIEW_STATUSES:
            errors.append(f'{where}.status must be one of '
                          f'{", ".join(CLAIM_REVIEW_STATUSES)}')
        if entry.get('method') not in CLAIM_REVIEW_METHODS:
            errors.append(f'{where}.method must be one of '
                          f'{", ".join(CLAIM_REVIEW_METHODS)}')
        if not _is_text(entry.get('by')):
            errors.append(f'{where}.by is required: a review names who or what reviewed it')
        if not (isinstance(entry.get('at'), str) and DATE_RE.fullmatch(entry['at'])):
            errors.append(f'{where}.at must be an ISO date (YYYY-MM-DD)')
        if 'independent' in entry and not isinstance(entry['independent'], bool):
            errors.append(f'{where}.independent must be true or false')
        for key in ('note', 'limitations', 'source_revision', 'question', 'supersedes',
                    'replaced_at', 'reason'):
            if key in entry and not isinstance(entry[key], str):
                errors.append(f'{where}.{key} must be a string')
        if entry.get('visibility') not in (None, *VISIBILITIES):
            errors.append(f'{where}.visibility must be one of {", ".join(VISIBILITIES)}')
        for key in sorted(set(entry) - {'status', 'method', 'independent', 'by', 'at', 'note',
                                        'limitations', 'source_revision', 'question',
                                        'supersedes', 'replaced_at', 'reason', 'visibility'}):
            errors.append(f'{where} has unknown field {key!r}')
    return errors


def _validate_upstream(upstream):
    errors = []
    if not isinstance(upstream, dict):
        return ['upstream must be an object']
    for key in ('project', 'revision'):
        if not _is_text(upstream.get(key)):
            errors.append(f'upstream.{key} is required')
    ids = upstream.get('ids')
    if not isinstance(ids, dict) or not ids:
        errors.append('upstream.ids must be a non-empty object of original identifiers')
    for key in ('imported_at',):
        if key in upstream and not (isinstance(upstream[key], str)
                                    and DATE_RE.fullmatch(upstream[key])):
            errors.append(f'upstream.{key} must be an ISO date (YYYY-MM-DD)')
    if 'ai_involved' in upstream and upstream['ai_involved'] not in ('yes', 'no', 'unknown'):
        errors.append('upstream.ai_involved must be yes, no or unknown')
    if upstream.get('url') is not None and not safe_url(upstream.get('url')):
        errors.append('upstream.url must be an absolute http(s) URL')
    for key in sorted(set(upstream) - {'project', 'url', 'revision', 'license',
                                       'license_url', 'ids', 'format', 'imported_at',
                                       'content_hash', 'note', 'status', 'ai_involved'}):
        errors.append(f'upstream has unknown field {key!r}')
    return errors


def _validate_research_round(value):
    errors = []
    if not isinstance(value, dict):
        return ['research_round must be an object']
    if value.get('status') not in (None, 'open', 'active', 'complete', 'abandoned'):
        errors.append('research_round.status must be one of open, active, complete, abandoned')
    for key in ('exclusions', 'existing_knowledge', 'collaborators'):
        if key in value and (not isinstance(value[key], list)
                             or not all(isinstance(item, str) for item in value[key])):
            errors.append(f'research_round.{key} must be a list of strings')
    for key in ('started', 'ended'):
        if key in value and not (isinstance(value[key], str)
                                 and DATE_RE.fullmatch(value[key])):
            errors.append(f'research_round.{key} must be an ISO date (YYYY-MM-DD)')
    for key in sorted(set(value) - {'name', 'question', 'scope', 'exclusions',
                                    'existing_knowledge', 'collaborators', 'status',
                                    'started', 'ended'}):
        errors.append(f'research_round has unknown field {key!r}')
    return errors


def _validate_history(history):
    warnings = []
    if history is None:
        return warnings
    if not isinstance(history, list):
        return ['review_history must be a list']
    for index, entry in enumerate(history, 1):
        if not isinstance(entry, dict):
            warnings.append(f'review_history[{index}] must be an object')
            continue
        if entry.get('status') not in REVIEW_STATUSES:
            warnings.append(f'review_history[{index}].status must be a review status')
        if not (isinstance(entry.get('at'), str) and DATE_RE.fullmatch(entry['at'])):
            warnings.append(f'review_history[{index}].at must be an ISO date')
    return warnings


def validate_tree(root):
    """Return (errors, warnings) as lists of 'path: message' strings.

    Also enforces unique record ids, the one rule that cannot be checked per file.
    """
    errors, warnings, seen = [], [], {}
    topic_ids = _topic_ids(root)
    event_ids = _event_ids(root)
    collection_ids = _collection_ids(root)
    node_path = root / 'config/node.json'
    public_node = False
    if node_path.exists():
        try:
            public_node = json.loads(node_path.read_text(encoding='utf-8'))                 .get('visibility') == 'public'
        except ValueError:
            public_node = False
    collected = []
    for path, record, parse_error in iter_records(root):
        rel = path.relative_to(root).as_posix()
        if parse_error:
            errors.append(f'{rel}: not valid JSON ({parse_error})')
            continue
        if isinstance(record, dict):
            collected.append((rel, record))
            if public_node and record.get('visibility', 'public') != 'public':
                warnings.append(f'{rel}: a {record.get("visibility")} record in a public '
                                f'repository; keep non-public records in a private repository '
                                f'or in local/')
            if record.get('event') and event_ids is not None \
                    and record['event'] not in event_ids:
                errors.append(f'{rel}: event {record["event"]!r} is not in config/events.json')
            for item in record.get('media') or []:
                if isinstance(item, dict) and isinstance(item.get('path'), str):
                    if not (Path(root) / item['path']).is_file():
                        errors.append(f'{rel}: media file {item["path"]} is missing')
        record_errors, record_warnings = validate_record(record, topic_ids, collection_ids)
        errors.extend(f'{rel}: {m}' for m in record_errors)
        warnings.extend(f'{rel}: {m}' for m in record_warnings)
        rid = record.get('id') if isinstance(record, dict) else None
        if isinstance(rid, str):
            seen.setdefault(rid, []).append(rel)
    for rid, paths in seen.items():
        if len(paths) > 1:
            errors.append(f'duplicate id {rid!r} in {", ".join(paths)}')

    for rel, record in collected:
        linked = list(record.get('related') or [])
        if record.get('question'):
            linked.append(record['question'])
        for target in linked:
            if target not in seen:
                errors.append(f'{rel}: references unknown record {target!r}')
        for item in record.get('relations') or []:
            target = item.get('target') if isinstance(item, dict) else None
            if isinstance(target, str) and target not in seen:
                message = f'{rel}: relation to unknown record {target!r}'
                (warnings if record.get('origin') else errors).append(message)
        for edge in record.get('supersedes') or []:
            if not isinstance(edge, dict):
                continue
            target = edge.get('id')
            if not isinstance(target, str) or target in seen:
                continue
            message = f'{rel}: supersedes unknown record {target!r}'
            if record.get('origin'):
                warnings.append(message)
            else:
                errors.append(message)

    edges = {}
    for rel, record in collected:
        rid = record.get('id')
        if isinstance(rid, str):
            edges[rid] = [edge.get('id') for edge in (record.get('supersedes') or [])
                          if isinstance(edge, dict) and isinstance(edge.get('id'), str)]

    def reaches_start(start):
        visited, stack = set(), list(edges.get(start, []))
        while stack:
            current = stack.pop()
            if current == start:
                return True
            if current in visited:
                continue
            visited.add(current)
            stack.extend(edges.get(current, []))
        return False

    for rid in edges:
        if reaches_start(rid):
            errors.append(f'record {rid!r}: supersedes cycle')

    if collection_ids is not None:
        from .collections import load_registry, validate_collections
        collection_errors = validate_collections(load_registry(root), event_ids)
        errors.extend(f'config/collections.json: {message}' for message in collection_errors)

    errors.extend(_validate_updates(root))
    return errors, warnings


def _validate_updates(root):
    import json
    directory = Path(root) / 'knowledge' / 'updates'
    if not directory.exists():
        return []
    problems = []
    for path in sorted(directory.glob('*.json')):
        rel = path.relative_to(root).as_posix()
        try:
            update = json.loads(path.read_text(encoding='utf-8'))
        except ValueError as exc:
            problems.append(f'{rel}: not valid JSON ({exc})')
            continue
        if not isinstance(update, dict):
            problems.append(f'{rel}: must be an object')
            continue
        if not update.get('record_id'):
            problems.append(f'{rel}: missing record_id')
        if update.get('status') not in ('pending', 'stale', 'applied', 'rejected'):
            problems.append(f'{rel}: unknown status {update.get("status")!r}')
        if not isinstance(update.get('base'), str):
            problems.append(f'{rel}: missing base content hash')
    return problems


def _collection_ids(root):
    import json
    path = root / 'config/collections.json'
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding='utf-8'))
    entries = data.get('collections') if isinstance(data, dict) else data
    return {item.get('id') for item in entries or [] if isinstance(item, dict) and item.get('id')}


def _event_ids(root):
    import json
    path = root / 'config/events.json'
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding='utf-8'))
    return {event['id'] for event in data.get('events', [])}


def _topic_ids(root):
    import json
    path = root / 'config/topics.json'
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding='utf-8'))
    return {t['id'] for t in data.get('topics', [])}


def validate_node_config(cfg):
    errors = []
    for key in ('schema_version', 'id', 'name', 'description', 'visibility'):
        if key not in cfg:
            errors.append(f'config/node.json is missing {key!r}')
    if cfg.get('visibility') not in VISIBILITIES:
        errors.append('config/node.json visibility must be a known value')
    if 'id' in cfg and not ID_RE.fullmatch(str(cfg['id'])):
        errors.append('config/node.json id must match [a-z0-9][a-z0-9-]*')
    endpoint = cfg.get('mcp_endpoint')
    if endpoint is not None and not (isinstance(endpoint, str)
                                     and endpoint.startswith('https://')
                                     and ' ' not in endpoint):
        errors.append('config/node.json mcp_endpoint must be an https URL; set it only after '
                      'the endpoint has been verified')
    return errors


def export_errors(root, preview=False):
    """Errors that must block a public build: only records that would be exported.

    A broken private record is reported by `validate` but must not take a node's
    public site offline.
    """
    blocking = []
    collection_ids = _collection_ids(root)
    for path, record, parse_error in iter_records(root):
        rel = path.relative_to(root).as_posix()
        if parse_error:
            continue
        if isinstance(record, dict) and is_public(record, preview):
            record_errors, _ = validate_record(record, collection_ids=collection_ids)
            blocking.extend(f'{rel}: {m}' for m in record_errors)
    return blocking
