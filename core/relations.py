"""Typed relations between a record and another record or an upstream identifier (ADR 0020).

`related` says two records belong together. A relation says how, how sure the node is, and
for which upstream version: "this software implements that specification (documented, against
1.1)", "this standard may complement that building block (proposed)".

The vocabulary is deliberately small. Several relationships a reader might expect are already
expressed elsewhere and are not repeated here:

| Wanted | Where it lives |
|---|---|
| related to | `related` |
| supersedes (between OLN records) | `supersedes` (ADR 0015) |
| defines, or an upstream spec superseding another | a claim with evidence on the record |
| exposes an API or MCP server, provides skills | `sources[].role` (ADR 0018) |
| maintained by, governed by a named organisation | the source's `position`; OLN has no organisation records |

A relation's status says what kind of statement it is:

- `documented`: an upstream source says so. It must name a claim in the same record that has
  supporting evidence, so the relation is never stronger than its evidence.
- `proposed`: a person or a model thinks the relation is worth investigating. Not a finding.
- `hypothesis`: an inference with no source behind it yet. Never rendered as fact.

A relation is reviewed with the record that holds it: it is public only when the record is
approved, and it changes only through a staged update, like every other field.

By default the record is the subject. A map record can name another subject with `subject_url`
and `subject_label` ("DHIS2 v41 was tested against Digital Registries 23Q4"), so products and
specifications stay distinct upstream identifiers without an OLN record for each.
"""
from .model import DATE_RE, ID_RE, safe_url

RELATION_TYPES = {
    'implements': 'Software that implements the target specification.',
    'partially-implements': 'Software that meets some, not all, of the target specification.',
    'tested-against': 'Software that was assessed against the target specification. Name the '
                      'assessment and its result in the claim.',
    'deployed-in': 'Software used in the target deployment or programme.',
    'depends-on': 'A component or specification that needs the target to work.',
    'extends': 'A specification or profile that adds to the target without replacing it.',
    'governed-by': 'A resource whose decisions are made by the target body or process.',
    'complements': 'Covers a different concern from the target, and the two are used together.',
    'overlaps': 'Covers some of the same concern as the target; the boundary needs a decision.',
    'conflicts-with': 'Requirements or approaches that cannot both hold.',
    'aligns-with': 'May fit with the target. Use with proposed or hypothesis status for a '
                   'potential alignment that merits investigation.',
}
STATUSES = ('documented', 'proposed', 'hypothesis')
DRAFTED_BY = ('person', 'model')
STATUS_LABELS = {'documented': 'documented', 'proposed': 'proposed, not a finding',
                 'hypothesis': 'hypothesis, not a finding'}


def label(kind):
    return kind.replace('-', ' ')


def relation_errors(record):
    """Local rules for one record's relations list. Returns a list of error strings."""
    value = record.get('relations')
    if not isinstance(value, list) or not value:
        return ['relations must be a non-empty list']
    errors, seen = [], set()
    claims = {c.get('id'): c for c in record.get('claims') or [] if isinstance(c, dict)}
    supported = {item.get('claim') for item in record.get('evidence') or []
                 if isinstance(item, dict) and item.get('stance', 'informs') == 'supports'}
    for index, item in enumerate(value, 1):
        where = f'relations item {index}'
        if not isinstance(item, dict):
            errors.append(f'{where} must be an object')
            continue
        kind = item.get('type')
        if kind not in RELATION_TYPES:
            errors.append(f'{where}: type must be one of {", ".join(RELATION_TYPES)}')
        target, url = item.get('target'), item.get('target_url')
        if bool(target) == bool(url):
            errors.append(f'{where}: give exactly one of target (a record id) or target_url')
        elif target is not None:
            if not isinstance(target, str) or not ID_RE.fullmatch(target):
                errors.append(f'{where}: target must match [a-z0-9][a-z0-9-]*')
            elif target == record.get('id'):
                errors.append(f'{where}: a record cannot relate to itself')
        elif not isinstance(url, str) or not url.startswith(('https://', 'http://')) \
                or not safe_url(url):
            errors.append(f'{where}: target_url must be an http(s) URL')
        if url and not isinstance(item.get('target_label'), str):
            errors.append(f'{where}: target_url needs a target_label')
        subject = item.get('subject_url')
        if subject is not None or 'subject_label' in item:
            if not isinstance(subject, str) or not subject.startswith(('https://', 'http://')) \
                    or not safe_url(subject):
                errors.append(f'{where}: subject_url must be an http(s) URL')
            elif subject == url:
                errors.append(f'{where}: a subject cannot relate to itself')
            if not isinstance(item.get('subject_label'), str):
                errors.append(f'{where}: subject_url needs a subject_label')
        status = item.get('status')
        if status not in STATUSES:
            errors.append(f'{where}: status must be one of {", ".join(STATUSES)}')
        claim = item.get('claim')
        if claim is not None and claim not in claims:
            errors.append(f'{where}: claim {claim!r} is not a claim in this record')
        if status == 'documented':
            if not claim:
                errors.append(f'{where}: a documented relation names the claim that carries '
                              'its evidence')
            elif claim in claims and claim not in supported:
                errors.append(f'{where}: claim {claim!r} has no supporting evidence, so the '
                              'relation cannot be documented; use proposed')
        observed = item.get('observed')
        if observed is not None and (not isinstance(observed, str)
                                     or not DATE_RE.fullmatch(observed)):
            errors.append(f'{where}: observed must be an ISO date (YYYY-MM-DD)')
        for key in ('version', 'note', 'target_label', 'subject_label'):
            if key in item and not isinstance(item[key], str):
                errors.append(f'{where}: {key} must be a string')
        if 'drafted_by' in item and item['drafted_by'] not in DRAFTED_BY:
            errors.append(f'{where}: drafted_by must be one of {", ".join(DRAFTED_BY)}')
        key = (subject, kind, target or url)
        if key in seen:
            errors.append(f'{where}: repeats {label(kind or "")} {target or url}')
        seen.add(key)
    return errors


def render(record, prefix='', esc=str, titles=None, record_base=None):
    """HTML list of a record's relations, grouped so proposals never read as findings."""
    relations = [r for r in record.get('relations') or [] if isinstance(r, dict)]
    if not relations:
        return ''
    titles = titles or {}
    groups = []
    for status in STATUSES:
        items = []
        for item in relations:
            if item.get('status') != status:
                continue
            if item.get('target'):
                name = titles.get(item['target'], item['target'])
                if record_base is None:
                    href = f'{prefix}index.html#{item["target"]}'
                else:
                    href = f'{record_base}{item["target"]}/'
                link = f'<a href="{esc(href)}">{esc(name)}</a>'
            else:
                link = (f'<a href="{esc(item["target_url"])}">'
                        f'{esc(item.get("target_label") or item["target_url"])}</a>')
            extra = [esc(item['version'])] if item.get('version') else []
            if item.get('observed'):
                extra.append(f'observed {esc(item["observed"])}')
            if item.get('drafted_by') == 'model':
                extra.append('drafted by a model')
            meta = f' <span class="meta">({"; ".join(extra)})</span>' if extra else ''
            note = f' {esc(item["note"])}' if item.get('note') else ''
            if item.get('subject_url'):
                subject = (f'<a href="{esc(item["subject_url"])}">'
                           f'{esc(item.get("subject_label") or item["subject_url"])}</a>')
                phrase = f'{subject} {esc(label(item["type"]))}'
            else:
                phrase = esc(label(item['type']).capitalize())
            items.append(f'<li>{phrase} {link}{meta}.{note}</li>')
        if items:
            groups.append(f'<p class="meta">Relations: {STATUS_LABELS[status]}</p>'
                          f'<ul>{"".join(items)}</ul>')
    return '<div class="relations">' + ''.join(groups) + '</div>'
