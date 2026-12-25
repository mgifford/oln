"""A read-only, prioritised maintenance review list.

The list joins existing signals: tracked source revisions, unavailable sources, claim
review disagreements, reconciliation, staged updates, pending proposals, new observations
and stale reviewed records. It is a triage aid, not an interpretation and not a change:
the caller still reads the evidence and makes each decision through the normal gate.
"""
import datetime
import re
from pathlib import Path
from urllib.parse import quote

from .model import load, iter_records, today
from .sources import load_registry, load_state
from .updates import describe, pending_updates

PRIORITY_LABELS = {1: 'high', 2: 'medium', 3: 'normal', 4: 'low'}
KIND_ORDER = {
    'source-changed': 1, 'source-removed': 2, 'source-inaccessible': 3,
    'claim-disputed': 4, 'claim-review-rejected': 5, 'reconciliation-open': 6,
    'evidence-review': 7, 'new-observation': 8, 'staged-update': 9,
    'pending-proposal': 10, 'stale-reviewed': 11,
}


def _as_date(value):
    if not value:
        return None
    try:
        return datetime.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def _latest_review(record):
    dates = []
    for entry in record.get('review_history') or []:
        if isinstance(entry, dict):
            parsed = _as_date(entry.get('at'))
            if parsed:
                dates.append(parsed)
    for key in ('updated_at', 'captured_at'):
        parsed = _as_date(record.get(key))
        if parsed:
            dates.append(parsed)
    return max(dates) if dates else None


def _issue_links(record):
    links = set()
    for key in ('next_steps', 'notes', 'summary', 'verification_note', 'title'):
        value = record.get(key)
        if not isinstance(value, str):
            continue
        for url in re.findall(r'https?://[^\s<>)"\']+', value):
            url = url.rstrip('.,;')
            if '/issues/' in url or '/pull/' in url:
                links.add(url)
    return sorted(links)


def _issue_search(cfg, record_id):
    repository = (cfg.get('repository') or '').rstrip('/')
    if not repository or not record_id:
        return ''
    return (f'{repository}/issues?q=is%3Aissue+is%3Aopen+'
            f'{quote(chr(34) + record_id + chr(34))}')


def collect(root, since=None, stale_days=180, now=None, limit=50):
    """Return the review list. It never changes a record, source state or review."""
    root = Path(root)
    cfg = load(root / 'config/node.json')
    current = _as_date(now) if now else datetime.date.fromisoformat(today())
    since_date = _as_date(since) if since else current - datetime.timedelta(days=7)
    stale_before = current - datetime.timedelta(days=stale_days)

    records = [r for _path, r, _error in iter_records(root) if isinstance(r, dict)]
    rows = {r.get('id'): r for r in records if r.get('id')}
    items = []
    summary = {
        'sources_changed': 0, 'sources_unchanged': 0, 'sources_unavailable': 0,
        'pending_proposals': 0, 'staged_updates': 0,
    }

    def add(priority, kind, title, why, record_ids=(), action='', links=()):
        records_out = []
        all_links = set(links)
        for record_id in record_ids:
            record = rows.get(record_id)
            url = ''
            if record and record.get('review_status') == 'approved' and cfg.get('base_url'):
                url = cfg['base_url'].rstrip('/') + f'/records/{record_id}/'
            records_out.append({'id': record_id, 'title': (record or {}).get('title', ''),
                                'url': url})
            if record:
                all_links.update(_issue_links(record))
                search = _issue_search(cfg, record_id)
                if search:
                    all_links.add(search)
        items.append({
            'priority': priority, 'kind': kind, 'title': title, 'why': why,
            'records': records_out, 'action': action,
            'links': sorted(all_links),
        })

    # Monitored sources. A fetch error is unavailable, not a change; absent reviewed data
    # is not treated as a revocation.
    state = load_state(root).get('sources', {})
    registry = {item.get('id'): item for item in load_registry(root)
                if isinstance(item, dict) and item.get('id')}
    for source_id, entry in sorted(state.items()):
        if not isinstance(entry, dict):
            continue
        listed = entry.get('affects') or (registry.get(source_id) or {}).get('affects') or []
        affects = [item for item in listed if item in rows]
        if entry.get('last_error'):
            summary['sources_unavailable'] += 1
            add(2, 'source-inaccessible',
                f'Source unavailable: {source_id}',
                f"The last check could not read the source ({entry.get('last_error_at') or 'date unknown'}): "
                f"{entry['last_error']}. Unavailable is unknown, not evidence of a changed or removed claim.",
                affects,
                'Retry later, or record the access limit in verification_note; do not '
                'invalidate a claim for a temporary failure.')
            continue
        if not entry.get('detected'):
            continue
        if entry.get('reviewed') != entry.get('detected'):
            summary['sources_changed'] += 1
            add(1, 'source-changed', f'Changed source: {source_id}',
                f"Detected {str(entry.get('detected'))[:16]} on "
                f"{entry.get('detected_at') or 'an unrecorded date'}; reviewed "
                f"{str(entry.get('reviewed') or 'never')[:16]}"
                f"{(' (' + entry['detail'] + ')') if entry.get('detail') else ''}.",
                affects,
                'Read the source and the affected records, then mark it reviewed or '
                'open an evidence-backed correction. A changed source is a review task.')
        else:
            summary['sources_unchanged'] += 1

    # Evidence revalidation flags are not findings; they are review prompts.
    for record in records:
        for evidence in record.get('evidence') or []:
            if not isinstance(evidence, dict):
                continue
            revalidation = evidence.get('revalidation') or {}
            state_name = revalidation.get('state')
            if state_name == 'source-gone' or evidence.get('retrieval_status') == 'permanently-unavailable':
                add(1, 'source-removed', f'Evidence source removed: {record["id"]}',
                    f"{evidence.get('url', '')} was recorded as source-gone or permanently "
                    'unavailable. A removed source is different from a transient failure.',
                    [record['id']],
                    'Review the claim: find an archived copy, qualify it or withdraw the '
                    'evidence through the normal update path.')
            elif state_name == 'source-unavailable' or evidence.get('retrieval_status') in (
                    'temporarily-unavailable', 'restricted'):
                add(2, 'source-inaccessible', f'Evidence source unavailable: {record["id"]}',
                    f"The source could not be read ({evidence.get('url', '')}); this is "
                    'inaccessible or unknown, not a confirmed change.',
                    [record['id']], 'Retry later; do not treat a temporary failure as a finding.')
            elif state_name in ('source-changed', 'passage-changed', 'passage-removed',
                                'contradiction-found'):
                add(1, 'evidence-review', f'Evidence needs review: {record["id"]}',
                    f"The evidence at {evidence.get('url', '')} has state {state_name}.",
                    [record['id']],
                    'Read the source and review the affected claim; this does not rewrite '
                    'the evidence automatically.')

    # Claim-level disagreements, reconciliations and failed/challenged reviews.
    for record in records:
        for claim in record.get('claims') or []:
            if not isinstance(claim, dict):
                continue
            review = claim.get('review') if isinstance(claim.get('review'), dict) else {}
            review_status = review.get('status')
            if review_status == 'challenged':
                add(1, 'claim-disputed', f'Disputed claim in {record["id"]}',
                    f"Claim {claim.get('id')} is challenged: {claim.get('text', '')}",
                    [record['id']],
                    'Read the challenge and the source, then answer or qualify the claim.')
            elif review_status == 'rejected':
                add(1, 'claim-review-rejected', f'Failed claim review in {record["id"]}',
                    f"Claim {claim.get('id')} was rejected: {claim.get('text', '')}",
                    [record['id']],
                    'Open a question or correction; do not silently remove the old review.')
            reconciliation = claim.get('reconciliation') or {}
            if reconciliation.get('status') == 'open':
                add(2, 'reconciliation-open', f'Open claim reconciliation: {record["id"]}',
                    f"Claim {claim.get('id')} has an open reconciliation: "
                    f"{reconciliation.get('note', '')}",
                    [record['id']], 'Resolve with evidence and a note, or keep the '
                    'disagreement explicitly open.')
        reconciliation = record.get('reconciliation') or {}
        if reconciliation.get('status') == 'open':
            add(2, 'reconciliation-open', f'Open reconciliation: {record["id"]}',
                reconciliation.get('note') or 'This record has an open reconciliation.', [record['id']],
                'Compare the readings, record the decision and its evidence.')

    for update in pending_updates(root):
        record_id = update.get('record_id', '')
        summary['staged_updates'] += 1
        changes = describe(update, rows.get(record_id))
        add(2, 'staged-update', f'Staged update: {record_id}',
            '; '.join(changes) or 'A staged field change is awaiting review.',
            [record_id] if record_id else [],
            'Review the staged change with the ordinary approval command.')

    for record in records:
        if record.get('review_status') != 'pending':
            continue
        summary['pending_proposals'] += 1
        add(3, 'pending-proposal',
            f"Pending {record.get('type', 'record')}: {record.get('title', record['id'])}",
            f"{record['id']} is a pending public proposal; it has not been approved.",
            [record['id']],
            'Read the source and evidence; approve, reject or ask for a change; never '
            'approve your own contribution.')

    for record in records:
        if record.get('type') != 'experiment' or not record.get('observed'):
            continue
        if record.get('result') in (None, '', 'incomplete'):
            continue
        stamp = max([parsed for parsed in (
            _as_date(record.get('updated_at')), _as_date(record.get('captured_at')))
            if parsed] or [None])
        recent = stamp is not None and stamp >= since_date
        if recent:
            add(2, 'new-observation', f'New observation: {record["id"]}',
                f"Result {record.get('result')}: {record['observed']}",
                [record['id']],
                'Read the observation; propose a transferable lesson or next experiment '
                'with its limitations. Do not turn an incomplete check into a result.')

    for record in records:
        if record.get('review_status') != 'approved' or record.get('needs_review') is True:
            continue
        latest = _latest_review(record)
        if latest is None or latest >= stale_before:
            continue
        add(4, 'stale-reviewed', f'Stale reviewed record: {record["id"]}',
            f"Last review or update {latest.isoformat()} is older than {stale_days} days; "
            'this is stale, not necessarily false.',
            [record['id']],
            'Re-check the source revision and the claim; update the record, note why it '
            'is unchanged, or leave it stale visibly.')

    items.sort(key=lambda item: (item['priority'], KIND_ORDER.get(item['kind'], 99),
                                 item['title'].lower()))
    total = len(items)
    if limit is not None:
        items = items[:max(0, limit)]
    report = {
        'generated_at': current.isoformat(), 'since': since_date.isoformat(),
        'stale_days': stale_days, 'total': total, 'items': items,
        'summary': summary,
    }
    return report


def render(report):
    """Markdown for a maintainer. It is a review list, not a queue of automatic actions."""
    lines = [f"# Maintenance review — {report['generated_at']}", '',
             'Read-only. No record, source state, review or publication was changed. '
             'Choose a few useful items; a person decides.', '']
    if not report['items']:
        lines += ['Nothing needs action from these signals today.', '']
    for index, item in enumerate(report['items'], 1):
        lines.append(f"## {index}. [{PRIORITY_LABELS.get(item['priority'], item['priority'])}] "
                     f"{item['title']}")
        lines += ['', item['why'], '']
        if item['records']:
            labels = []
            for record in item['records']:
                if record.get('url'):
                    labels.append(f"[{record['id']}]({record['url']})")
                else:
                    labels.append(f"`{record['id']}`")
            lines.append('Records: ' + ', '.join(labels))
        if item['links']:
            lines.append('Existing references: ' + ' · '.join(
                f'<{link}>' for link in item['links']))
        if item['action']:
            lines.append('Next: ' + item['action'])
        lines.append('')
    summary = report.get('summary') or {}
    if summary:
        lines.append('Other checked and omitted: '
                     + ', '.join(f'{key}={value}' for key, value in sorted(summary.items()))
                     + '.')
        lines.append('A changed source is a review task, not a finding; unavailable is '
                     'not removed; stale is not false.')
        lines.append('')
    if report['total'] > len(report['items']):
        lines.append(f"Showing {len(report['items'])} of {report['total']} items; "
                     'rerun with a larger limit or narrow the scope.')
    return '\n'.join(lines).rstrip() + '\n'
