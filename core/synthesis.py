"""Deterministic checks for evidence-backed synthesis.

A report can be well formed and still cite the wrong number, quote a passage that no evidence
contains, or present an unverified claim as verified. These checks catch the mechanical
failures and leave meaning to a reviewer:

* a cited record or claim exists and is public;
* a quotation appears in the cited claim or its attached evidence;
* a figure appears in the cited scope;
* private evidence is not quoted;
* stale evidence and challenging evidence are not silently omitted;
* verification language does not exceed the claim's own review.

The output is a list of problems, not a truth judgement. A correct citation is not proof that
the sentence says what the evidence says.

Adapted from the report-checking practice in the Research Archive Template by Dan Goodwin
(https://github.com/dcgoodwin2112/research-archive-template, MIT), which checks report numbers
and quotations against its facts sheet. OLN checks against claims, evidence and record summaries
because it does not have a separate facts database. Upstream revision: see `docs/ATTRIBUTION.md`.
"""
import fnmatch
import re
from pathlib import Path

from .model import iter_records, safe_url
from .revalidation import normalise

CITE = re.compile(r'\[([^\]]+)\](?!\()')
ID = re.compile(r'^[a-z0-9][a-z0-9-]*$')
ISO = re.compile(r'(?<![\w-])\d{4}-\d\d-\d\d(?![\w-])')
NUM = re.compile(r'(?<![\w.,/])(\d[\d,]*(?:\.\d+)?)(%|st|nd|rd|th)?(?![\w/]|[.,]\d)')
QUOTE = re.compile(r'"([^"]*)"|“([^”]*)”')
# A figure that names a document, provision or version rather than reporting a measurement.
REF = re.compile(r'(?:§+\s*|\b(?:EO|E\.O\.|Executive Order|Section|Sec\.|H\.\s?R\.|'
                 r'RIN|Bulletin|Public Law|Pub\. ?L\.|[Ii]ssue)\s+(?:No\.\s*)?#?)\d[\w.-]*'
                 r'|(?<![\w&])#\d+\b|\b[A-Z]{2,}\s\d+(?:\.\d+)*\b|\b[A-Z][A-Za-z]*[A-Z]\w*[ \u00a0]\d+\.\d+\b')
CHALLENGE_WORDS = ('challenge', 'challenged', 'contradict', 'disagree', 'disputed',
                   'however', 'but ', 'although', 'whereas', 'conflict')
STALE = ('passage-changed', 'passage-removed', 'source-gone', 'source-unavailable')


def _is_private(record):
    return record.get('visibility') != 'public'


def corpus(root):
    """Public records, addressable claims, the text a citation supports, and private quotes."""
    records, claims, private_quotes, private_ids = {}, {}, [], set()
    for _path, record, _error in iter_records(root):
        if not isinstance(record, dict) or not record.get('id'):
            continue
        if _is_private(record):
            private_ids.add(record['id'])
            for item in record.get('evidence') or []:
                if isinstance(item, dict) and item.get('quote'):
                    private_quotes.append(item['quote'])
            continue
        records[record['id']] = record
        for item in record.get('evidence') or []:
            if isinstance(item, dict) and item.get('visibility') != 'public' \
                    and item.get('quote'):
                private_quotes.append(item['quote'])
        for claim in record.get('claims') or []:
            if not isinstance(claim, dict) or not claim.get('id'):
                continue
            key = f"{record['id']}#{claim['id']}"
            attached = [item for item in record.get('evidence') or []
                        if isinstance(item, dict) and item.get('claim') == claim['id']
                        and item.get('visibility') == 'public'
                        and item.get('review_status') == 'approved']
            claims[key] = {
                'record': record,
                'claim': claim,
                'evidence': attached,
                'text': ' '.join([
                    claim.get('text') or '',
                    *(str(item.get('quote') or '') for item in attached),
                    *(str(item.get('summary') or '') for item in attached),
                ]),
            }
    return records, claims, private_quotes, private_ids


def _scope(citations, records, claims, private_ids=frozenset()):
    parts, errors, private = [], [], []
    for value in citations:
        if '#' in value:
            record_id, claim_id = value.split('#', 1)
        else:
            record_id, claim_id = value, ''
        if not ID.fullmatch(record_id) or (claim_id and not ID.fullmatch(claim_id)):
            errors.append(f'citation [{value}] is not a record or record#claim id')
            continue
        if record_id not in records:
            if record_id in private_ids:
                private.append(record_id)
            else:
                errors.append(f'citation [{value}] names no record')
            continue
        if claim_id:
            key = f'{record_id}#{claim_id}'
            if key not in claims:
                errors.append(f'[{value}]: record {record_id} has no claim {claim_id}')
                continue
            entry = claims[key]
            parts.append(entry['text'])
        else:
            record = records[record_id]
            parts.append(' '.join(str(record.get(key) or '') for key in
                                  ('title', 'summary', 'notes')))
            for claim in record.get('claims') or []:
                if isinstance(claim, dict):
                    parts.append(str(claim.get('text') or ''))
                    parts.append(str((claim.get('review') or {}).get('note') or ''))
            for item in record.get('evidence') or []:
                if isinstance(item, dict) and item.get('visibility') == 'public' \
                        and item.get('review_status') == 'approved':
                    parts.append(str(item.get('quote') or ''))
                    parts.append(str(item.get('summary') or ''))
    return ' '.join(parts), errors, private


def numbers(text):
    text = REF.sub(' ', text)
    found = set(ISO.findall(text))
    text = ISO.sub(' DATE ', text)
    for match in NUM.finditer(text):
        value = match.group(1).replace(',', '')
        if match.group(2) == '%' or '.' in value or len(value) >= 2:
            found.add(value)
    return found


def quotations(text):
    return [match.group(1) or match.group(2) or ''
            for match in QUOTE.finditer(text)
            if len((match.group(1) or match.group(2) or '').split()) >= 4]


def paragraphs(text):
    """Yield (line, paragraph) for prose; headings, code fences and HTML comments are skipped."""
    buffer, start, fence = [], 0, False
    for number, line in enumerate(text.split('\n'), 1):
        if line.strip().startswith('```'):
            fence = not fence
            line = ''
        if fence or not line.strip() or line.lstrip().startswith('#'):
            if buffer:
                yield start, '\n'.join(buffer)
            buffer = []
            continue
        if not buffer:
            start = number
        buffer.append(re.sub(r'^\s*(?:\d+[.)]|[-*+])\s+', '', line))
    if buffer:
        yield start, '\n'.join(buffer)


def _clean(text):
    text = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    text = re.sub(r'`([^`\n]*)`', ' ', text)
    text = re.sub(r'\]\((<[^>]*>|[^)\s]*)\)', ']', text)
    text = re.sub(r'<https?://[^>]*>|https?://\S+', ' ', text)
    return CITE.sub(' ', text)


def check_text(root, text, path='report.md'):
    records, claims, private_quotes, private_ids = corpus(root)
    problems = []
    for line, paragraph in paragraphs(text):
        if '<!-- nolint -->' in paragraph:
            continue
        citations = [part.strip() for match in CITE.finditer(paragraph)
                     for part in match.group(1).split(',') if part.strip()]
        prose = _clean(paragraph)
        scope, errors, private_citations = _scope(citations, records, claims, private_ids)
        for error in errors:
            problems.append({'line': line, 'severity': 'error', 'message': error, 'path': path})
        for record_id in private_citations:
            problems.append({'line': line, 'severity': 'error',
                             'message': f'[{record_id}] is not a public record and cannot be '
                                        f'cited in a public report', 'path': path})
        if not citations:
            problems.append({'line': line, 'severity': 'warning',
                             'message': 'paragraph has no citation; a reader cannot trace it',
                             'path': path})
            scope = ' '.join(
                ' '.join(str(record.get(key) or '') for key in ('title', 'summary'))
                for record in records.values())
        haystack = normalise(scope)
        for number in sorted(numbers(prose)):
            if number not in numbers(scope):
                problems.append({'line': line, 'severity': 'error',
                                 'message': f'number {number} is not in the cited claim, '
                                            f'evidence or record', 'path': path})
        for quote in quotations(paragraph):
            if normalise(quote) not in haystack:
                problems.append({'line': line, 'severity': 'error',
                                 'message': f'quotation is not in the cited scope: '
                                            f'"{quote[:70]}"', 'path': path})
        for private_quote in private_quotes:
            if len(private_quote.split()) >= 4 and normalise(private_quote) in normalise(prose):
                problems.append({'line': line, 'severity': 'error',
                                 'message': 'quotation matches private evidence; private '
                                            'evidence must not enter a public report',
                                 'path': path})
        cited_claims = [claims[value] for value in citations if '#' in value
                        and value in claims]
        for entry in cited_claims:
            status = (entry['claim'].get('review') or {}).get('status', 'unreviewed')
            if status != 'confirmed' and re.search(r'\bverified\b|\bverification\b',
                                                   prose, re.I):
                problems.append({'line': line, 'severity': 'warning',
                                 'message': f'[{entry["record"]["id"]}#'
                                            f'{entry["claim"]["id"]}] is {status}; the paragraph '
                                            f'uses verification language',
                                 'path': path})
            states = [((item.get('revalidation') or {}).get('state'))
                      for item in entry['evidence']]
            if any(state in STALE for state in states):
                problems.append({'line': line, 'severity': 'warning',
                                 'message': f'[{entry["record"]["id"]}#'
                                            f'{entry["claim"]["id"]}] rests on evidence that may '
                                            f'be stale; say so', 'path': path})
            challenges = [item for item in entry['evidence']
                          if item.get('stance') == 'challenges']
            if challenges and not any(word in prose.lower() for word in CHALLENGE_WORDS):
                problems.append({'line': line, 'severity': 'warning',
                                 'message': f'[{entry["record"]["id"]}#'
                                            f'{entry["claim"]["id"]}] has challenging evidence '
                                            f'that this paragraph does not mention', 'path': path})
    return problems


def check_path(root, path):
    path = Path(path)
    return check_text(root, path.read_text(encoding='utf-8'), path.name)


def report(problems):
    errors = [p for p in problems if p['severity'] == 'error']
    warnings = [p for p in problems if p['severity'] == 'warning']
    return {
        'schema_version': 1,
        'errors': len(errors),
        'warnings': len(warnings),
        'problems': problems,
        'limits': [
            'Structural validation does not establish the semantic truth of a report.',
            'A number or quotation can be cited correctly and still be used for the wrong thing.',
            'Single-digit figures, paraphrase and implicit contradiction are not checked.',
        ],
    }


def main_paths(root, paths=(), skip=()):
    paths = [Path(item) for item in paths]
    if not paths:
        paths = sorted((Path(root) / 'reports').glob('*.md'))
        paths = [path for path in paths
                 if not any(fnmatch.fnmatch(path.name, pattern) for pattern in skip)]
    return [problem for path in paths for problem in check_path(root, path)]
