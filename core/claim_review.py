"""Claim review and blind review packets.

Publication approval, a claim's verification and a claim's independent review are three
different questions. This module keeps the third one in the record, with its method, so a
second model agreeing with the first cannot be mistaken for independent confirmation.

The review is a content change. On a published record it is staged for the normal update
review; on a pending record it is written directly because nothing has been published yet.
"""
import copy

from .model import record_file, today, write_record
from .validate import validate_record

REVIEW_FIELDS = ('status', 'method', 'independent', 'by', 'at', 'note', 'limitations',
                 'source_revision', 'question')


def find_claim(record, claim_id):
    for claim in record.get('claims') or []:
        if isinstance(claim, dict) and claim.get('id') == claim_id:
            return claim
    return None


def build_review(status, method, by, note='', independent=None, limitations='',
                 source_revision='', question='', at=None, visibility='private'):
    review = {'status': status, 'method': method, 'by': by, 'at': at or today(),
              'visibility': visibility}
    if independent is not None:
        review['independent'] = bool(independent)
    for key, value in (('note', note), ('limitations', limitations),
                       ('source_revision', source_revision), ('question', question)):
        if value:
            review[key] = value
    return review


def add_review(root, record_id, claim_id, status, method, by, note='', independent=None,
               limitations='', source_revision='', question='', reason='', visibility='private'):
    """Record one claim review. Returns {'record', 'claim', 'staged', 'review'}."""
    path = record_file(root, record_id)
    if path is None:
        raise ValueError(f'no record {record_id!r}')
    record = copy.deepcopy(__import__('json').loads(path.read_text(encoding='utf-8')))
    claim = find_claim(record, claim_id)
    if claim is None:
        raise ValueError(f'no claim {claim_id!r} in {record_id!r}')
    review = build_review(status, method, by, note=note, independent=independent,
                          limitations=limitations, source_revision=source_revision,
                          question=question, visibility=visibility)
    previous = claim.get('review')
    if isinstance(previous, dict) and previous:
        old = dict(previous)
        old['replaced_at'] = review['at']
        if reason:
            old['reason'] = reason
        claim.setdefault('review_history', []).append(old)
    claim['review'] = review
    errors, _warnings = validate_record(record)
    if errors:
        raise ValueError('the review would make the record invalid: ' + '; '.join(errors))
    if record.get('review_status') == 'approved':
        from .updates import stage
        stage(root, record_id, set_fields={'claims': record.get('claims') or []},
              origin='claim-review')
        return {'record': record_id, 'claim': claim_id, 'staged': True, 'review': review}
    record['updated_at'] = today()
    write_record(path, record)
    return {'record': record_id, 'claim': claim_id, 'staged': False, 'review': review}


def packet(root, record_id, claim_id, include_private=False, include_prior=False):
    """A reviewer's briefing: the claim and its evidence, not the author's conclusion.

    The record summary, notes and outcome are deliberately left out, as is any earlier review
    note unless `include_prior` is set. The question, source revisions and limitations stay in.
    """
    import json
    path = record_file(root, record_id)
    if path is None:
        raise ValueError(f'no record {record_id!r}')
    record = json.loads(path.read_text(encoding='utf-8'))
    claim = find_claim(record, claim_id)
    if claim is None:
        raise ValueError(f'no claim {claim_id!r} in {record_id!r}')
    evidence = []
    for item in record.get('evidence') or []:
        if not isinstance(item, dict) or item.get('claim') != claim_id:
            continue
        if item.get('visibility') != 'public' and not include_private:
            continue
        evidence.append({
            key: item[key] for key in ('url', 'type', 'stance', 'summary', 'quote',
                                       'locator', 'revision', 'accessed', 'last_checked',
                                       'retrieval_status', 'revalidation', 'limitations',
                                       'visibility', 'review_status')
            if key in item
        })
    review = claim.get('review') if isinstance(claim.get('review'), dict) else {}
    prior = review.get('note') if include_prior else None
    source_revision = review.get('source_revision') or next(
        (item.get('revision') for item in evidence if item.get('revision')), '')
    question = review.get('question') or record.get('question') or ''
    return {
        'schema_version': 1,
        'record': {'id': record.get('id'), 'type': record.get('type'),
                   'title': record.get('title'), 'verification': record.get('verification'),
                   'review_status': record.get('review_status')},
        'claim': {'id': claim.get('id'), 'text': claim.get('text')},
        'evidence': evidence,
        'sources': [{'url': item.get('url'), 'title': item.get('title'),
                     'position': item.get('position'), 'revision': item.get('revision')}
                    for item in record.get('sources') or [] if isinstance(item, dict)],
        'question': question,
        'source_revision': source_revision,
        'known_limitations': [value for value in (
            review.get('limitations'),
            record.get('verification_note'),
            record.get('limitations'),
            *(item.get('limitations') for item in evidence),
        ) if value],
        'prior_review_note': prior,
        'review_recorded': bool(review),
        'instructions': [
            'Check the claim against the evidence and the source at the recorded revision, not '
            'against the record summary or the author\'s conclusion.',
            'Confirm, qualify, challenge or reject the claim in your own words. A quotation '
            'matching its source does not establish that the source is correct.',
            'Record your method. A different AI model agreeing with the first is not '
            'independent verification of correctness.',
            'A temporary retrieval failure, a refusal or a missing passage is a limitation to '
            'state, not by itself a verdict on the claim.',
        ],
        'limits': [
            'This packet is a briefing, not a review and not a finding.',
            'Private evidence is omitted unless explicitly included; do not publish this '
            'packet without checking its visibility.',
        ],
    }


def markdown(pkt):
    lines = [f"# Review packet: {pkt['claim']['id']}", '',
             f"Record: `{pkt['record']['id']}` — {pkt['record']['title']}", '',
             f"Record publication: {pkt['record']['review_status']}; record verification: "
             f"{pkt['record']['verification'] or 'unverified'}.", '',
             '## Claim', '', pkt['claim']['text'], '', '## Evidence']
    if not pkt['evidence']:
        lines += ['', 'No public approved evidence is attached. Treat that as a limitation, '
                      'not as a finding that the claim is false.']
    for item in pkt['evidence']:
        lines += ['', f"- **{item.get('stance', 'informs')}** — {item.get('type', 'evidence')}: "
                      f"<{item.get('url')}>"]
        if item.get('summary'):
            lines.append(f"  - What it shows: {item['summary']}")
        if item.get('quote'):
            lines.append(f"  - Passage: “{item['quote']}”")
        if item.get('locator'):
            lines.append(f"  - At: {item['locator']}")
        if item.get('revision'):
            lines.append(f"  - Source revision: {item['revision']}")
        if item.get('last_checked'):
            lines.append(f"  - Last checked: {item['last_checked']}")
        state = (item.get('revalidation') or {}).get('state')
        if state:
            lines.append(f"  - Revalidation: {state}")
        if item.get('limitations'):
            lines.append(f"  - Limitation: {item['limitations']}")
    if pkt['question']:
        lines += ['', '## Question being investigated', '', pkt['question']]
    if pkt['known_limitations']:
        lines += ['', '## Known limitations']
        lines += [f'- {value}' for value in pkt['known_limitations']]
    if pkt.get('prior_review_note'):
        lines += ['', '## Earlier review note (included at your request)', '',
                  pkt['prior_review_note']]
    lines += ['', '## What to do', '']
    lines += [f'{index}. {value}' for index, value in enumerate(pkt['instructions'], 1)]
    lines += ['', '## Limits', '']
    lines += [f'- {value}' for value in pkt['limits']]
    lines += ['', 'Record a review with:', '',
              f"    python3 scripts/oln.py claim-review {pkt['record']['id']} "
              f"{pkt['claim']['id']} --status confirmed --method person --yes --note \"...\"",
              '']
    return '\n'.join(lines)
