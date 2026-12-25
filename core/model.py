"""Shared record primitives.

Nothing here may assume a particular node: no owner, repository, product or
domain names. Everything node-specific comes from config/node.json.
"""
import datetime, json, re
import pathlib as _pathlib
from urllib.parse import urlsplit, urlunsplit

ROOT = _pathlib.Path(__file__).resolve().parents[1]

ID_RE = re.compile(r'[a-z0-9][a-z0-9-]*')
DATE_RE = re.compile(r'\d{4}-\d{2}-\d{2}')

# Recommended knowledge types. Other values are allowed but reported, so that a
# node can add types without editing shared software.
TYPES = ('resource', 'project', 'practice', 'skill', 'question',
         'experiment', 'lesson', 'disagreement', 'evidence')
VISIBILITIES = ('public', 'team', 'private')
AUDIENCES = ('public', 'team', 'private')
AUDIENCE_RANK = {'public': 0, 'team': 1, 'private': 2}
REVIEW_STATUSES = ('pending', 'approved', 'rejected')

# Publication and verification are different questions. Approval means a person allowed this
# text to be published; verification says how far the claim itself has been checked.
VERIFICATIONS = ('unverified', 'partially-verified', 'verified')
EVIDENCE_TYPES = ('standard', 'research', 'primary-documentation', 'professional-assessment',
                  'lived-experience', 'practice-guidance', 'manual-at-test',
                  'automated-test', 'experiment', 'conference-summary')
EVIDENCE_STANCES = ('supports', 'challenges', 'informs')

# A claim's own review is independent of the record's publication approval and of the record's
# verification. The method is recorded because a second AI model agreeing is not a person
# checking the evidence.
CLAIM_REVIEW_STATUSES = ('unreviewed', 'confirmed', 'qualified', 'challenged', 'rejected')
CLAIM_REVIEW_METHODS = ('person', 'deterministic-software', 'ai-assisted', 'other')
# Review fields safe to publish. Reviewer name, note and limitations need review.visibility public.
REVIEW_PUBLIC_FIELDS = ('status', 'method', 'independent', 'at', 'source_revision', 'question')
REVIEW_METADATA_FIELDS = ('by', 'note', 'limitations')

# What a deterministic comparison can say about a source since the evidence was recorded.
REVALIDATION_STATES = ('unchanged', 'evidence-intact', 'source-changed', 'passage-changed', 'passage-removed',
                       'source-unavailable', 'source-gone', 'contradiction-found',
                       'not-revalidated')
RETRIEVAL_STATUSES = ('ok', 'temporarily-unavailable', 'permanently-unavailable',
                      'restricted', 'not-checked')

# Evidence fields that may be published once the record is approved and the evidence itself is
# public and approved. Internal capture paths and private notes are never in this list.
EVIDENCE_PUBLIC_FIELDS = ('url', 'type', 'stance', 'summary', 'limitations', 'visibility',
                          'review_status', 'claim', 'revision', 'quote', 'locator', 'accessed',
                          'content_hash', 'last_checked', 'retrieval_status', 'revalidation')

# A source is a citation by default. A role marks it as a surface of the project itself:
# its own code home, an API, an MCP server, data, documentation, or published skills.
# `repository` means the project's own repository, never a dependency or a cited file.
SOURCE_ROLES = ('repository', 'api', 'mcp', 'data', 'documentation', 'skills')

# A question has a life beyond publication: it is open, being tested, or settled.
QUESTION_STATUSES = ('open', 'testing', 'answered', 'abandoned')
EXPERIMENT_RESULTS = ('supported', 'refuted', 'inconclusive', 'incomplete')
EXPERIMENT_FIELDS = ('hypothesis', 'method', 'expected', 'observed', 'limitations', 'result')

# Two nodes may read the same record differently. Differences are allowed, tracked, and
# expected to converge; accepted divergence is a deliberate end state, not a default.
RECONCILIATION_STATUSES = ('open', 'converged', 'accepted-divergence')
PERMISSIONS = ('allow', 'deny', 'unknown')

# Fields copied into public exports. Deliberately an allowlist: anything not
# listed here never reaches a published file.
PUBLIC_FIELDS = ('id', 'type', 'title', 'summary', 'notes', 'topics',
                 'relationship', 'next_steps', 'review_status', 'language',
                 'licence', 'captured_at', 'updated_at', 'related', 'event',
                 'ai_processing', 'redistribution',
                 'verification', 'verification_note', 'origin', 'annotations',
                 'readings', 'reconciliation', 'claims', 'assisted_by',
                 'question_status',
                 'learning',
                 'hypothesis', 'method', 'expected', 'observed', 'limitations',
                 'result', 'question', 'series', 'supersedes', 'needs_review',
                 'relations', 'upstream', 'research_round', 'collections')

# All fields the validator understands. Unknown keys are warnings, not errors.
KNOWN_FIELDS = set(PUBLIC_FIELDS) | {
    'visibility', 'sources', 'evidence', 'review_history', 'outcome',
    'ai_processing', 'redistribution', 'context', 'community', 'maintainer',
    'media', 'summary_status'}


def today():
    return datetime.date.today().isoformat()


def slug(text, limit=48):
    value = re.sub(r'[^a-z0-9]+', '-', str(text).lower()).strip('-')
    if len(value) > limit:
        value = value[:limit].rsplit('-', 1)[0]
    return value or 'record'


def write_record(path, record):
    _pathlib.Path(path).write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def load(path):
    return json.loads(_pathlib.Path(path).read_text(encoding='utf-8'))


def esc(value):
    import html
    return html.escape(str(value), quote=True)


NUMBERED_RE = re.compile(r'([0-9]+)\. ')


def _line_kind(line):
    if line.startswith('- '):
        return 'ul'
    return 'ol' if NUMBERED_RE.match(line) else 'p'


def _ordered_start(run):
    """The first number of two or more numbered lines that count up by one, else None.

    One numbered line stays prose (a sentence can open with a year), and so do numbers
    that skip or repeat: an <ol> must never show a number the author did not write.
    """
    numbers = [int(NUMBERED_RE.match(line).group(1)) for line in run]
    if len(numbers) > 1 and numbers == list(range(numbers[0], numbers[0] + len(numbers))):
        return numbers[0]
    return None


def _prose(lines):
    text = '\n'.join(lines)
    return f'<p>{esc(text)}</p>' if text.strip() else ''


def _list_html(kind, lines, start):
    if kind == 'ul':
        return '<ul>' + ''.join(f'<li>{esc(line[2:])}</li>' for line in lines) + '</ul>'
    items = ''.join(f'<li>{esc(line[NUMBERED_RE.match(line).end():])}</li>' for line in lines)
    return (f'<ol start="{start}">' if start != 1 else '<ol>') + items + '</ol>'


def _block_html(block):
    from itertools import groupby
    html, prose = [], []
    for kind, run in groupby(block.split('\n'), key=_line_kind):
        run = list(run)
        start = _ordered_start(run) if kind == 'ol' else None
        if kind == 'p' or (kind == 'ol' and start is None):
            prose += run
            continue
        html += [_prose(prose), _list_html(kind, run, start)]
        prose = []
    html.append(_prose(prose))
    return ''.join(html)


def _block_kind(block):
    """'ul' or 'ol' for a block that is a single list line, which can join its neighbours."""
    line = block.strip('\n')
    return 'p' if '\n' in line else _line_kind(line)


def paragraphs(text):
    """Notes text as escaped HTML. A blank line separates blocks.

    Inside a block, a run of lines that start with "- " is one <ul>, and a run of two or
    more lines numbered in sequence ("1. ", "2. " ...) is one <ol> (WCAG 1.3.1: a list
    must be announced as a list). Blocks that are each a single such line, one entry per
    block, form one list in the same way. An <ol> that does not start at 1 keeps its first
    number with start. Any other run of lines is one <p>. Nothing else is read as Markdown.
    """
    from itertools import groupby
    blocks = [block for block in str(text).split('\n\n') if block.strip()]
    html = []
    for kind, run in groupby(blocks, key=_block_kind):
        run = list(run)
        lines = [block.strip('\n') for block in run]
        start = _ordered_start(lines) if kind == 'ol' else None
        if (kind == 'ul' and len(run) > 1) or start is not None:
            html.append(_list_html(kind, lines, start))
        else:
            html.extend(_block_html(block) for block in run)
    return ''.join(html)


# Domains this node never links to, whatever the record says. Enforced as a validation
# error and by the importer, so a policy decision does not depend on someone remembering it.
BANNED_HOSTS = ('x.com', 'twitter.com', 't.co', 'grok.com', 'grokipedia.com')

EMAIL_RE = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')
DIGITS_RE = re.compile(r'(?<!\d)(?:\+?\d[\d\s().-]{7,}\d)(?!\d)')
DATE_ONLY_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def banned_host(url):
    """Return the banned domain a URL belongs to, or None."""
    if not isinstance(url, str):
        return None
    host = (urlsplit(url).hostname or '').lower()
    for banned in BANNED_HOSTS:
        if host == banned or host.endswith('.' + banned):
            return banned
    return None


def contact_hits(text):
    """Look for details that must never reach a public record: email addresses and
    long digit runs that look like phone numbers. Deliberately conservative."""
    if not isinstance(text, str):
        return []
    hits = EMAIL_RE.findall(text)
    for candidate in DIGITS_RE.findall(text):
        stripped = candidate.strip()
        if DATE_ONLY_RE.match(stripped):
            continue
        if sum(1 for c in stripped if c.isdigit()) >= 9:
            hits.append(stripped)
    return hits


def safe_url(url):
    """Only absolute http(s) URLs with a hostname may become links."""
    if not isinstance(url, str) or len(url) > 2048:
        return False
    parts = urlsplit(url.strip())
    return (parts.scheme in ('http', 'https')
            and bool(parts.hostname)
            and not any(c.isspace() for c in url))


def normalise_url(url):
    """Comparable form for duplicate detection. Fragments are dropped."""
    parts = urlsplit(url.strip())
    host = (parts.hostname or '').lower()
    path = parts.path or '/'
    if len(path) > 1:
        path = path.rstrip('/')
    netloc = host if not parts.port else f'{host}:{parts.port}'
    return urlunsplit((parts.scheme.lower(), netloc, path, parts.query, ''))


def record_paths(root, pattern='*.json'):
    base = _pathlib.Path(root) / 'knowledge'
    updates = (base / 'updates').resolve()
    return [path for path in sorted(base.rglob(pattern))
            if updates not in path.resolve().parents]


def source_id(url):
    """Stable identity for a source URL, derived from its normalised form.

    Two records citing the same document share this id without sharing a position or a title:
    the source is the same object, the readings of it are not.
    """
    if not safe_url(url):
        return None
    import hashlib
    return 'src-' + hashlib.sha256(normalise_url(url).encode('utf-8')).hexdigest()[:10]


def record_file(root, record_id):
    """Path of the record with this id, or None.

    The id and the filename are not guaranteed to match: a record may have been created by
    hand or renamed. Everything that writes to a record must use this, not a guessed path.
    """
    base = _pathlib.Path(root) / 'knowledge'
    candidate = base / f'{record_id}.json'
    if candidate.exists():
        return candidate
    for path in sorted(base.glob('*.json')):
        try:
            record = json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if isinstance(record, dict) and record.get('id') == record_id:
            return path
    return None


def iter_records(root):
    """Yield (path, record_or_None, parse_error_or_None)."""
    for path in record_paths(root):
        try:
            yield path, load(path), None
        except (OSError, ValueError) as exc:
            yield path, None, str(exc)


def visible_to(record, audience='public'):
    """True when the record's scope is at or below the audience."""
    if not isinstance(record, dict):
        return False
    visibility = record.get('visibility', 'public')
    if visibility not in AUDIENCE_RANK:
        return False
    return AUDIENCE_RANK[visibility] <= AUDIENCE_RANK.get(audience, 0)


def is_public(record, preview=False):
    if not isinstance(record, dict):
        return False
    if record.get('visibility') != 'public':
        return False
    allowed = ('approved', 'pending') if preview else ('approved',)
    return record.get('review_status') in allowed


def approved_month(record):
    """YYYY-MM of the latest approval, else the capture month, else 'undated'."""
    dates = [entry.get('at') for entry in record.get('review_history') or []
             if isinstance(entry, dict) and entry.get('status') == 'approved'
             and isinstance(entry.get('at'), str)]
    if dates:
        return max(dates)[:7]
    captured = record.get('captured_at')
    if isinstance(captured, str) and len(captured) >= 7:
        return captured[:7]
    return 'undated'


def public_evidence(record):
    """Evidence safe to render publicly: public, approved and a safe URL."""
    return [e for e in (record.get('evidence') or [])
            if isinstance(e, dict) and safe_url(e.get('url'))
            and e.get('visibility') == 'public' and e.get('review_status') == 'approved']



def fingerprint(record):
    """Stable content fingerprint of the exported shape of a record."""
    import hashlib
    payload = json.dumps({k: record.get(k) for k in PUBLIC_FIELDS},
                         sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()
