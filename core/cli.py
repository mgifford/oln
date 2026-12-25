"""Command line operations.

Kept import-safe (no work at import time) so tests can call main() directly.
"""
import argparse, json, os, random, re, sys
from pathlib import Path

from .model import (ROOT, ID_RE, TYPES, iter_records, normalise_url,
                    record_file, safe_url, load, slug, today, write_record)
from .events import current_event, load_events, set_current
from .validate import validate_tree, validate_record

# What kind of review decision was made. Recorded on the review_history entry so that
# mechanical decisions can be sampled later instead of re-read now.
REVIEW_CLASSES = ('full', 'mechanical', 'batch-publication', 'editorial')


def url_slug(url):
    from urllib.parse import urlsplit
    parts = urlsplit(url)
    tail = [seg for seg in parts.path.split('/') if seg]
    base = tail[-1] if tail else (parts.hostname or '')
    base = re.sub(r'\.(html?|php|md|json|aspx?)$', '', base)
    return slug(base) if base else 'record'


def unique_id(root, base):
    existing = {r.get('id') for _, r, _e in iter_records(root) if isinstance(r, dict)}
    candidate, n = base, 2
    while candidate in existing:
        candidate = f'{base}-{n}'
        n += 1
    return candidate


def find_record(root, record_id):
    matches = [(p, r) for p, r, _e in iter_records(root)
               if isinstance(r, dict) and r.get('id') == record_id]
    return matches


def _new_record(root, kind, title, summary='', topics=None, sources=None):
    record = {
        'id': unique_id(root, slug(title) if title else 'record'),
        'type': kind,
        'title': title or 'Untitled',
        'summary': summary or '',
        'topics': topics or [],
        'visibility': 'public',
        'review_status': 'pending',
        'captured_at': today(),
        'sources': sources or [],
        'evidence': [],
    }
    return record


def _duplicate_source(root, url):
    wanted = normalise_url(url)
    for _, record, _e in iter_records(root):
        if not isinstance(record, dict):
            continue
        for source in record.get('sources', []) or []:
            if isinstance(source, dict) and safe_url(source.get('url')) \
                    and normalise_url(source['url']) == wanted:
                return record.get('id')
    return None


def cmd_capture(root, args):
    """Capture a URL. Private by default; --public writes a pending public record."""
    if not safe_url(args.url):
        print('error: URL must be an absolute http(s) URL', file=sys.stderr)
        return 2
    existing = _duplicate_source(root, args.url)
    if existing:
        print(f'Already recorded as {existing!r}; not creating a duplicate.')
        return 1
    event = getattr(args, 'event', '') or current_event(root)

    if not args.public:
        from .notes import create_draft, list_drafts
        cfg = load(root / 'config/node.json')
        for draft in list_drafts(root, cfg):
            if args.url in (draft['meta'].get('sources') or []):
                print(f'Already drafted as {draft["id"]!r}; not creating a duplicate.')
                return 1
        draft_id, path = create_draft(
            root, args.title or url_slug(args.url).replace('-', ' '),
            sources=[args.url], topics=args.topic, public_summary=args.why or '',
            kind=args.type, cfg=cfg, event=event)
        print(f'Captured {path.relative_to(root)} (private draft, not committed).')
        print('Edit it, then promote the part that is safe to publish:')
        print(f'  python3 scripts/oln.py promote {draft_id}')
        return 0

    base = args.id or url_slug(args.url)
    if not ID_RE.fullmatch(base):
        print('error: --id must match [a-z0-9][a-z0-9-]*', file=sys.stderr)
        return 2
    record = _new_record(root, args.type, args.title or url_slug(args.url).replace('-', ' '),
                         args.why or '', args.topic, [{'url': args.url}])
    if event:
        record['event'] = event
    record['id'] = unique_id(root, base)
    if args.title:
        record['title'] = args.title
    path = root / 'knowledge' / f'{record["id"]}.json'
    write_record(path, record)
    print(f'Created {path.relative_to(root)} (pending, public).')
    print('This record is committed to the public repository. Pending records are not '
          'published on the site, but they are public in git; use draft for anything that '
          'should stay private.')
    print('Next: add a summary with --why or by editing the file, then approve it.')
    return 0


def _cmd_reflective(root, args, kind):
    sources = [{'url': args.source}] if args.source else []
    if args.source and not safe_url(args.source):
        print('error: --source must be an absolute http(s) URL', file=sys.stderr)
        return 2
    record = _new_record(root, kind, args.title, args.summary or '', args.topic, sources)
    event = getattr(args, 'event', '') or current_event(root)
    if event:
        record['event'] = event
    outcome = getattr(args, 'outcome', '')
    if outcome:
        record['outcome'] = outcome
    if kind == 'experiment':
        for key in ('question', 'hypothesis', 'method', 'expected', 'observed',
                    'limitations', 'result'):
            value = getattr(args, key, '')
            if value:
                record[key] = value
    if args.notes:
        record['notes'] = args.notes
    path = root / 'knowledge' / f'{record["id"]}.json'
    write_record(path, record)
    print(f'Created {path.relative_to(root)} ({kind}, pending, public).')
    return 0


def _reviewer(args):
    """The person making a review decision, or None after saying why one is needed."""
    name = (args.reviewer or os.environ.get('OLN_REVIEWER', '')).strip()
    if not name:
        print('error: name the reviewer with --reviewer or $OLN_REVIEWER; the review '
              'history must record who decided', file=sys.stderr)
    return name or None


def cmd_approve(root, args):
    ids, is_update = _approve_targets(root, args)
    if ids is None:
        return 2
    if not ids:
        return 0 if is_update else 2
    if is_update:
        return _apply_staged(root, ids, args)
    return _publish_records(root, ids, args)


def _approve_targets(root, args):
    """(record ids, is_update) for one approve call, or (None, False) on a usage error."""
    ids = list(getattr(args, 'id', None) or [])
    if getattr(args, 'staged', False):
        if ids:
            print('error: --staged applies every pending update; do not also name ids',
                  file=sys.stderr)
            return None, False
        from .updates import load_updates
        ids = sorted(u['record_id'] for u in load_updates(root)
                     if u.get('status') == 'pending')
        if not ids:
            print('No staged updates.')
            return [], True
        return ids, True
    if not ids:
        print('error: name one or more record ids, or use --staged', file=sys.stderr)
        return None, False
    return ids, args.update


def _apply_staged(root, ids, args):
    from .updates import apply_update, load_update, load_updates
    reviewer = _reviewer(args)
    if not reviewer:
        return 2
    for record_id in ids:
        if load_update(root, record_id) is not None:
            continue
        print(f'error: no staged update for {record_id!r}', file=sys.stderr)
        staged = sorted(u['record_id'] for u in load_updates(root)
                        if u.get('status') in ('pending', 'stale'))
        if staged:
            print('staged updates exist for: ' + ', '.join(staged), file=sys.stderr)
            print('those are record ids, not pull-request numbers; '
                  '`python3 scripts/oln.py updates` prints each one', file=sys.stderr)
        else:
            print('nothing is staged in this checkout; check that you are on the branch '
                  'that has them (usually main, after a pull)', file=sys.stderr)
        return 1
    if not args.yes:
        if len(ids) == 1:
            prompt = f'Apply the staged update to {ids[0]}? [yes/no]: '
        else:
            print(f'Applying {len(ids)} staged updates:')
            for record_id in ids:
                print(f'  {record_id}')
            prompt = f'Apply all {len(ids)} staged updates? [yes/no]: '
        if input(prompt).strip().lower() != 'yes':
            return 1
    failed = 0
    for record_id in ids:
        summary, errors = apply_update(root, record_id, reviewer=reviewer, note=args.note,
                                       review_class=getattr(args, 'review_class', '') or '')
        for message in errors:
            print(f'error: {message}', file=sys.stderr)
        if errors:
            failed += 1
            continue
        print(f'Applied the staged update to {record_id}:')
        for line in summary:
            print(f'  {line}')
    return 1 if failed else 0


def _publish_records(root, ids, args):
    prepared = []
    for record_id in ids:
        matches = find_record(root, record_id)
        if len(matches) != 1:
            print(f'error: expected exactly one record with id {record_id!r}', file=sys.stderr)
            return 1
        path, record = matches[0]
        errors, warnings = validate_record(record)
        if errors:
            for message in errors:
                print(f'error: {message}', file=sys.stderr)
            return 1
        if record.get('visibility') != 'public':
            print('error: only public records can be approved for publication', file=sys.stderr)
            return 1
        if not str(record.get('summary', '')).strip():
            print('error: add a summary describing what this record claims', file=sys.stderr)
            return 1
        prepared.append((record_id, path, record, warnings))
    reviewer = _reviewer(args)
    if not reviewer:
        return 2
    if not args.yes:
        if len(ids) == 1:
            prompt = ('Publish as a listing without a full human review, labelled '
                      '"Not yet reviewed" [yes/no]: '
                      if getattr(args, 'needs_review', False) else
                      'Confirm source, accuracy, licensing and public sharing review [yes/no]: ')
        else:
            label = ' as a listing (not yet reviewed)' \
                if getattr(args, 'needs_review', False) else ''
            print(f'Publishing {len(ids)} records{label}:')
            for record_id, _path, _record, _warnings in prepared:
                print(f'  {record_id}')
            prompt = f'Publish all {len(ids)} records? [yes/no]: '
        if input(prompt).strip().lower() != 'yes':
            return 1
    for record_id, path, record, warnings in prepared:
        record['review_status'] = 'approved'
        record['updated_at'] = today()
        entry = {'status': 'approved', 'at': today(), 'by': reviewer, 'note': args.note or ''}
        if getattr(args, 'review_class', None):
            entry['class'] = args.review_class
        if getattr(args, 'needs_review', False):
            record['needs_review'] = True
            entry['needs_review'] = True
        elif record.pop('needs_review', None):
            entry['needs_review'] = False
        record.setdefault('review_history', []).append(entry)
        write_record(path, record)
        for message in warnings:
            print(f'warning: {message}', file=sys.stderr)
        label = ' (listed; not yet reviewed)' if record.get('needs_review') else ''
        print(f'Approved {record_id}{label}.')
    return 0


def cmd_review(root, args):
    from .updates import describe, pending_updates
    pending = [(p, r) for p, r, _e in iter_records(root)
               if isinstance(r, dict) and r.get('visibility') == 'public'
               and r.get('review_status') == 'pending']
    updates = pending_updates(root)
    needing = [(p, r) for p, r, _e in iter_records(root)
               if isinstance(r, dict) and r.get('review_status') == 'approved'
               and r.get('needs_review') is True]
    print(f'Review status: {len(needing)} listed without a recorded human review '
          f'(optional); {len(pending)} unpublished; '
          f'{len(updates)} staged update(s) awaiting a decision.')
    if needing:
        print('Reviewing them is optional. Listing does not require a review or a cleared '
              'queue.')
        if getattr(args, 'all', False):
            print('Listed without a recorded human review:')
            print('  ' + ', '.join(sorted(str(r.get('id', '')) for _p, r in needing)))
        sample = getattr(args, 'sample', 0)
        if sample:
            if sample < 1:
                print('error: --sample must be a positive integer', file=sys.stderr)
                return 2
            chosen = sorted(needing, key=lambda item: str(item[1].get('id', '')))
            seed = getattr(args, 'seed', '') or today()
            count = min(sample, len(chosen))
            chosen = random.Random(seed).sample(chosen, count)
            print(f'Sample of {count} (seed {seed!r}):')
            for _path, record in chosen:
                sources = len(record.get('sources') or [])
                date = record.get('captured_at') or 'undated'
                print(f'- {record.get("id", "")}: {record.get("title", "")} '
                      f'[{record.get("type", "record")}, {sources} source(s), '
                      f'captured {date}]')
        elif not getattr(args, 'all', False):
            print('  python3 scripts/oln.py review --sample 5   # read a few, opt in')
            print('  python3 scripts/oln.py review --all         # list every id')
    if pending:
        print(f'{len(pending)} public record(s) pending review:')
        for _path, record in pending:
            has_summary = 'summary' if str(record.get('summary', '')).strip() else 'NO SUMMARY'
            print(f'- {record.get("id")}: {record.get("title")} '
                  f'[{record.get("type")}, {len(record.get("sources", []) or [])} source(s), '
                  f'{has_summary}]')
    if updates:
        print(f'{len(updates)} staged update(s) to published records:')
        for update in updates:
            record_path = record_file(root, update['record_id'])
            record = (json.loads(record_path.read_text(encoding='utf-8'))
                      if record_path else {})
            state = update.get('status', 'pending')
            label = f'[{state}]' if state != 'pending' else ''
            print(f'- {update["record_id"]}: {record.get("title", "")} {label}'
                  f' (from {update.get("origin", "unknown")})')
            for line in describe(update, record):
                print(f'    {line}')
    if needing:
        print('\nRecord a full human review with: python3 scripts/oln.py approve <id> '
              '--reviewer "<name>" --note "what you checked"')
        print('That clears the "not yet reviewed" label; it does not mark the record verified.')
    elif pending:
        print('\nApprove a record with: python3 scripts/oln.py approve <id>')
    if updates:
        print('Apply a staged update with: python3 scripts/oln.py approve <id> --update')
    return 1 if args.strict and (pending or updates) else 0


def cmd_review_log(root, args):
    """Review decisions by class, so a sample can be read later instead of everything now."""
    entries = []
    for _path, record, _event in iter_records(root):
        if not isinstance(record, dict):
            continue
        unread = record.get('needs_review') is True
        for entry in record.get('review_history') or []:
            if not isinstance(entry, dict):
                continue
            entries.append((str(entry.get('at', '')), record.get('id', ''),
                            entry.get('class') or 'full', entry.get('by', ''),
                            entry.get('note', ''), unread))
    if getattr(args, 'review_class', None):
        entries = [entry for entry in entries if entry[2] == args.review_class]
    if args.since:
        entries = [entry for entry in entries if entry[0] >= args.since]
    if not entries:
        print('No review decisions match.')
        return 0
    counts = {}
    unread = set()
    for entry in entries:
        counts[entry[2]] = counts.get(entry[2], 0) + 1
        if entry[5]:
            unread.add(entry[1])
    print('Review decisions by class:')
    for name in REVIEW_CLASSES:
        if counts.get(name):
            print(f'  {name:18} {counts[name]}')
    for name in sorted(set(counts) - set(REVIEW_CLASSES)):
        print(f'  {name:18} {counts[name]}')
    if unread:
        print(f'  {len(unread)} record(s) among these still without a recorded human review')
    entries.sort(reverse=True)
    shown = entries[:max(args.limit, 0)]
    print(f'\nMost recent {len(shown)} of {len(entries)}:')
    for at, record_id, name, by, note, still_unread in shown:
        print(f'  {at}  {record_id:44} {name:18} {by:16} '
              f'{"unread" if still_unread else "read"}')
        if note:
            print(f'      {note}')
    return 0


def cmd_validate(root, args):
    errors, warnings = validate_tree(root)
    for message in warnings:
        print(f'warning: {message}', file=sys.stderr)
    for message in errors:
        print(f'error: {message}', file=sys.stderr)
    valid = sum(1 for _ in iter_records(root))
    print(f'{valid} record(s) checked: {len(errors)} error(s), {len(warnings)} warning(s).')
    return 1 if errors else 0


def cmd_sources(root, args):
    from .sources import load_registry, load_state
    entries = load_registry(root)
    state = load_state(root).get('sources', {})
    if not entries:
        print('No config/sources.json in this node.')
        return 0
    print(f'{len(entries)} configured source(s). Registry and detected revisions; '
          'nothing is imported automatically.')
    for entry in entries:
        tracked = state.get(entry['id'], {})
        detected = tracked.get('detected')
        reviewed = tracked.get('reviewed')
        if not entry.get('enabled', True):
            mark = 'disabled'
        elif not detected:
            mark = 'not checked'
        elif reviewed == detected:
            mark = 'reviewed'
        else:
            mark = 'CHANGED'
        print(f'- {entry["id"]}: {entry.get("type")} [{mark}] {entry["url"]}')
    return 0


def cmd_collections(root, args):
    from .collections import load_registry, load_state, record_collections
    entries = load_registry(root)
    if not entries:
        print('No config/collections.json in this node.')
        return 0
    rows = [record for _path, record, error in iter_records(root)
            if error is None and isinstance(record, dict)]
    print(f'{len(entries)} external collection(s). Registry metadata and discovery state; '
          'nothing is imported or published automatically.')
    for entry in entries:
        state = load_state(root, entry['id'])
        members = [record['id'] for record in rows
                   if entry['id'] in record_collections(record, entries)]
        print(f"- {entry['id']}: {entry.get('name', '')} "
              f"[{entry.get('review_status', 'pending')}] {entry.get('url', '')}")
        print(f"  last successful discovery: {state.get('last_success') or 'never'}; "
              f"last attempt: {state.get('last_attempt') or 'never'}; "
              f"last change: {state.get('last_change') or 'never'}; "
              f"upstream entries: {len(state.get('entries') or {})}; "
              f"OLN records: {len(members)}")
        if state.get('last_error'):
            print(f"  last error: {state['last_error']}")
    return 0


def cmd_discover_collection(root, args):
    from .collections import (discover, load_registry, needs_review, report_text,
                              validate_collections)
    entries = load_registry(root)
    errors = validate_collections(entries)
    if errors:
        for message in errors:
            print(f'error: {message}', file=sys.stderr)
        return 2
    wanted = list(args.id or [])
    known = {entry.get('id') for entry in entries}
    missing = [item for item in wanted if item not in known]
    if missing:
        for item in missing:
            print(f'error: no collection {item!r} in config/collections.json', file=sys.stderr)
        return 2
    results = discover(root, wanted or None, write=not args.dry_run)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        by_id = {entry.get('id'): entry for entry in entries}
        for result in results:
            print(report_text(result, by_id.get(result.get('collection'), {})))
    if args.dry_run:
        print('Dry run: state and reports not written.')
    return 1 if needs_review(results) else 0


def cmd_import_research_archive(root, args):
    from .ra_import import import_selection, write_import
    try:
        report, candidates = import_selection(
            root, args.directory, sources=args.source, points=args.point,
            facts=args.fact, questions=args.question, conflicts=args.conflict)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1
    if args.dry_run:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        print('Dry run: no record was written.')
        return 0
    written = write_import(root, report, candidates)
    report['created'] = written
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Imported {len(written)} pending proposal(s) from the Research Archive at "
              f"{report['upstream']['revision'][:12]}.")
        for identifier in written:
            print(f'  pending  {identifier}')
        for identifier in report['duplicates']:
            print(f'  duplicate {identifier}')
        for identifier in report['changed']:
            print(f'  changed   {identifier} (not overwritten)')
        for message in report['unknown'] + report['skipped']:
            print(f'  skipped   {message}')
        print('Nothing is published by this command: every imported record is pending review.')
    return 0


def cmd_check_reports(root, args):
    from .synthesis import check_path, main_paths, report as summarise
    problems = main_paths(root, args.paths, skip=('README.md',))
    result = summarise(problems)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for problem in problems:
            print(f"{problem['path']}:{problem['line']}: {problem['severity']}: "
                  f"{problem['message']}")
        print(f"REPORT PROBLEMS: {result['errors']} error(s), "
              f"{result['warnings']} warning(s)")
        print('Structural checks only: they do not establish that a report is true.')
    if result['errors'] or (args.strict and result['warnings']):
        return 1
    return 0


def cmd_claim_review(root, args):
    from .claim_review import add_review
    reviewer = args.reviewer or os.environ.get('OLN_REVIEWER', '')
    if not reviewer:
        print('error: name the reviewer with --reviewer or $OLN_REVIEWER; an anonymous review '
              'cannot be weighed', file=sys.stderr)
        return 2
    try:
        result = add_review(root, args.record, args.claim, args.status, args.method,
                            reviewer, note=args.note, independent=args.independent,
                            limitations=args.limitations,
                            source_revision=args.source_revision,
                            question=args.question, reason=args.reason,
                            visibility=args.visibility)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1
    where = ('staged as an update to the published record; a person must approve it with '
             '`approve <id> --update`' if result['staged']
             else 'recorded on the pending record')
    print(f"Claim review {result['review']['status']} recorded for "
          f"{args.record}#{args.claim}; {where}.")
    if args.method == 'ai-assisted':
        print('Note: an AI-assisted review is not independent verification of correctness; '
              'the record says so.')
    return 0


def cmd_review_packet(root, args):
    from .claim_review import markdown, packet
    try:
        pkt = packet(root, args.record, args.claim,
                     include_private=args.include_private,
                     include_prior=args.include_prior)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1
    print(json.dumps(pkt, indent=2, ensure_ascii=False) if args.json else markdown(pkt))
    return 0


def cmd_revalidate(root, args):
    from .revalidation import collect, run, write_report
    now = today()
    if args.dry_run:
        items, skipped = collect(root, record_id=args.record or None,
                                 include_pending=args.include_pending,
                                 only_due=not args.force, now=now)
        print(f"{len(items)} evidence item(s) would be checked; "
              f"skipped {skipped['private']} private, {skipped['unapproved']} unapproved, "
              f"{skipped['not_due']} not due, {skipped['unsafe_url']} with an unsafe URL. "
              f"No request was made.")
        return 0
    report = run(root, record_id=args.record or None,
                 include_pending=args.include_pending, only_due=not args.force,
                 now=now, max_items=args.max or None)
    path = write_report(root, report, args.report or None)
    print(f"Checked {report['checked']} evidence item(s) from distinct sources.")
    if report['counts']:
        for state, count in sorted(report['counts'].items()):
            print(f"  {state}: {count}")
    if report['affected_claims']:
        print(f"{len(report['affected_claims'])} claim(s) now need review; "
              f"the evidence itself is unchanged in the record.")
    print(f"Report: {path}")
    print('A temporary failure is not a change. Review flags; do not rewrite evidence in place.')
    return 0


def cmd_check_sources(root, args):
    from .sources import check, report_text
    try:
        report = check(root, dry_run=args.dry_run, diffs=not args.no_diff)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    titles = {r['id']: r.get('title', '') for _, r, _e in iter_records(root)
              if isinstance(r, dict) and r.get('id')}
    print(report_text(report, titles))
    if args.dry_run:
        print('Dry run: state not written.')
    needs_review = bool(report['changed'] or report['new'] or report['errors'])
    return 1 if needs_review else 0


def cmd_review_source(root, args):
    from .sources import review
    for record_id in args.record:
        if len(find_record(root, record_id)) != 1:
            print(f'error: no single record {record_id!r}', file=sys.stderr)
            return 2
    reviewer = _reviewer(args)
    if not reviewer:
        return 2
    try:
        entry = review(root, args.id, reviewer=reviewer, note=args.note,
                       force=args.force, records=args.record or None)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1
    print(f'Marked {args.id} reviewed at {entry["reviewed"]} on {entry["reviewed_at"]}.')
    return 0


def cmd_changes(root, args):
    from .sources import pending_review
    pending = pending_review(root)
    if not pending:
        print('No tracked source has changed since its last review.')
        return 0
    titles = {r['id']: r.get('title', '') for _, r, _e in iter_records(root)
              if isinstance(r, dict) and r.get('id')}
    print(f'{len(pending)} source(s) changed or never reviewed:')
    for source_id, entry in pending:
        affected = ', '.join(record_id + (f' ({titles[record_id]})'
                                          if record_id in titles else '')
                             for record_id in entry.get('affects', []))
        suffix = f'  -> affects: {affected}' if affected else ''
        print(f'- {source_id}: reviewed {entry.get("reviewed") or "never"}, '
              f'detected {entry.get("detected")}{suffix}')
    print('\nReview one with: python3 scripts/oln.py review-source <id>')
    return 1 if args.strict else 0


def cmd_reflect(root, args):
    """Deterministic inventory since a date. Not an interpretation, not synthesis."""
    import json as _json
    from datetime import date, timedelta
    from .notes import list_drafts
    from .sources import load_state
    from .updates import describe, pending_updates

    since = args.since or (date.today() - timedelta(days=7)).isoformat()
    cfg = load(root / 'config/node.json')
    records = [r for _p, r, _e in iter_records(root) if isinstance(r, dict)]
    new = [r for r in records if (r.get('captured_at') or '') >= since]
    touched = [r for r in records if (r.get('updated_at') or '') >= since
               and (r.get('captured_at') or '') < since]
    questions = [r for r in records if r.get('type') == 'question'
                 and r.get('question_status', 'open') in ('open', 'testing')]
    experiments = [r for r in records if r.get('type') == 'experiment'
                   and r.get('result', 'incomplete') in ('incomplete', 'inconclusive')]
    staged = pending_updates(root)
    changed = [(source_id, entry) for source_id, entry in
               load_state(root).get('sources', {}).items()
               if (entry.get('detected_at') or '') >= since
               and entry.get('reviewed') != entry.get('detected')]
    drafts = [d for d in list_drafts(root, cfg) if not d['meta'].get('published_as')]

    payload = {
        'since': since,
        'captured': [{'id': r['id'], 'title': r.get('title', '')} for r in new],
        'updated': [{'id': r['id'], 'title': r.get('title', '')} for r in touched],
        'staged_updates': [{'record_id': u['record_id'],
                            'changes': describe(u)} for u in staged],
        'questions_open': [{'id': r['id'], 'title': r.get('title', ''),
                            'status': r.get('question_status', 'open')} for r in questions],
        'experiments_incomplete': [{'id': r['id'], 'title': r.get('title', ''),
                                    'result': r.get('result', 'incomplete')}
                                   for r in experiments],
        'sources_changed': [{'id': source_id, 'detected': entry.get('detected'),
                             'reviewed': entry.get('reviewed')}
                            for source_id, entry in changed],
        'drafts_unpromoted': [d['id'] for d in drafts],
    }

    lines = [f'# Reflection: {today()}', '', f'Inventory since {since}.', '']
    sections = (
        ('Captured', [f"- {r['id']}: {r.get('title', '')}" for r in new]),
        ('Updated', [f"- {r['id']}: {r.get('title', '')}" for r in touched]),
        ('Staged updates awaiting review',
         [f"- {u['record_id']}: " + '; '.join(describe(u)) for u in staged]),
        ('Questions open or testing',
         [f"- {r['id']} [{r.get('question_status', 'open')}]: {r.get('title', '')}"
          for r in questions]),
        ('Experiments incomplete',
         [f"- {r['id']} [{r.get('result', 'incomplete')}]: {r.get('title', '')}"
          for r in experiments]),
        ('Sources changed and not yet reviewed',
         [f"- {source_id}: {entry.get('reviewed') or 'never'} -> {entry.get('detected')}"
          for source_id, entry in changed]),
        ('Drafts not promoted', [f"- {d['id']}: {d['title']}" for d in drafts]),
    )
    for heading, items in sections:
        lines.append(f'## {heading}')
        lines.extend(items or ['Nothing.'])
        lines.append('')
    lines.append('This is an inventory, not an interpretation. It does not claim anything was learned.')

    text = '\n'.join(lines)
    if args.json:
        path = Path(root) / args.json
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_json.dumps(payload, indent=2, ensure_ascii=False) + '\n',
                        encoding='utf-8')
        print(f'Reflection written to {args.json}')
    if args.write:
        path = Path(root) / args.write
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + '\n', encoding='utf-8')
        print(f'Reflection written to {args.write}')
    if not args.write and not args.json:
        print(text)
    return 0


def cmd_maintain(root, args):
    """Read-only review list from existing maintenance signals."""
    import json as _json
    from .maintenance import collect, render
    report = collect(root, since=args.since or None, stale_days=args.stale_days,
                     limit=args.limit)
    text = render(report)
    if args.json:
        path = Path(root) / args.json
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                        encoding='utf-8')
        print(f'Maintenance list written to {args.json}')
    if args.write:
        path = Path(root) / args.write
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        print(f'Maintenance list written to {args.write}')
    if not args.write and not args.json:
        print(text, end='')
    return 0


def cmd_doctor(root, args):
    records = [r for _, r, _e in iter_records(root) if isinstance(r, dict)]
    by_status, by_type = {}, {}
    for record in records:
        by_status[record.get('review_status')] = by_status.get(record.get('review_status'), 0) + 1
        by_type[record.get('type')] = by_type.get(record.get('type'), 0) + 1
    errors, warnings = validate_tree(root)
    print(f'Records: {len(records)} ({", ".join(f"{k}: {v}" for k, v in sorted(by_status.items())) or "none"})')
    print(f'Types: {", ".join(f"{k}: {v}" for k, v in sorted(by_type.items())) or "none"}')
    print(f'Validation: {len(errors)} error(s), {len(warnings)} warning(s)')
    network = root / 'config/network.json'
    peers = load(network).get('peers', []) if network.exists() else []
    from .updates import pending_updates
    print('Scopes: ' + ', '.join(
        f'{scope}: {sum(1 for r in records if r.get("visibility", "public") == scope)}'
        for scope in ('public', 'team', 'private')))
    print(f'Staged updates: {len(pending_updates(root))}')
    print(f'Configured peers: {len(peers)} (exchange bundles with federate-export and '
          'federate-import)')
    return 1 if errors else 0



def cmd_draft(root, args):
    import hashlib
    from .notes import create_draft, read_draft, render_draft
    cfg = load(root / 'config/node.json')
    title = (args.title or '').strip()
    handoff = None
    if args.from_handoff:
        source = Path(args.from_handoff).expanduser()
        if not source.is_file():
            print(f'error: no handoff file at {source}', file=sys.stderr)
            return 2
        text = source.read_text(encoding='utf-8', errors='replace')
        if len(text) > 1_000_000:
            print('error: handoff is larger than 1 MB; point at it instead', file=sys.stderr)
            return 2
        if not title:
            import re
            heading = re.search(r'^#\s+(.+)$', text, re.M)
            if heading:
                title = heading.group(1).strip()
            else:
                stem = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', source.stem)
                title = (stem.replace('-', ' ').strip().capitalize() or source.stem)
        handoff = (source, hashlib.sha256(text.encode('utf-8')).hexdigest()[:16])
    if not title:
        print('error: give a title, or a handoff with a heading', file=sys.stderr)
        return 2
    draft_id, path = create_draft(root, title, sources=args.source,
                                  topics=args.topic, public_summary=args.summary,
                                  kind=args.type, cfg=cfg,
                                  event=(args.event if handoff
                                         else getattr(args, 'event', '') or current_event(root)))
    if handoff:
        draft = read_draft(root, draft_id, cfg)
        if (args.title or '').strip():
            draft['meta']['public_title'] = title
        draft['meta']['handoff'] = str(handoff[0])
        draft['meta']['handoff_sha256'] = handoff[1]
        draft['body'] = (f'Handoff: {handoff[0]}\nsha256: {handoff[1]}\n\n'
                         + draft['body'])
        path.write_text(render_draft(draft), encoding='utf-8')
    print(f'Created local draft {path.relative_to(root)} (not public, not committed).')
    if handoff:
        print(f'Linked handoff {handoff[0]} (sha256 {handoff[1]}).')
        print('The handoff stays local. Check public_title before promotion.')
        if not draft['meta'].get('public_title'):
            print('Add public_title: above ## Context in the draft before promoting.')
    print('Fill in the detail, then promote the parts that are safe to publish.')
    print('Review the title, metadata, public_summary and ## Public notes before promotion.')
    return 0


def cmd_drafts(root, args):
    from .notes import list_drafts
    cfg = load(root / 'config/node.json')
    drafts = list_drafts(root, cfg)
    if not drafts:
        print('No local drafts. Create one with: python3 scripts/oln.py draft "Title"')
        return 0
    for draft in drafts:
        state = draft['meta'].get('published_as')
        state = f'published as {state}' if state else 'local only'
        summary = 'has public summary' if draft['meta'].get('public_summary') else 'NO public summary'
        print(f'- {draft["id"]}: {draft["title"]} [{state}, {summary}]')
    return 0


def cmd_promote(root, args):
    from .notes import promote
    cfg = load(root / 'config/node.json')
    record_id, errors = promote(root, args.id, cfg)
    for message in errors:
        print(f'error: {message}', file=sys.stderr)
    if errors:
        return 1
    print(f'Promoted {args.id} to public record {record_id!r} (pending review).')
    print(f'Approve it with: python3 scripts/oln.py approve {record_id}')
    return 0


def cmd_drift(root, args):
    from .notes import drift
    cfg = load(root / 'config/node.json')
    findings = drift(root, cfg)
    if not findings:
        print('No divergence between local drafts and their public records.')
        return 0
    for draft_id, reason in findings:
        print(f'- {draft_id}: {reason}')
    return 1 if args.strict else 0



def cmd_import(root, args):
    from .importer import plan, apply, report
    try:
        def load_map(value):
            return json.loads(Path(value).read_text(encoding='utf-8')) if value else {}

        topics_map = load_map(args.topics_file)
        ids_map = load_map(args.ids_file)
        summaries_map = load_map(args.summaries_file)
        result = plan(root, args.path, prefix=args.prefix, kind=args.type,
                      topics=args.topic, excludes=args.exclude, reason=args.reason,
                      topics_map=topics_map, ids_map=ids_map,
                      summaries_map=summaries_map,
                      event=args.event)
    except (OSError, ValueError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    applied = None
    if not args.dry_run:
        applied = apply(root, result)
    print(report(result, applied))
    if args.dry_run:
        print('Dry run: nothing written.')
    return 0



def cmd_check_links(root, args):
    from .links import check, report, failures, blocked, write_json
    result = check(root, record_id=args.record, timeout=args.timeout, workers=args.workers)
    print(report(result, include_blocked=args.include_blocked))
    if args.json:
        write_json(result, Path(root) / args.json if not Path(args.json).is_absolute()
                   else Path(args.json))
        print(f'Report written to {args.json}')
    failing = failures(result)
    if args.strict and blocked(result):
        failing = dict(failing, **blocked(result))
    return 1 if failing else 0



def cmd_event(root, args):
    from .events import set_summary
    events = load_events(root)
    if args.summary:
        pass
    elif args.id:
        try:
            current = set_current(root, args.id)
        except ValueError as exc:
            print(f'error: {exc}', file=sys.stderr)
            return 2
        print(f'Current event is now {current}.')
    if args.summary:
        event_id = args.id or current_event(root)
        matches = find_record(root, args.summary)
        if len(matches) != 1:
            print(f'error: no single record {args.summary!r}', file=sys.stderr)
            return 2
        record = matches[0][1]
        if record.get('event') != event_id:
            print(f'error: {args.summary!r} is not tagged with event {event_id!r}; '
                  f'tag it first', file=sys.stderr)
            return 2
        set_summary(root, event_id, args.summary)
        print(f'{args.summary} is now the summary for {event_id}.')
    current = current_event(root)
    if not events:
        print('No config/events.json in this node.')
        return 0
    for event_id, event in events.items():
        marker = '*' if event_id == current else ' '
        print(f'{marker} {event_id}: {event.get("name", "")} ({event.get("start", "")} to '
              f'{event.get("end", "")}, {event.get("location", "")})')
    print('\nSet one with: python3 scripts/oln.py event <id>')
    return 0


def cmd_attach(root, args):
    from .media import image_size, safe_name, strip_metadata
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: expected exactly one record with id {args.id!r}', file=sys.stderr)
        return 1
    path, record = matches[0]
    source = Path(args.file)
    if not source.is_file():
        print(f'error: {args.file} is not a file', file=sys.stderr)
        return 2
    if source.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.gif', '.webp'):
        print('error: only png, jpg, gif and webp images are accepted', file=sys.stderr)
        return 2
    alt = args.alt.strip()
    if not alt:
        print('error: --alt is required; a screenshot without a text alternative is not '
              'publishable', file=sys.stderr)
        return 2
    try:
        data, removed = strip_metadata(source.read_bytes())
    except ValueError as exc:
        print(f'error: {args.file} was not attached: {exc}', file=sys.stderr)
        return 2
    directory = root / 'media' / args.id
    directory.mkdir(parents=True, exist_ok=True)
    name = safe_name(source.stem) + source.suffix.lower()
    counter = 2
    while (directory / name).exists():
        name = f'{safe_name(source.stem)}-{counter}{source.suffix.lower()}'
        counter += 1
    destination = directory / name
    destination.write_bytes(data)
    if removed:
        print(f'Removed image metadata: {", ".join(removed)}.')
    if destination.stat().st_size > 2_000_000:
        print(f'warning: {destination.name} is {destination.stat().st_size // 1000} kB; '
              'compress it before publishing')
    width, height = image_size(destination)
    entry = {'path': f'media/{args.id}/{name}', 'alt': alt, 'added': today()}
    if width and height:
        entry['width'], entry['height'] = width, height
    if args.caption:
        entry['caption'] = args.caption
    if args.credit:
        entry['credit'] = args.credit
    record.setdefault('media', []).append(entry)
    write_record(path, record)
    print(f'Attached {entry["path"]} to {args.id}.')
    print('Review it for personal data before approval: screenshots can carry names, '
          'faces and patient information.')
    return 0



def cmd_tag_event(root, args):
    from .events import load_events
    events = load_events(root)
    if args.event not in events:
        print(f'error: {args.event!r} is not in config/events.json', file=sys.stderr)
        return 2
    changed = 0
    for record_id in args.ids:
        matches = find_record(root, record_id)
        if len(matches) != 1:
            print(f'warning: no single record {record_id!r}; skipped', file=sys.stderr)
            continue
        path, record = matches[0]
        record['event'] = args.event
        write_record(path, record)
        changed += 1
    print(f'Tagged {changed} record(s) with event {args.event}.')
    return 0



def cmd_photo(root, args):
    from .flickr import import_photo, ocr_available, read_photo
    cfg = load(root / 'config/node.json')
    event = args.event or current_event(root)
    failures = 0
    if not ocr_available() and not args.no_ocr:
        print('warning: tesseract is not installed, so no text will be read from the images',
              file=sys.stderr)
    for url in args.urls:
        try:
            if args.scan:
                read = read_photo(url, run_ocr=not args.no_ocr)
                text = read['text']
                print(f'{url}  {len(text)} characters')
                if text:
                    print('  ' + ' / '.join(text.splitlines()[:4])[:300])
                elif read['note']:
                    print('  ' + read['note'])
                continue
            read = read_photo(url, run_ocr=not args.no_ocr)
            if args.min_chars and len(read['text']) < args.min_chars:
                print(f'Skipped {url}: only {len(read["text"])} characters recognised '
                      f'(minimum {args.min_chars}).')
                continue
            draft_id, info = import_photo(root, url, event=event, title=args.title or '',
                                          topic=args.topic, run_ocr=not args.no_ocr,
                                          cfg=cfg, read=read)
        except (OSError, ValueError, RuntimeError) as exc:
            print(f'error: {url}: {exc}', file=sys.stderr)
            failures += 1
            continue
        print(f'Drafted {draft_id} from {url}')
        if info['text']:
            preview = ' / '.join(line for line in info['text'].splitlines()[:3])
            print(f'  read {len(info["text"])} characters: {preview[:160]}')
        elif info['note']:
            print(f'  {info["note"]}')
    if failures:
        print(f'{failures} photo(s) failed.', file=sys.stderr)
        return 1
    print('\nDrafts are private. Condense them with promote when something is worth sharing.')
    return 0



def cmd_reject(root, args):
    """Record a rejection, with the same history discipline as approval."""
    reviewer = _reviewer(args)
    if not reviewer:
        return 2
    if args.update:
        from .updates import reject_update
        try:
            reject_update(root, args.id, reviewer=reviewer, note=args.note)
        except ValueError as exc:
            print(f'error: {exc}', file=sys.stderr)
            return 1
        print(f'Discarded the staged update for {args.id}; the published record is unchanged.')
        return 0
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: expected exactly one record with id {args.id!r}', file=sys.stderr)
        return 1
    path, record = matches[0]
    if not args.yes:
        answer = input(f"Reject {args.id}? It stays out of every build. [yes/no]: ")
        if answer.strip().lower() != 'yes':
            return 1
    record['review_status'] = 'rejected'
    record['updated_at'] = today()
    record.setdefault('review_history', []).append({
        'status': 'rejected', 'at': today(), 'by': reviewer, 'note': args.note or '',
    })
    write_record(path, record)
    print(f'Rejected {args.id}. It is excluded from site/ and preview/.')
    return 0



def cmd_updates(root, args):
    from .updates import load_updates, describe, content_hash
    updates = load_updates(root)
    if not args.all:
        updates = [u for u in updates if u.get('status') in ('pending', 'stale')]
    if not updates:
        print('No staged updates.')
        return 0
    for update in updates:
        path = record_file(root, update['record_id'])
        record = json.loads(path.read_text(encoding='utf-8')) if path else {}
        status = update.get('status')
        # A pending update whose record moved on is refused at approval. Say so here, where
        # the list is read, rather than at the prompt.
        if status == 'pending' and record and content_hash(record) != update.get('base'):
            status = 'stale'
        print(f'{update["record_id"]} [{status}] '
              f'from {update.get("origin", "unknown")}, staged {update.get("created_at", "")}')
        for line in describe(update, record):
            print(f'  {line}')
    return 0



def cmd_questions(root, args):
    records = [r for _p, r, _e in iter_records(root)
               if isinstance(r, dict) and r.get('type') == 'question']
    if args.status:
        records = [r for r in records
                   if r.get('question_status', 'open') == args.status]
    if not records:
        print('No questions match.')
        return 0
    for record in records:
        print(f"- {record['id']} [{record.get('question_status', 'open')}] "
              f"{record.get('title', '')} "
              f"({len(record.get('sources', []) or [])} source(s))")
    return 0


def cmd_question_status(root, args):
    from .updates import stage
    if args.status not in ('open', 'testing', 'answered', 'abandoned'):
        print('error: status must be open, testing, answered or abandoned', file=sys.stderr)
        return 2
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: no single record {args.id!r}', file=sys.stderr)
        return 1
    path, record = matches[0]
    if record.get('type') != 'question':
        print(f'error: {args.id!r} is not a question', file=sys.stderr)
        return 1
    if record.get('review_status') == 'approved':
        stage(root, args.id, set_fields={'question_status': args.status},
              origin='editorial: question status')
        print(f'Staged question_status={args.status} for {args.id}.')
        print(f'Apply it with: python3 scripts/oln.py approve {args.id} --update')
        return 0
    record['question_status'] = args.status
    write_record(path, record)
    print(f'Set question_status={args.status} on {args.id}.')
    return 0



def cmd_reconcile(root, args):
    from .updates import stage
    if args.status not in ('open', 'converged', 'accepted-divergence'):
        print('error: status must be open, converged or accepted-divergence', file=sys.stderr)
        return 2
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: no single record {args.id!r}', file=sys.stderr)
        return 1
    path, record = matches[0]
    reconciliation = {'status': args.status, 'at': today(),
                      'by': args.by or os.environ.get('OLN_REVIEWER', 'unknown')}
    if args.note:
        reconciliation['note'] = args.note

    fields = {}
    if args.claim:
        claims = [dict(claim) for claim in record.get('claims') or []]
        target = next((claim for claim in claims if claim.get('id') == args.claim), None)
        if target is None:
            print(f'error: {args.id!r} has no claim {args.claim!r}', file=sys.stderr)
            return 1
        target['reconciliation'] = reconciliation
        fields['claims'] = claims
    else:
        fields['reconciliation'] = reconciliation

    where = f'claim {args.claim!r}' if args.claim else 'the record'
    if record.get('review_status') == 'approved':
        stage(root, args.id, set_fields=fields, origin='editorial: reconciliation')
        print(f'Staged reconciliation status={args.status} for {where} on {args.id}.')
        print(f'Apply it with: python3 scripts/oln.py approve {args.id} --update')
        return 0
    record.update(fields)
    write_record(path, record)
    print(f'Set reconciliation status={args.status} on {where} of {args.id}.')
    return 0


def cmd_annotations(root, args):
    records = [r for _p, r, _e in iter_records(root) if isinstance(r, dict)]
    if args.record:
        records = [r for r in records if r.get('id') == args.record]
    shown = 0
    for record in records:
        local = record.get('annotations') or []
        received = record.get('readings') or []
        reconciliation = record.get('reconciliation') or {}
        if not (local or received or reconciliation):
            continue
        shown += 1
        print(f"{record['id']}: {record.get('title', '')}")
        for item in local:
            print(f"  local [{item.get('id')}] {item.get('body')[:90]}")
        for item in received:
            print(f"  from {item.get('node')}: {item.get('body')[:90]}")
        if reconciliation:
            print(f"  reconciliation: {reconciliation.get('status')} "
                  f"{reconciliation.get('note') or ''}")
    if not shown:
        print('No annotations, readings or reconciliations.')
    return 0


def cmd_federate_export(root, args):
    from .federation import export_bundle
    manifest = export_bundle(root, args.out)
    print(f"Exported {manifest['record_count']} record(s) from {manifest['id']} to {args.out}")
    print(f"resources_sha256: {manifest['resources_sha256']}")
    return 0


def cmd_federate_import(root, args):
    from .federation import import_bundle, report_text
    report = import_bundle(root, args.directory, records=args.record, dry_run=args.dry_run)
    print(report_text(report))
    if report['errors']:
        return 2
    return 1 if report['rejected'] else 0


def cmd_federate_remove(root, args):
    from .federation import remove_peer
    removed = remove_peer(root, args.peer, dry_run=args.dry_run)
    if not removed:
        print(f'No records imported from {args.peer!r}.')
        return 0
    verb = 'Would remove' if args.dry_run else 'Removed'
    print(f'{verb} {len(removed)} record(s) from {args.peer}: {", ".join(removed)}')
    return 0


def cmd_annotate(root, args):
    from .updates import content_hash, stage
    if not args.body.strip():
        print('error: --body must not be empty', file=sys.stderr)
        return 2
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: no single record {args.id!r}', file=sys.stderr)
        return 1
    path, record = matches[0]
    node_id = load(root / 'config/node.json').get('id', 'unknown')
    annotations = list(record.get('annotations') or [])
    base = slug(args.body)[:24] or 'annotation'
    existing = {item.get('id') for item in annotations}
    annotation_id, counter = base, 2
    while annotation_id in existing:
        annotation_id = f'{base}-{counter}'
        counter += 1
    annotations.append({
        'id': annotation_id,
        'node': node_id,
        'body': args.body.strip(),
        'by': args.by or os.environ.get('OLN_REVIEWER', 'unknown'),
        'at': today(),
        'on_revision': content_hash(record)[:16],
    })
    if record.get('review_status') == 'approved':
        stage(root, args.id, set_fields={'annotations': annotations},
              origin='editorial: local annotation')
        print(f'Staged local annotation {annotation_id} on {args.id}.')
        print(f'Apply it with: python3 scripts/oln.py approve {args.id} --update')
        return 0
    record['annotations'] = annotations
    write_record(path, record)
    print(f'Added local annotation {annotation_id} to {args.id}.')
    return 0


def cmd_export_template(root, args):
    from .template import export_template, report_text
    try:
        result = export_template(root, args.out, force=args.force)
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    print(report_text(result))
    return 0


def cmd_software_status(root, args):
    from .sync import status
    report = status(root)
    print(f"Version: {report['version']} (recorded release: {report['release'] or 'none'})")
    if report['diverged']:
        print(f"Shared files edited here: {len(report['diverged'])}")
        for relative in report['diverged']:
            print(f'  ~ {relative}')
    if report['missing']:
        print(f"Shared files missing: {len(report['missing'])}")
        for relative in report['missing']:
            print(f'  ! {relative}')
    if not report['diverged'] and not report['missing'] and report['release']:
        print('Shared files match the recorded release.')
    return 0


def cmd_software_update(root, args):
    from .sync import apply_update, compare, report_text
    try:
        if args.apply:
            result = apply_update(root, args.source, backup_root=args.backup or None)
        else:
            plan = compare(root, args.source)
    except (OSError, ValueError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    if not args.apply:
        print(report_text(plan))
        print('Dry run: nothing written. Pass --apply to write.')
        return 0
    print(f"Updated to version {result['version']}: {len(result['copied'])} file(s).")
    for relative in result['copied']:
        print(f'  wrote {relative}')
    print(f'Backup: {result["backup"]} (gitignored)')
    print('Knowledge, configuration, governance and reports were not touched.')
    return 0


def cmd_surfaces(root, args):
    from .build import records
    from .surfaces import coverage, render, summary
    entries = coverage(records(root))
    print(render(entries))
    counts = summary(entries)
    totals = ', '.join(f'{role} {count}' for role, count in counts['role_totals'].items()
                       if count)
    print()
    print(f'{counts["records"]} record(s); {counts["with_surface"]} name a surface; '
          f'{counts["gaps"]} have a gap'
          + (f'; role totals: {totals}' if totals else ''))
    for entry in entries:
        if entry['missing']:
            print(f'gap: {entry["id"]} has no {", ".join(entry["missing"])} source')
    if args.json:
        path = Path(args.json)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({'schema_version': 1, 'kind': 'surface-coverage',
                                    'summary': counts, 'records': entries},
                                   indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        print(f'wrote {args.json}')
    return 0


def cmd_repo_inventory(root, args):
    from .repo_inventory import write_inventory
    try:
        results = write_inventory(root, args.id, args.method, args.input, args.as_of,
                                  args.out or None, dry_run=args.dry_run)
    except ValueError as error:
        print(f'error: {error}', file=sys.stderr)
        return 1
    if not results:
        print('No organisations configured in config/inventories.json.')
    for inventory_id, path, status in results:
        try:
            shown = path.relative_to(root)
        except ValueError:
            shown = path
        verb = 'would write' if args.dry_run and not status.startswith('unchanged') else 'wrote'
        if status.startswith('unchanged'):
            print(f'{inventory_id}: {status}; {shown} left as it was')
        else:
            print(f'{verb} {shown}: {status}')
    return 0


def cmd_offline_pack(root, args):
    from .offline import pack
    out, items, missing, counts = pack(root, args.ids, args.out or None, max_mb=args.max_mb,
                                       refresh=args.refresh)
    for record_id in missing:
        print(f'error: no record {record_id!r}', file=sys.stderr)
    try:
        shown = out.relative_to(root)
    except ValueError:
        shown = out
    total = counts['saved'] + counts['not saved']
    print(f'{len(items)} record(s), {total} source(s): {counts["saved"]} saved '
          f'({counts["bytes"] / 2 ** 20:.1f} MB), {counts["not saved"]} not saved.')
    print(f'Open {shown}/index.html. Copies are for your own reading; {shown} is not committed.')
    return 1 if missing else 0


def cmd_mcp_probe(root, args):
    from .mcp_probe import summary, write_probe
    path, report, changed = write_probe(root, args.url, args.out or None)
    try:
        shown = path.relative_to(root)
    except ValueError:
        shown = path
    print(f'{"wrote" if changed else "unchanged:"} {shown}: {summary(report)}')
    return 1 if report.get('errors') and not report['initialize'].get('protocol_version') else 0


def cmd_skill_inventory(root, args):
    from .skill_inventory import write_inventories
    paths, errors = write_inventories(root, args.record, args.out or None)
    for message in errors:
        print(f'error: {message}', file=sys.stderr)
    total = 0
    for path in paths:
        try:
            shown = path.relative_to(root)
        except ValueError:
            shown = path
        try:
            import json as _json
            report = _json.loads(path.read_text(encoding='utf-8'))
            counts = ', '.join(f'{c["url"]}@{c["revision"][:7]}: {c["skill_count"]}'
                               for c in report['collections'])
        except (ValueError, KeyError):
            counts = ''
        print(f'wrote {shown}{" (" + counts + ")" if counts else ""}')
    if not paths and not errors:
        print('No approved public skill records with a pinned GitHub collection to inventory.')
    elif paths:
        print('Read at the pinned revisions only. The report is a catalogue, not an adoption.')
    return 1 if errors else 0


def cmd_skill_review(root, args):
    from .skill_review import write_worksheets
    paths, errors = write_worksheets(root, args.record, args.out or None)
    for message in errors:
        print(f'error: {message}', file=sys.stderr)
    for path in paths:
        try:
            shown = path.relative_to(root)
        except ValueError:
            shown = path
        print(f'wrote {shown}')
    if not paths and not errors:
        print('No approved public skill records to review.')
    elif paths:
        print('Local working notes under local/ (gitignored). Do not publish them.')
    return 1 if errors else 0


def cmd_share(root, args):
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: no single record {args.id!r}', file=sys.stderr)
        return 1
    _path, record = matches[0]
    if record.get('visibility') != 'public' or record.get('review_status') != 'approved':
        print('error: only approved public records can be shared; this one is '
              f"{record.get('visibility')}/{record.get('review_status')}", file=sys.stderr)
        return 1
    cfg = load(root / 'config/node.json')
    base = (cfg.get('base_url') or '').rstrip('/')
    link = f"{base}/records/{record.get('id')}/" if base else f"records/{record.get('id')}/"
    verification = (record.get('verification') or 'unverified').replace('-', ' ')
    print(record.get('title', ''))
    print()
    print(record.get('summary', ''))
    print()
    print(f'Link: {link}')
    print(f'Verification: {verification}')
    if record.get('assisted_by'):
        labels = []
        for item in record['assisted_by']:
            label = item.get('tool', '')
            if item.get('model'):
                label += f" ({item['model']})"
            if item.get('role'):
                label += f", {item['role']}"
            labels.append(label)
        print('AI assistance: ' + '; '.join(labels))
    return 0


def cmd_export_bookmarks(root, args):
    from .bookmarks import export
    count = export(root, args.out)
    print(f'Wrote {count} source(s) to {args.out} as Netscape bookmarks.')
    print('Import it into Linkding, Linkwarden, Shaarli or a browser.')
    return 0


def cmd_import_bookmarks(root, args):
    from .bookmark_import import apply, plan, report
    cfg = load(root / 'config/node.json')
    if args.dry_run:
        result = plan(root, args.path, cfg=cfg, limit=args.limit)
    else:
        result = apply(root, args.path, cfg=cfg, topics=args.topic, limit=args.limit)
    print(report(result, applied=not args.dry_run))
    return 0


def cmd_graph(root, args):
    import json
    from .graph import build_graph, load_graph, record_node, shortest_path, write_graph
    from .model import load
    if args.graph_command == 'build':
        graph = build_graph(root, audience=args.audience)
        out = Path(args.out)
        if not out.is_absolute():
            out = root / out
        write_graph(graph, out)
        print(f"Wrote {graph['metrics']['nodes']} node(s) and "
              f"{graph['metrics']['edges']} edge(s) to {out}.")
        print(f"{graph['metrics']['records']} record(s), "
              f"{graph['metrics']['suggestions']} suggestion(s); "
              f"fingerprint {graph['manifest']['fingerprint'][:12]}.")
        return 0
    if args.graph_command == 'stats':
        graph = build_graph(root)
        print(json.dumps(graph['metrics'], indent=2))
        return 0
    out = Path(args.out)
    if not out.is_absolute():
        out = root / out
    try:
        graph = load_graph(out)
    except FileNotFoundError as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 2
    if args.graph_command == 'suggest':
        for suggestion in graph['suggestions'][:args.limit]:
            print(f"{suggestion['score']:.4f}  {suggestion['source']}  <->  "
                  f"{suggestion['target']}")
            print(f"        {suggestion['explanation']}")
        if not graph['suggestions']:
            print('No suggestions at the current threshold.')
        return 0
    cfg = load(root / 'config/node.json')
    node = cfg['id']
    start = args.start if args.start.startswith('oln:') else record_node(node, args.start)
    end = args.end if args.end.startswith('oln:') else record_node(node, args.end)
    if args.graph_command == 'paths':
        from .graph import rank_paths, ranking_config
        stats = {}
        paths = rank_paths(graph, start, end, args.max_hops, args.limit,
                           mode=args.mode, ranking=ranking_config(root), stats=stats)
        if args.json:
            print(json.dumps({'paths': paths, 'stats': stats}, indent=2, ensure_ascii=False))
            return 0
        short = lambda value: value.rsplit(':', 1)[-1]
        print(f'{stats.get("candidates", 0)} candidate path(s), '
              f'{stats.get("groups", 0)} after grouping ({args.mode}); '
              f'exhausted: {stats.get("exhausted")}')
        for index, path in enumerate(paths, 1):
            records = ' -> '.join(short(item) for item in path['records'])
            print(f'\n{index}. score {path["score"]:.3f}  ({path["hops"]} hop(s), '
                  f'{path["merged"]} merged, {path["edge_variants"]} edge variant(s))')
            print(f'   {records}')
            print(f'   why: {"; ".join(path["reasons"]) or "no ranking factors"}')
        if not paths:
            print('No path found within the hop limit.')
        return 0
    result = shortest_path(graph, start, end, args.max_hops)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog='oln.py', description='Open Learning Network node operations.')
    parser.add_argument('--root', type=Path, default=ROOT,
                        help='node directory (default: repository root)')
    sub = parser.add_subparsers(dest='command', required=True)

    for name, help_text in (('preview', 'build preview/ including pending candidates'),
                            ('doctor', 'node summary and validation'),
                            ('validate', 'validate every record'),
                            ('sources', 'list configured sources'),
                            ('collections', 'list external knowledge collections')):
        sub.add_parser(name, help=help_text)

    discover_collection = sub.add_parser(
        'discover-collection',
        help='discover new or changed entries in external knowledge collections')
    discover_collection.add_argument('id', nargs='*', help='collection id(s); default all')
    discover_collection.add_argument('--dry-run', action='store_true',
                                     help='fetch and report without writing state or reports')
    discover_collection.add_argument('--json', action='store_true')

    build = sub.add_parser('build', help='build the site for an audience')
    build.add_argument('--audience', default='public', choices=('public', 'team', 'private'))
    build.add_argument('--out', default=None,
                       help='output directory (team and private default to local/build/)')

    reflect = sub.add_parser('reflect', help='deterministic inventory since a date')
    reflect.add_argument('--since', default='')
    reflect.add_argument('--write', default='', help='write Markdown to this path')
    reflect.add_argument('--json', default='', help='write structured JSON to this path')

    maintain = sub.add_parser('maintain',
                              help='read-only prioritised maintenance review list')
    maintain.add_argument('--since', default='', help='date for new observations '
                           '(default: seven days ago)')
    maintain.add_argument('--stale-days', type=int, default=180,
                          help='reviewed records older than this are flagged (default 180)')
    maintain.add_argument('--limit', type=int, default=50,
                          help='maximum number of items to show (default 50)')
    maintain.add_argument('--write', default='', help='write Markdown to this path')
    maintain.add_argument('--json', default='', help='write structured JSON to this path')

    questions = sub.add_parser('questions', help='list research questions by status')
    questions.add_argument('--status', default='',
                           choices=('', 'open', 'testing', 'answered', 'abandoned'))

    qstatus = sub.add_parser('question-status', help='set the lifecycle state of a question')
    qstatus.add_argument('id')
    qstatus.add_argument('status')

    review_source = sub.add_parser('review-source', help='mark a tracked source as reviewed')
    review_source.add_argument('id')
    review_source.add_argument('--note', default='')
    review_source.add_argument('--reviewer', default='')
    review_source.add_argument('--record', action='append', default=[],
                               help='record to revise if this source changed')
    review_source.add_argument('--force', action='store_true',
                               help='review a stale detection without re-checking')

    fed_export = sub.add_parser('federate-export', help='write a peer bundle for other nodes')
    fed_export.add_argument('--out', required=True)

    fed_import = sub.add_parser('federate-import', help='import a peer bundle as pending records')
    fed_import.add_argument('directory')
    fed_import.add_argument('--record', action='append', default=[])
    fed_import.add_argument('--dry-run', action='store_true')

    fed_remove = sub.add_parser('federate-remove', help='remove records imported from a peer')
    fed_remove.add_argument('peer')
    fed_remove.add_argument('--dry-run', action='store_true')

    reconcile = sub.add_parser('reconcile', help='record how two readings were reconciled')
    reconcile.add_argument('id')
    reconcile.add_argument('status')
    reconcile.add_argument('--note', default='')
    reconcile.add_argument('--claim', default='',
                           help='reconcile one claim instead of the whole record')
    reconcile.add_argument('--by', default='')

    annotations = sub.add_parser('annotations',
                                 help='list annotations, readings and reconciliations')
    annotations.add_argument('--record', default='')

    annotate = sub.add_parser('annotate', help='add this node\'s own annotation to a record')
    annotate.add_argument('id')
    annotate.add_argument('--body', required=True)
    annotate.add_argument('--by', default='')

    software_status = sub.add_parser('software-status',
                                     help='version and divergence from the recorded release')
    software_status.add_argument('--version', action='store_true')

    software_update = sub.add_parser('software-update',
                                     help='update shared software from a release directory')
    software_update.add_argument('--from', dest='source', required=True)
    software_update.add_argument('--apply', action='store_true')
    software_update.add_argument('--backup', default='')

    import_bookmarks = sub.add_parser('import-bookmarks',
                                      help='create private drafts from a bookmarks export')
    import_bookmarks.add_argument('path')
    import_bookmarks.add_argument('--topic', action='append', default=[])
    import_bookmarks.add_argument('--limit', type=int, default=0)
    import_bookmarks.add_argument('--dry-run', action='store_true')

    bookmarks = sub.add_parser('export-bookmarks',
                               help='export sources as a standard bookmarks file')
    bookmarks.add_argument('--out', required=True)

    graph = sub.add_parser('graph', help='derived knowledge graph and suggestions')
    graph_sub = graph.add_subparsers(dest='graph_command', required=True)
    graph_build = graph_sub.add_parser('build', help='write graph JSON')
    graph_build.add_argument('--out', default='site/graph')
    graph_build.add_argument('--audience', default='public', choices=('public',))
    graph_sub.add_parser('stats', help='print graph metrics')
    graph_suggest = graph_sub.add_parser('suggest', help='print candidate associations')
    graph_suggest.add_argument('--out', default='site/graph')
    graph_suggest.add_argument('--limit', type=int, default=20)
    graph_path = graph_sub.add_parser('path', help='shortest path between two records')
    graph_path.add_argument('start')
    graph_path.add_argument('end')
    graph_path.add_argument('--out', default='site/graph')
    graph_path.add_argument('--max-hops', type=int, default=4)
    graph_paths = graph_sub.add_parser(
        'paths', help='ranked paths between two records, grouped and explained')
    graph_paths.add_argument('start')
    graph_paths.add_argument('end')
    graph_paths.add_argument('--out', default='site/graph')
    graph_paths.add_argument('--max-hops', type=int, default=4)
    graph_paths.add_argument('--limit', type=int, default=5)
    graph_paths.add_argument('--mode', default='alternative',
                             choices=('records', 'edges', 'alternative', 'all'))
    graph_paths.add_argument('--json', action='store_true')

    share = sub.add_parser('share', help='print a Slack-ready summary and link for a record')
    share.add_argument('id')

    surfaces = sub.add_parser('surfaces',
                               help='report typed sources: repository, api, mcp, skills')
    surfaces.add_argument('--json', default='', help='write the coverage as JSON to this path')
    repo_inventory = sub.add_parser('repo-inventory',
                                    help='inventory the public repositories of a GitHub org (network)')
    repo_inventory.add_argument('--id', default='',
                                help='inventory id from config/inventories.json; default: all')
    repo_inventory.add_argument('--method', choices=('org', 'search'), default='org',
                                help='org listing (complete, default) or repository search')
    repo_inventory.add_argument('--input', default='',
                                help='read a saved API response instead of fetching (needs --id)')
    repo_inventory.add_argument('--as-of', default='', help='retrieval date, YYYY-MM-DD')
    repo_inventory.add_argument('--out', default='', help='directory (default reports/repositories)')
    repo_inventory.add_argument('--dry-run', action='store_true', help='report without writing')
    offline = sub.add_parser('offline-pack',
                             help='save copies of the sources of records awaiting review, '
                                  'for reading offline (network)')
    offline.add_argument('ids', nargs='*',
                         help='record ids (default: every pending record and staged update)')
    offline.add_argument('--out', default='', help='directory (default local/offline)')
    offline.add_argument('--max-mb', type=float, default=25,
                         help='skip any file larger than this many MB (default 25)')
    offline.add_argument('--refresh', action='store_true',
                         help='fetch again even where a copy is already saved')
    mcp_probe = sub.add_parser('mcp-probe',
                               help="record a remote MCP server's advertised tools (network; calls no tool)")
    mcp_probe.add_argument('url', help='Streamable HTTP endpoint')
    mcp_probe.add_argument('--out', default='', help='directory (default reports/mcp)')
    inventory = sub.add_parser('skill-inventory',
                                 help='inventory the skills a collection publishes (network)')
    inventory.add_argument('--record', action='append', default=[],
                           help='record id (repeatable); default: every approved public skill')
    inventory.add_argument('--out', default='',
                           help='directory (default reports/skills)')
    skill_review = sub.add_parser('skill-review',
                                  help='write local review worksheets for approved skill records')
    skill_review.add_argument('--record', action='append', default=[],
                              help='record id (repeatable); default: every approved public skill')
    skill_review.add_argument('--out', default='',
                              help='directory (default local/reviews/skills)')

    template = sub.add_parser('export-template',
                              help='write a blank node without this node\'s content')
    template.add_argument('--out', required=True)
    template.add_argument('--force', action='store_true')

    updates = sub.add_parser('updates', help='staged updates to published records')
    updates.add_argument('--all', action='store_true', help='include applied and rejected')

    changes = sub.add_parser('changes', help='tracked sources changed since last review')
    changes.add_argument('--strict', action='store_true')

    check_sources = sub.add_parser('check-sources',
                                   help='detect the current revision of every tracked source')
    check_sources.add_argument('--dry-run', action='store_true')
    check_sources.add_argument('--no-diff', action='store_true',
                               help='detect revisions without printing differences')

    revalidate = sub.add_parser(
        'revalidate', help='check whether cited sources changed and whether recorded passages remain')
    revalidate.add_argument('--record', default='', help='one record id instead of every record')
    revalidate.add_argument('--include-pending', action='store_true',
                            help='include pending public records (never private evidence)')
    revalidate.add_argument('--force', action='store_true',
                            help='check items checked recently as well')
    revalidate.add_argument('--max', type=int, default=0, help='stop after this many evidence items')
    revalidate.add_argument('--report', default='',
                            help='report path (default reports/evidence-revalidation-<date>.json)')
    revalidate.add_argument('--dry-run', action='store_true',
                            help='count what would be checked without making a request')

    ra_import = sub.add_parser(
        'import-research-archive',
        help='selectively import Research Archive records as pending OLN proposals')
    ra_import.add_argument('directory', help='a Research Archive checkout (read only)')
    ra_import.add_argument('--source', action='append', default=[],
                           help='upstream source id (repeatable)')
    ra_import.add_argument('--point', action='append', default=[],
                           help='upstream key-point id (repeatable; requires its --source)')
    ra_import.add_argument('--fact', action='append', default=[],
                           help='upstream fact id (repeatable; requires one --source)')
    ra_import.add_argument('--question', action='append', default=[],
                           help='upstream question id (repeatable)')
    ra_import.add_argument('--conflict', action='append', default=[],
                           help='upstream conflict id (repeatable)')
    ra_import.add_argument('--dry-run', action='store_true')
    ra_import.add_argument('--json', action='store_true')

    check_reports = sub.add_parser(
        'check-reports', help='check report citations, numbers and quotations deterministically')
    check_reports.add_argument('paths', nargs='*', help='Markdown files (default reports/*.md)')
    check_reports.add_argument('--json', action='store_true')
    check_reports.add_argument('--strict', action='store_true',
                               help='exit 1 on warnings as well as errors')

    claim_review = sub.add_parser(
        'claim-review', help='record an independent review of one claim')
    claim_review.add_argument('record')
    claim_review.add_argument('claim')
    claim_review.add_argument('--status', required=True,
                              choices=['confirmed', 'qualified', 'challenged', 'rejected'])
    claim_review.add_argument('--method', required=True,
                              choices=['person', 'deterministic-software', 'ai-assisted',
                                       'other'])
    claim_review.add_argument('--reviewer', default='',
                              help='reviewer name (default: $OLN_REVIEWER)')
    claim_review.add_argument('--note', default='', help='what the evidence supports')
    claim_review.add_argument('--limitations', default='')
    claim_review.add_argument('--source-revision', default='')
    claim_review.add_argument('--question', default='', help='question record id')
    claim_review.add_argument('--visibility', default='private',
                              choices=['public', 'team', 'private'],
                              help='visibility of reviewer name, note and limitations '
                                   '(default private)')
    claim_review.add_argument('--reason', default='',
                              help='why an earlier review is replaced')
    group = claim_review.add_mutually_exclusive_group()
    group.add_argument('--independent', dest='independent', action='store_true', default=None)
    group.add_argument('--not-independent', dest='independent', action='store_false')

    review_packet = sub.add_parser(
        'review-packet', help='brief a reviewer on one claim without the author\'s conclusion')
    review_packet.add_argument('record')
    review_packet.add_argument('claim')
    review_packet.add_argument('--json', action='store_true')
    review_packet.add_argument('--include-private', action='store_true',
                               help='include private evidence (authorised reviewer only)')
    review_packet.add_argument('--include-prior', action='store_true',
                               help='include an earlier review note')

    review = sub.add_parser('review',
                            help='show optional human-review opportunities and pending decisions')
    review.add_argument('--strict', action='store_true',
                        help='exit 1 only when unpublished records or staged updates await a '
                             'decision; optional human review does not count')
    review.add_argument('--all', action='store_true',
                        help='list every record without a recorded human review')
    review.add_argument('--sample', type=int, default=0, metavar='N',
                        help='show N unreviewed records worth considering')
    review.add_argument('--seed', default='',
                        help='with --sample, the seed for a repeatable selection (default: date)')

    review_log = sub.add_parser('review-log', help='review decisions by class, for sampling')
    review_log.add_argument('--class', dest='review_class', choices=REVIEW_CLASSES,
                            help='only decisions in this class')
    review_log.add_argument('--since', default='', help='only decisions on or after YYYY-MM-DD')
    review_log.add_argument('--limit', type=int, default=40, help='rows to show (default 40)')

    approve = sub.add_parser('approve', help='approve public records or staged updates')
    approve.add_argument('id', nargs='*',
                         help='record id(s); omit with --staged')
    approve.add_argument('--staged', action='store_true',
                         help='apply every pending update in one batch, instead of naming ids')
    approve.add_argument('--yes', action='store_true', help='skip the interactive confirmation')
    approve.add_argument('--note', default='', help='review note recorded in history')
    approve.add_argument('--reviewer', default='', help='reviewer name (default: $OLN_REVIEWER)')
    approve.add_argument('--needs-review', action='store_true',
                         help='publish before the full review; the page says so until the '
                              'record is approved again without this flag')
    approve.add_argument('--update', action='store_true',
                         help='apply the staged update instead of approving a record')
    approve.add_argument('--class', dest='review_class', choices=REVIEW_CLASSES,
                         help='what kind of decision this is, for later sampling')

    reject = sub.add_parser('reject', help='record a rejection, kept in review history')
    reject.add_argument('id')
    reject.add_argument('--yes', action='store_true')
    reject.add_argument('--note', default='')
    reject.add_argument('--reviewer', default='')
    reject.add_argument('--update', action='store_true',
                        help='discard the staged update, leaving the record unchanged')

    capture = sub.add_parser('capture', help='record a URL with minimal effort')
    capture.add_argument('url')
    capture.add_argument('--id', default='')
    capture.add_argument('--title', default='')
    capture.add_argument('--why', default='', help='what is interesting about it')
    capture.add_argument('--topic', action='append', default=[])
    capture.add_argument('--type', default='resource', choices=TYPES)
    capture.add_argument('--event', default='', help='event id (default: config current)')
    capture.add_argument('--public', action='store_true',
                         help='write a pending public record instead of a private draft')


    draft = sub.add_parser('draft', help='start a detailed local (private) note')
    draft.add_argument('title', nargs='?', default='')
    draft.add_argument('--from-handoff', default='',
                       help='link a private handoff locally, with an optional explicit public title')
    draft.add_argument('--source', action='append', default=[])
    draft.add_argument('--topic', action='append', default=[])
    draft.add_argument('--type', default='lesson', choices=TYPES)
    draft.add_argument('--summary', default='', help='draft public summary, if already clear')
    draft.add_argument('--event', default='', help='event id (default: config current)')

    sub.add_parser('drafts', help='list local drafts and their publication state')

    promote_parser = sub.add_parser('promote', help='condense a local draft into a public record')
    promote_parser.add_argument('id')

    drift_parser = sub.add_parser('drift', help='check drafts against their public records')
    drift_parser.add_argument('--strict', action='store_true')


    importer = sub.add_parser(
        'import', help='import a curated Markdown compilation without duplicating sources')
    importer.add_argument('path')
    importer.add_argument('--prefix', default='',
                          help='id prefix for new records, for example health')
    importer.add_argument('--type', default='', choices=('',) + TYPES)
    importer.add_argument('--topic', action='append', default=[])
    importer.add_argument('--topics-file', default='',
                          help='JSON mapping section titles to topic lists')
    importer.add_argument('--ids-file', default='',
                          help='JSON mapping section titles to record ids')
    importer.add_argument('--summaries-file', default='',
                          help='JSON mapping section titles to written summaries')
    importer.add_argument('--exclude', action='append', default=[],
                          help='URL to record as deliberately excluded')
    importer.add_argument('--reason', default='', help='why the excluded URL is out')
    importer.add_argument('--event', default='', help='event id for new records')
    importer.add_argument('--dry-run', action='store_true')


    links = sub.add_parser('check-links', help='check that recorded source URLs still resolve')
    links.add_argument('--record', default='', help='only check one record id')
    links.add_argument('--timeout', type=int, default=15)
    links.add_argument('--workers', type=int, default=8)
    links.add_argument('--json', default='', help='write a JSON report to this path')
    links.add_argument('--include-blocked', action='store_true',
                       help='also list 401/403/429 responses')
    links.add_argument('--strict', action='store_true',
                       help='treat blocked responses as failures')


    event = sub.add_parser('event', help='show or set the current event')
    event.add_argument('id', nargs='?', default='')
    event.add_argument('--summary', default='',
                       help='record id to show as the summary of that event')

    photo = sub.add_parser('photo', help='draft text from Flickr photos of slides')
    photo.add_argument('urls', nargs='+')
    photo.add_argument('--event', default='')
    photo.add_argument('--title', default='')
    photo.add_argument('--topic', action='append', default=[])
    photo.add_argument('--no-ocr', action='store_true')
    photo.add_argument('--scan', action='store_true',
                       help='read the image and report, without creating a draft')
    photo.add_argument('--min-chars', type=int, default=0,
                       help='skip photos whose recognised text is shorter than this')

    tag = sub.add_parser('tag-event', help='attach existing records to an event')
    tag.add_argument('event')
    tag.add_argument('ids', nargs='+')

    attach = sub.add_parser('attach', help='attach a screenshot to a record')
    attach.add_argument('id')
    attach.add_argument('file')
    attach.add_argument('--alt', required=True, help='text alternative for the image')
    attach.add_argument('--caption', default='')
    attach.add_argument('--credit', default='')

    question = sub.add_parser('question', help='record an open research question')
    lesson = sub.add_parser('lesson', help='record an experiential lesson')
    experiment = sub.add_parser('experiment', help='record an experiment or its plan')
    for p in (question, lesson, experiment):
        p.add_argument('title')
        p.add_argument('--summary', default='')
        p.add_argument('--notes', default='')
        p.add_argument('--source', default='')
        p.add_argument('--topic', action='append', default=[])
        p.add_argument('--event', default='', help='event id (default: config current)')
    lesson.add_argument('--outcome', default='', choices=('', 'worked', 'failed', 'mixed', 'unknown'))
    experiment.add_argument('--question', default='')
    experiment.add_argument('--hypothesis', default='')
    experiment.add_argument('--method', default='')
    experiment.add_argument('--expected', default='')
    experiment.add_argument('--observed', default='')
    experiment.add_argument('--limitations', default='')
    experiment.add_argument('--result', default='',
                            choices=('', 'supported', 'refuted', 'inconclusive', 'incomplete'))
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    root = Path(args.root)
    if args.command in ('build', 'preview'):
        from .build import build
        try:
            out = build(root, preview=args.command == 'preview',
                        audience=getattr(args, 'audience', 'public'),
                        out=getattr(args, 'out', None))
        except ValueError as exc:
            print(f'error: {exc}', file=sys.stderr)
            return 2
        print(f'Wrote {out.relative_to(root) if str(out).startswith(str(root)) else out}')
        return 0
    handlers = {
        'doctor': cmd_doctor, 'reflect': cmd_reflect, 'maintain': cmd_maintain,
        'validate': cmd_validate,
        'sources': cmd_sources, 'review': cmd_review, 'approve': cmd_approve,
        'review-log': cmd_review_log,
        'reject': cmd_reject, 'updates': cmd_updates,
        'federate-export': cmd_federate_export, 'federate-import': cmd_federate_import,
        'federate-remove': cmd_federate_remove, 'annotate': cmd_annotate,
        'reconcile': cmd_reconcile, 'annotations': cmd_annotations,
        'export-template': cmd_export_template, 'share': cmd_share,
        'skill-review': cmd_skill_review,
        'skill-inventory': cmd_skill_inventory,
        'repo-inventory': cmd_repo_inventory,
        'mcp-probe': cmd_mcp_probe,
        'offline-pack': cmd_offline_pack,
        'surfaces': cmd_surfaces,
        'graph': cmd_graph,
        'export-bookmarks': cmd_export_bookmarks,
        'import-bookmarks': cmd_import_bookmarks,
        'software-status': cmd_software_status, 'software-update': cmd_software_update,
        'capture': cmd_capture, 'draft': cmd_draft, 'drafts': cmd_drafts,
        'promote': cmd_promote, 'drift': cmd_drift, 'import': cmd_import,
        'check-links': cmd_check_links, 'event': cmd_event, 'attach': cmd_attach,
        'check-sources': cmd_check_sources, 'review-source': cmd_review_source,
        'revalidate': cmd_revalidate, 'check-reports': cmd_check_reports,
        'import-research-archive': cmd_import_research_archive,
        'claim-review': cmd_claim_review,
        'review-packet': cmd_review_packet,
        'changes': cmd_changes, 'questions': cmd_questions,
        'question-status': cmd_question_status,
        'tag-event': cmd_tag_event, 'photo': cmd_photo,
        'collections': cmd_collections, 'discover-collection': cmd_discover_collection,
    }
    if args.command in ('question', 'lesson', 'experiment'):
        return _cmd_reflective(root, args, args.command)
    return handlers[args.command](root, args)
