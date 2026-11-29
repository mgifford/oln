"""Command line operations.

Kept import-safe (no work at import time) so tests can call main() directly.
"""
import argparse, json, os, re, sys
from pathlib import Path

from .model import (ROOT, ID_RE, TYPES, iter_records, normalise_url,
                    safe_url, load, slug, today, write_record)
from .validate import validate_tree, validate_record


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
    if not safe_url(args.url):
        print('error: URL must be an absolute http(s) URL', file=sys.stderr)
        return 2
    existing = _duplicate_source(root, args.url)
    if existing:
        print(f'Already recorded as {existing!r}; not creating a duplicate.')
        return 1
    base = args.id or url_slug(args.url)
    if not ID_RE.fullmatch(base):
        print('error: --id must match [a-z0-9][a-z0-9-]*', file=sys.stderr)
        return 2
    record = _new_record(root, args.type, args.title or url_slug(args.url).replace('-', ' '),
                         args.why or '', args.topic, [{'url': args.url}])
    record['id'] = unique_id(root, base)
    if args.title:
        record['title'] = args.title
    path = root / 'knowledge' / f'{record["id"]}.json'
    write_record(path, record)
    print(f'Created {path.relative_to(root)} (pending, public).')
    print('Next: add a summary with --why or by editing the file, then approve it.')
    return 0


def _cmd_reflective(root, args, kind):
    sources = [{'url': args.source}] if args.source else []
    if args.source and not safe_url(args.source):
        print('error: --source must be an absolute http(s) URL', file=sys.stderr)
        return 2
    record = _new_record(root, kind, args.title, args.summary or '', args.topic, sources)
    outcome = getattr(args, 'outcome', '')
    if outcome:
        record['outcome'] = outcome
    if args.notes:
        record['notes'] = args.notes
    path = root / 'knowledge' / f'{record["id"]}.json'
    write_record(path, record)
    print(f'Created {path.relative_to(root)} ({kind}, pending, public).')
    return 0


def cmd_approve(root, args):
    matches = find_record(root, args.id)
    if len(matches) != 1:
        print(f'error: expected exactly one record with id {args.id!r}', file=sys.stderr)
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
    if not args.yes:
        answer = input('Confirm source, accuracy, licensing and public sharing review [yes/no]: ')
        if answer.strip().lower() != 'yes':
            return 1
    reviewer = args.reviewer or os.environ.get('OLN_REVIEWER', 'unknown')
    record['review_status'] = 'approved'
    record['updated_at'] = today()
    record.setdefault('review_history', []).append({
        'status': 'approved', 'at': today(), 'by': reviewer,
        'note': args.note or '',
    })
    write_record(path, record)
    for message in warnings:
        print(f'warning: {message}', file=sys.stderr)
    print(f'Approved {args.id}.')
    return 0


def cmd_review(root, args):
    pending = [(p, r) for p, r, _e in iter_records(root)
               if isinstance(r, dict) and r.get('visibility') == 'public'
               and r.get('review_status') == 'pending']
    if not pending:
        print('No public records are pending review.')
        return 0
    print(f'{len(pending)} public record(s) pending review:')
    for path, record in pending:
        has_summary = 'summary' if str(record.get('summary', '')).strip() else 'NO SUMMARY'
        print(f'- {record.get("id")}: {record.get("title")} '
              f'[{record.get("type")}, {len(record.get("sources", []) or [])} source(s), {has_summary}]')
    print('\nApprove with: python3 scripts/oln.py approve <id>')
    return 1 if args.strict else 0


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
    path = root / 'config/sources.json'
    if not path.exists():
        print('No config/sources.json in this node.')
        return 0
    entries = load(path)
    print(f'{len(entries)} configured source(s). Registry only: discovery and change '
          'detection are not implemented yet.')
    for entry in entries:
        state = 'enabled' if entry.get('enabled') else 'disabled'
        print(f'- {entry.get("id")} [{state}] {entry.get("url")}')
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
    print(f'Configured peers: {len(peers)} (federation import is not implemented)')
    return 1 if errors else 0


def cmd_reflect(root, args):
    print('# Reflection draft: ' + today())
    for _, record, _e in iter_records(root):
        if not isinstance(record, dict) or record.get('visibility') != 'public':
            continue
        print('\n## ' + str(record.get('title')) + '\nStatus: ' + str(record.get('review_status')))
        print(record.get('next_steps') or 'Review and identify learning.')
    print('\nThis is a review inventory, not a change-detection report or verified synthesis.')
    return 0



def cmd_draft(root, args):
    from .notes import create_draft
    cfg = load(root / 'config/node.json')
    draft_id, path = create_draft(root, args.title, sources=args.source,
                                  topics=args.topic, public_summary=args.summary,
                                  kind=args.type, cfg=cfg)
    print(f'Created local draft {path.relative_to(root)} (not public, not committed).')
    print('Fill in the detail, then promote the parts that are safe to publish.')
    print('Only public_summary and a "## Public notes" section are copied when you promote.')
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
                      summaries_map=summaries_map)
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


def build_parser():
    parser = argparse.ArgumentParser(
        prog='oln.py', description='Open Learning Network node operations.')
    parser.add_argument('--root', type=Path, default=ROOT,
                        help='node directory (default: repository root)')
    sub = parser.add_subparsers(dest='command', required=True)

    for name, help_text in (('build', 'build public site/'), ('preview', 'build preview/'),
                            ('doctor', 'node summary and validation'),
                            ('reflect', 'print a review inventory'),
                            ('validate', 'validate every record'),
                            ('sources', 'list configured sources')):
        sub.add_parser(name, help=help_text)

    review = sub.add_parser('review', help='list public records pending review')
    review.add_argument('--strict', action='store_true', help='exit 1 when anything is pending')

    approve = sub.add_parser('approve', help='approve one public record')
    approve.add_argument('id')
    approve.add_argument('--yes', action='store_true', help='skip the interactive confirmation')
    approve.add_argument('--note', default='', help='review note recorded in history')
    approve.add_argument('--reviewer', default='', help='reviewer name (default: $OLN_REVIEWER)')

    capture = sub.add_parser('capture', help='record a URL with minimal effort')
    capture.add_argument('url')
    capture.add_argument('--id', default='')
    capture.add_argument('--title', default='')
    capture.add_argument('--why', default='', help='what is interesting about it')
    capture.add_argument('--topic', action='append', default=[])
    capture.add_argument('--type', default='resource', choices=TYPES)


    draft = sub.add_parser('draft', help='start a detailed local (private) note')
    draft.add_argument('title')
    draft.add_argument('--source', action='append', default=[])
    draft.add_argument('--topic', action='append', default=[])
    draft.add_argument('--type', default='lesson', choices=TYPES)
    draft.add_argument('--summary', default='', help='draft public summary, if already clear')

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

    question = sub.add_parser('question', help='record an open research question')
    lesson = sub.add_parser('lesson', help='record an experiential lesson')
    experiment = sub.add_parser('experiment', help='record an experiment or its plan')
    for p in (question, lesson, experiment):
        p.add_argument('title')
        p.add_argument('--summary', default='')
        p.add_argument('--notes', default='')
        p.add_argument('--source', default='')
        p.add_argument('--topic', action='append', default=[])
    lesson.add_argument('--outcome', default='', choices=('', 'worked', 'failed', 'mixed', 'unknown'))
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    root = Path(args.root)
    if args.command in ('build', 'preview'):
        from .build import build
        build(root, preview=args.command == 'preview')
        return 0
    handlers = {
        'doctor': cmd_doctor, 'reflect': cmd_reflect, 'validate': cmd_validate,
        'sources': cmd_sources, 'review': cmd_review, 'approve': cmd_approve,
        'capture': cmd_capture, 'draft': cmd_draft, 'drafts': cmd_drafts,
        'promote': cmd_promote, 'drift': cmd_drift, 'import': cmd_import,
        'check-links': cmd_check_links,
    }
    if args.command in ('question', 'lesson', 'experiment'):
        return _cmd_reflective(root, args, args.command)
    return handlers[args.command](root, args)
