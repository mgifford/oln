"""Deterministic evidence revalidation.

The question is narrow on purpose: has the source a piece of evidence cites changed, and does
the recorded passage still appear? Software can answer that with an HTTP conditional request, a
content hash and a text comparison. It cannot decide whether a changed source still supports a
claim, so a changed source opens a review task instead of rewriting evidence or invalidating a
claim.

Adapted from the recapture-and-compare practice in the Research Archive Template by Dan Goodwin
(https://github.com/dcgoodwin2112/research-archive-template, MIT). The upstream revision reviewed
for OLN is recorded in `docs/ATTRIBUTION.md`; OLN's implementation is smaller and works from
claim-level evidence attached to a record, not from a per-source saved copy.
"""
import datetime
import hashlib
import html
import json
import re
import unicodedata
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

from .model import DATE_RE, iter_records, safe_url, today

USER_AGENT = 'Mozilla/5.0 (compatible; OLN evidence revalidation; Open Learning Network)'
MAX_BYTES = 2_000_000
MIN_DAYS = 30
CACHE_PATH = 'local/revalidation-cache.json'

SKIP_TAGS = {'script', 'style', 'noscript', 'svg', 'template', 'iframe', 'object'}


class _Text(HTMLParser):
    """Visible text only: no scripts, styles or navigation furniture is required to find a quote."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
        elif tag in ('p', 'div', 'li', 'br', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
                     'section', 'article', 'blockquote', 'td', 'th'):
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and self.skip:
            self.skip -= 1
        elif tag in ('p', 'div', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
                     'section', 'article', 'blockquote'):
            self.parts.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def visible_text(body, content_type=''):
    """Decoded visible text. A non-HTML response is returned as it is."""
    if isinstance(body, bytes):
        body = body.decode('utf-8', 'replace')
    if 'html' not in (content_type or '').lower() and not re.search(r'<(?:html|body|p|div)\b',
                                                                   body or '', re.I):
        return body or ''
    parser = _Text()
    try:
        parser.feed(body or '')
    except Exception:  # noqa: BLE001 - malformed markup is data, not a crash
        return body or ''
    return '\n'.join(parser.parts)


def normalise(text):
    """Comparison form: accents, quotation-mark style and whitespace do not decide a match."""
    value = unicodedata.normalize('NFKC', html.unescape(str(text or '')))
    for source, target in (('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"'),
                           ('\u2013', '-'), ('\u2014', '-'), ('\u00ad', ''),
                           ('\u200b', ''), ('\u200c', ''), ('\u200d', ''), ('\ufeff', '')):
        value = value.replace(source, target)
    # Quotation marks are punctuation, not evidence: a page may quote a word the recorded
    # passage leaves unquoted, and the two still say the same thing.
    value = re.sub(r'[\"\']', '', value)
    value = re.sub(r'\s+', ' ', value).strip().casefold()
    return value


def words(text):
    return re.findall(r'[a-z0-9]+', normalise(text))


def passage_present(quote, text):
    """True when every part of a quotation appears, in order, in the source text.

    An ellipsis in a recorded quotation marks an omission, so each part is checked separately.
    """
    parts = [part for part in re.split(r'\.\.\.|\u2026', normalise(quote)) if part.strip()]
    if not parts:
        return False
    haystack = normalise(text)
    start = 0
    for part in parts:
        found = haystack.find(part.strip(), start)
        if found < 0:
            return False
        start = found + len(part.strip())
    return True


def overlap(quote, text):
    """Share of the quotation's words that appear in the text, used only to word a state."""
    wanted = set(words(quote))
    if not wanted:
        return 0.0
    return len(wanted & set(words(text))) / len(wanted)


def classify(previous, response, checked_at=None):
    """Classify one source comparison. `response` is a fetch result, never an interpretation.

    Keys: status (int or None), body (bytes or str), headers (dict), error (str or None),
    not_modified (bool), url (str). A temporary failure never invalidates earlier evidence.
    """
    checked_at = checked_at or today()
    previous = previous or {}
    status = response.get('status')
    error = response.get('error')
    known_hash = previous.get('content_hash')
    quote = previous.get('quote') or ''
    state = 'source-unavailable'
    retrieval = 'temporarily-unavailable'
    note = ''

    if response.get('not_modified') or status == 304:
        state, retrieval = 'unchanged', 'ok'
        note = 'HTTP 304: the source has not changed since the recorded check'
    elif status in (404, 410):
        state, retrieval = 'source-gone', 'permanently-unavailable'
        note = f'HTTP {status}: the source is gone; the earlier evidence is preserved'
    elif status in (401, 403, 451):
        state, retrieval = 'source-unavailable', 'restricted'
        note = f'HTTP {status}: the source refuses access; this is not evidence of a change'
    elif status is None or error or (isinstance(status, int) and status >= 500) \
            or status in (408, 429):
        state, retrieval = 'source-unavailable', 'temporarily-unavailable'
        note = f'retrieval failed ({error or status}): the earlier evidence is preserved'
    elif isinstance(status, int) and 200 <= status < 300:
        body = response.get('body') or b''
        digest = hashlib.sha256(body if isinstance(body, bytes)
                                else body.encode('utf-8')).hexdigest()
        content_type = ''
        headers = response.get('headers') or {}
        for key, value in headers.items():
            if str(key).lower() == 'content-type':
                content_type = str(value)
                break
        text = visible_text(body, content_type)
        if known_hash and digest == known_hash:
            state, retrieval = 'unchanged', 'ok'
            note = 'content hash matches the recorded capture'
        elif quote and passage_present(quote, text):
            state, retrieval = 'evidence-intact', 'ok'
            note = 'the source changed, but the recorded passage is still present'
        elif quote:
            share = overlap(quote, text)
            if share >= 0.6:
                state, retrieval = 'passage-changed', 'ok'
                note = ('the source changed and the recorded passage is worded differently; '
                        f'{share:.0%} of its words remain')
            else:
                state, retrieval = 'passage-removed', 'ok'
                note = 'the source changed and the recorded passage is no longer present'
        else:
            state, retrieval = 'source-changed', 'ok'
            note = 'the source changed and no quotation was recorded to compare'
    else:
        note = f'unexpected HTTP status {status}: treated as unavailable, not as a change'

    return {
        'state': state,
        'retrieval_status': retrieval,
        'checked_at': checked_at,
        'content_hash': (hashlib.sha256(response.get('body') or b'').hexdigest()
                         if isinstance(status, int) and 200 <= status < 300
                         and response.get('body') is not None else previous.get('content_hash')),
        'quote_present': (True if state in ('unchanged', 'evidence-intact')
                          else False if quote else None),
        'note': note,
    }


def is_due(evidence, now=None, min_days=MIN_DAYS):
    """A proportionate schedule: an item with no check, or an older check, is due."""
    value = evidence.get('last_checked')
    if not isinstance(value, str) or not DATE_RE.fullmatch(value):
        return True
    now = now or today()
    try:
        last = datetime.date.fromisoformat(value)
        current = datetime.date.fromisoformat(now)
    except ValueError:
        return True
    return (current - last).days >= min_days


def load_cache(root):
    path = Path(root) / CACHE_PATH
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except ValueError:
        return {}


def save_cache(root, cache):
    path = Path(root) / CACHE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cache, indent=2, sort_keys=True) + '\n', encoding='utf-8')


def fetch_conditional(url, cache_entry=None, timeout=25, fetcher=None):
    """One conditional request. No retry, no User-Agent change, no workaround for a refusal."""
    headers = {'User-Agent': USER_AGENT}
    cache_entry = cache_entry or {}
    if cache_entry.get('etag'):
        headers['If-None-Match'] = cache_entry['etag']
    if cache_entry.get('last_modified'):
        headers['If-Modified-Since'] = cache_entry['last_modified']
    if fetcher is not None:
        return fetcher(url, headers)
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read(MAX_BYTES)
            return {'status': response.status, 'body': body,
                    'headers': dict(response.headers), 'error': None}
    except urllib.error.HTTPError as exc:
        return {'status': exc.code, 'body': b'', 'headers': dict(exc.headers or {}),
                'error': f'HTTP {exc.code}'}
    except Exception as exc:  # noqa: BLE001 - a transport failure is data
        return {'status': None, 'body': b'', 'headers': {}, 'error': str(exc)}


def cache_from(response):
    headers = {str(key).lower(): value for key, value in (response.get('headers') or {}).items()}
    return {'etag': headers.get('etag'), 'last_modified': headers.get('last-modified')}


def collect(root, record_id=None, include_pending=False, only_due=True, now=None,
            min_days=MIN_DAYS):
    """Evidence items to check, with the claims each one bears on. Private stays private."""
    items, skipped = [], {'private': 0, 'unapproved': 0, 'not_due': 0, 'unsafe_url': 0}
    for _path, record, _error in iter_records(root):
        if not isinstance(record, dict):
            continue
        if record.get('visibility') != 'public':
            skipped['private'] += 1
            continue
        if not include_pending and record.get('review_status') != 'approved':
            skipped['private'] += 1
            continue
        if record_id and record.get('id') != record_id:
            continue
        for index, evidence in enumerate(record.get('evidence') or [], 1):
            if not isinstance(evidence, dict):
                continue
            if evidence.get('visibility') != 'public':
                skipped['private'] += 1
                continue
            if not include_pending and evidence.get('review_status') != 'approved':
                skipped['unapproved'] += 1
                continue
            if not safe_url(evidence.get('url')):
                skipped['unsafe_url'] += 1
                continue
            if only_due and not is_due(evidence, now=now, min_days=min_days):
                skipped['not_due'] += 1
                continue
            items.append({'record': record['id'], 'index': index,
                          'claim': evidence.get('claim'), 'evidence': evidence})
    return items, skipped


def action_for(state):
    return {
        'unchanged': 'none',
        'evidence-intact': 'none',
        'source-changed': 'record a quotation and re-check the claim',
        'passage-changed': 'review the claim against the new wording',
        'passage-removed': 'review the claim; find an archived copy or withdraw the evidence',
        'source-unavailable': 'retry later; do not invalidate the evidence',
        'source-gone': 'review the claim; find an archived copy or withdraw the evidence',
        'contradiction-found': 'review the claim and surface the contradiction',
    }.get(state, 'review')


def run(root, record_id=None, include_pending=False, only_due=True, min_days=MIN_DAYS,
        fetcher=None, now=None, max_items=None):
    """Check each distinct source once, then classify every evidence item that cites it."""
    now = now or today()
    items, skipped = collect(root, record_id=record_id, include_pending=include_pending,
                             only_due=only_due, now=now, min_days=min_days)
    if max_items:
        items = items[:max_items]
    cache = load_cache(root)
    responses = {}
    for item in items:
        url = item['evidence']['url']
        if url in responses:
            continue
        response = fetch_conditional(url, cache.get(url), fetcher=fetcher)
        responses[url] = response
        if response.get('status') not in (304, 404, 410, 401, 403, 451):
            entry = cache_from(response)
            if entry.get('etag') or entry.get('last_modified'):
                cache[url] = entry
    rows, affected, counts = [], [], {}
    for item in items:
        evidence = item['evidence']
        url = evidence['url']
        result = classify(evidence, responses[url], checked_at=now)
        counts[result['state']] = counts.get(result['state'], 0) + 1
        row = {
            'record': item['record'],
            'claim': item['claim'],
            'url': url,
            'locator': evidence.get('locator'),
            'revision': evidence.get('revision'),
            'previous_last_checked': evidence.get('last_checked'),
            'state': result['state'],
            'retrieval_status': result['retrieval_status'],
            'checked_at': result['checked_at'],
            'content_hash': result['content_hash'],
            'quote_present': result['quote_present'],
            'action': action_for(result['state']),
            'note': result['note'],
        }
        rows.append(row)
        if result['state'] not in ('unchanged', 'evidence-intact'):
            affected.append({'record': item['record'], 'claim': item['claim'],
                             'state': result['state'], 'action': row['action'],
                             'url': url})
    save_cache(root, cache)
    return {
        'schema_version': 1,
        'generated_at': now,
        'checked': len(rows),
        'counts': dict(sorted(counts.items())),
        'skipped': skipped,
        'items': rows,
        'affected_claims': affected,
        'limits': [
            'A quotation matching its source does not establish that the source is correct.',
            'A deterministic change is not an interpretation: a changed source opens a review '
            'task and does not rewrite evidence or invalidate a claim.',
            'A temporary retrieval failure, refusal or rate limit is reported as unavailable and '
            'never as evidence of a change.',
            'Contradictory evidence is a research finding, not a revalidation state; record it '
            'as a separate evidence item with stance challenges.',
        ],
    }


def write_report(root, report, path=None):
    path = Path(path) if path else Path(root) / f'reports/evidence-revalidation-{today()}.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return path
