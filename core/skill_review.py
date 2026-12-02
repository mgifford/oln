"""Scaffolding for the human review of a skill record.

A worksheet is a local working note. It restates what the record claims, links the upstream
at the pinned revision, and leaves the judgement blank: the reading, the proposed wording and
the decision are a person's. Nothing here writes a record, stages an update or approves
anything; `core.updates.stage` is named in the text so the reviewer knows the next step.

Worksheets are deterministic and carry no timestamp. They are written under `local/`, which is
gitignored and never built into the site.
"""
from pathlib import Path
from urllib.parse import urlsplit

from .mdtext import md_escape, md_link
from .model import approved_month, iter_records

DEFAULT_OUT = 'local/reviews/skills'

FINDING_QUESTIONS = (
    'Does the skill, read at that revision, do what the summary says? (yes / no / partly)',
    'Does the position line overstate or understate it?',
    'What does it assume about tools, models or context that a reader might not share?',
    'Is there anything the record should warn about that it does not?',
    'Is any part of the summary unverifiable from the skill alone?',
)

DECISIONS = (
    'Summary and position stand; only the pin moves, if a newer revision was read.',
    'Wording needs changing; propose the exact text below.',
    'Verification can change to partially-verified, with evidence attached. A pin is not '
    'evidence.',
    'The record should be retired, or superseded by a newer practice.',
)

RULES = (
    'A pin says which version was described. It is not verification.',
    'Each source keeps its own position; do not merge them into one conclusion.',
    'Quote or paraphrase what you read, and link it. Do not paste the upstream skill text.',
    'No private paths, contact details, or X/Grok links in anything you stage.',
    'A model may draft; a person reviews and approves. Do not approve your own draft without '
    'reading it.',
)


def github_revision_url(url, revision):
    """A link to the file or tree at one commit, for GitHub URLs only.

    Returns (url_at_revision, note). The URL is None when the host or shape is not one we can
    build honestly; the note then says so instead of guessing.
    """
    if not revision:
        return None, 'no revision pinned'
    parts = urlsplit(str(url or ''))
    if parts.hostname not in ('github.com', 'www.github.com'):
        return None, 'no revision link can be built for this host'
    segments = [seg for seg in parts.path.split('/') if seg]
    if len(segments) < 2:
        return None, 'not a repository URL'
    owner, repo = segments[0], segments[1]
    base = f'https://github.com/{owner}/{repo}'
    if len(segments) == 2:
        return f'{base}/tree/{revision}', 'repository tree at the pinned revision'
    kind = segments[2]
    if kind in ('tree', 'blob'):
        rest = segments[4:]
        if rest:
            return f'{base}/{kind}/{revision}/' + '/'.join(rest), f'{kind} at the pinned revision'
    return None, 'URL shape not recognised, opened as given'


def _github_file_path(url):
    """The file path of a github.com/.../blob/<ref>/<path> URL, else None."""
    parts = urlsplit(str(url or ''))
    if parts.hostname not in ('github.com', 'www.github.com'):
        return None
    segments = [seg for seg in parts.path.split('/') if seg]
    if len(segments) >= 5 and segments[2] == 'blob':
        return '/'.join(segments[4:])
    return None


def tracked_files(root, record_id):
    """Files this node tracks for the record, with the revision each was reviewed at."""
    import json
    from .sources import load_registry
    root = Path(root)
    state_path = root / 'reports/source-state.json'
    state = {}
    if state_path.exists():
        try:
            state = json.loads(state_path.read_text(encoding='utf-8'))
        except ValueError:
            state = {}
    if isinstance(state, dict):
        state = state.get('sources', {}) or {}
    found = []
    for entry in load_registry(root):
        if not isinstance(entry, dict):
            continue
        path = _github_file_path(entry.get('url'))
        if not path:
            continue
        info = state.get(entry.get('id')) or {}
        if record_id not in (info.get('affects') or []):
            continue
        found.append({'id': entry.get('id', ''), 'label': path, 'url': entry['url'],
                      'revision': info.get('reviewed') or info.get('detected')})
    return found


def _evidence_lines(record):
    evidence = record.get('evidence') or []
    if not evidence:
        return ['- No evidence is attached to this record.']
    lines = []
    for item in evidence:
        if not isinstance(item, dict):
            continue
        label = item.get('summary') or item.get('type') or item.get('url', '')
        extras = ', '.join(part for part in (
            item.get('stance'),
            item.get('visibility'),
            item.get('review_status')) if part)
        limit = f' (limits: {item["limitations"]})' if item.get('limitations') else ''
        lines.append(f'- {label}{limit} [{extras}]')
        if item.get('url'):
            lines.append(f'  {item["url"]}')
    return lines or ['- No evidence is attached to this record.']


def worksheet_markdown(cfg, record, tracked=()):
    """One review worksheet for one approved public skill record."""
    rid = record.get('id', '')
    title = record.get('title', '')
    facts = [f'Approved {approved_month(record)}',
             f'Type: {record.get("type", "skill")}',
             f'Verification: {record.get("verification", "unverified")}']
    if record.get('topics'):
        facts.append('Topics: ' + ', '.join(record['topics']))
    base = (cfg.get('base_url') or '').rstrip('/')
    record_link = f'{base}/index.html#{rid}' if base else f'index.html#{rid}'

    lines = [f'# Review worksheet: {md_escape(title)}', '',
             'Not published. A local working note generated from the record; it is not evidence '
             'and it must not be committed or published.', '',
             f'- Record: {md_escape(rid)} ({" | ".join(md_escape(f) for f in facts)})',
             f'- Record page: {md_link(rid, record_link)}',
             f'- Node: {md_escape(cfg.get("name", ""))}']

    sources = [s for s in (record.get('sources') or [])
               if isinstance(s, dict) and s.get('url')]
    pinned = [s for s in sources if s.get('revision')]
    if pinned:
        lines.append('- Upstream pinned at: ' + ', '.join(
            f'{md_escape(s["revision"])}' for s in pinned))
    else:
        lines += ['', '**No revision is pinned.** Do not review the default branch: pin the '
                  'revision you read first (see "Stage it"), then review that commit.']

    lines += ['', '## What the record claims now', '']
    if record.get('summary'):
        lines += [md_escape(record['summary']), '']
    for block in str(record.get('notes') or '').split('\n\n'):
        if block.strip():
            lines += [md_escape(block.strip()), '']
    if sources:
        for source in sources:
            label = source.get('title') or source.get('url')
            lines.append(f'- {md_escape(label)} ({md_escape(_revision_label(source))})')
            if source.get('position'):
                lines.append(f'  Position: {md_escape(source["position"])}')
    else:
        lines.append('- No source is recorded; a skill record needs one before it can be '
                     'reviewed.')
    for claim in record.get('claims') or []:
        if isinstance(claim, dict) and claim.get('text'):
            lines.append(f'- Claim {md_escape(claim.get("id", ""))}: {md_escape(claim["text"])}')
    lines.append('')

    lines += ['## Evidence on record', ''] + _evidence_lines(record) + ['']

    lines += ['## Read it at the pinned revision', '']
    if not sources:
        lines.append('- Nothing to read: no source is recorded.')
    for source in sources:
        target, note = github_revision_url(source['url'], source.get('revision'))
        if target:
            lines.append(f'- {md_link(source.get("title") or source["url"], target)} '
                         f'({md_escape(note)})')
        else:
            lines.append(f'- {md_link(source.get("title") or source["url"], source["url"])} '
                         f'({md_escape(note)})')
    lines.append('')

    if tracked:
        lines += ['## Files this node tracks for this record', '',
                  'These are the tracked revisions, which are not necessarily the record pin '
                  'above.', '']
        for item in tracked:
            revision = item.get('revision')
            target, _note = github_revision_url(item['url'], revision)
            label = f'{item["label"]} ({item.get("id", "")})'
            state = (f'reviewed revision {revision}' if revision
                     else 'no reviewed revision recorded')
            lines.append(f'- {md_link(label, target or item["url"])} ({md_escape(state)})')
        lines.append('')

    lines += ['## Questions to answer', '']
    lines += [f'- [ ] {md_escape(question)}' for question in FINDING_QUESTIONS]
    lines += ['', '## Record what you find', '',
              'Findings, with the sentence or behaviour you are relying on:', '',
              '-', '', 'Decision (tick one):', '']
    lines += [f'- [ ] {md_escape(decision)}' for decision in DECISIONS]
    lines += ['', 'Proposed summary:', '',
              '```', '', '```', '',
              'Proposed position:', '',
              '```', '', '```', '',
              'Evidence to attach (URL, type, stance, what it shows, limits):', '',
              '-', '',
              'Reviewer note for review_history (what you read, at which revision, and what '
              'you did not check):', '',
              '```', '', '```', '']

    lines += ['## Stage it', '',
              'Staging does not publish. It writes `knowledge/updates/<id>.json` for a later '
              'review and keeps the published record unchanged until the update is applied.',
              '',
              '```sh', 'python3 - <<\'PY\'',
              'from core.updates import stage',
              f"stage('.', {rid!r},",
              "      set_fields={'summary': '<proposed summary>'},   # optional",
              "      set_sources=[{'url': '<upstream url>', 'revision': '<revision you read>'}],",
              "      origin='review: <what you read, at which revision>')",
              'PY', '',
              'python3 scripts/oln.py validate',
              'python3 scripts/oln.py updates',
              f'python3 scripts/oln.py approve {rid} --update --reviewer "<you>" '
              "--note '<your note>'",
              '```', '',
              'If source monitoring reports a newer revision than the one reviewed, '
              '`python3 scripts/oln.py changes` names it and `review-source` clears it after '
              'you have looked.', '']

    lines += ['## Rules', '']
    lines += [f'- {md_escape(rule)}' for rule in RULES]
    lines.append('')
    return '\n'.join(lines)


def _revision_label(source):
    if source.get('revision'):
        return f'revision {source["revision"]}'
    return 'revision not pinned'


def select_records(root, record_ids=()):
    """Approved public skill records, or the named ones. Returns (records, errors)."""
    records, errors, seen = [], [], set()
    for path, record, error in iter_records(root):
        if error or not isinstance(record, dict):
            continue
        rid = record.get('id')
        if record.get('type') != 'skill':
            continue
        if record_ids and rid not in record_ids:
            continue
        if record.get('visibility') != 'public' or record.get('review_status') != 'approved':
            if rid in record_ids:
                errors.append(f'{rid}: only approved public skill records can be reviewed '
                              f'(this one is {record.get("visibility")}/'
                              f'{record.get("review_status")})')
            continue
        if rid in seen:
            errors.append(f'{rid}: duplicate id')
            continue
        seen.add(rid)
        records.append((path, record))
    for wanted in record_ids:
        if wanted not in seen:
            errors.append(f'{wanted}: no approved public skill record with that id')
    records.sort(key=lambda item: item[1].get('title', ''))
    return records, errors


def write_worksheets(root, record_ids=(), out_dir=None):
    """Write one worksheet per selected record. Returns (paths, errors)."""
    from .model import load
    root = Path(root)
    cfg = load(root / 'config/node.json')
    directory = Path(out_dir) if out_dir else root / DEFAULT_OUT
    records, errors = select_records(root, record_ids)
    paths = []
    if records:
        directory.mkdir(parents=True, exist_ok=True)
    for _path, record in records:
        target = directory / f'{record["id"]}.md'
        target.write_text(worksheet_markdown(cfg, record,
                                           tracked=tracked_files(root, record['id'])),
                          encoding='utf-8')
        paths.append(target)
    return paths, errors
