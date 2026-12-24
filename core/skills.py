"""Rendered guidance sheets for records of type skill.

A sheet is a reviewed note *about* a skill that somebody else maintains. It is deliberately
not a skill package: nothing is installed, no format is invented, and the upstream project
stays the source of the skill itself. The sheet exists so a tool or a person can read what a
record claims, at which upstream revision it was read, and under which licence.

The "render, don't install" convention is adapted from Fabric
(https://github.com/danielmiessler/Fabric, MIT), whose `--print-prompt` exports a composed
prompt for another tool to consume. The provenance and licence fields here are this node's
own; Fabric patterns have neither.
"""
import json

from .mdtext import md_escape, md_link
from .model import approved_month, esc, public_evidence, paragraphs as _paragraphs

SHEET_NOTICE = ('A reviewed note about a skill. It is not a skill package, nothing here is '
                'installable, and approval is not verification.')

def _before_use(pinned):
    first = ('Open the upstream guidance at the revision above and confirm it still says this.'
             if pinned else
             'Pin the revision you reviewed before passing this on; the source is named, but '
             'no version is.')
    return (
        first,
        'If you adapt it, record what you changed and why; do not present the adaptation as '
        'the upstream skill.',
        'Prefer sending an improvement upstream over publishing another copy.',
    )


def _base(cfg, base=''):
    return (base or cfg.get('base_url') or '').rstrip('/')


def _licence_for(url, licences):
    if not licences:
        return None
    key = str(url or '').rstrip('/')
    return licences.get(key) or licences.get(key.lower())


def _revision_text(source, licences):
    revision = source.get('revision')
    parts = []
    licence = _licence_for(source.get('url'), licences)
    if licence:
        parts.append(f'licence {licence}')
    if revision:
        parts.append(f'reviewed at revision {revision}')
    else:
        parts.append('revision not pinned')
    return ', '.join(parts)


def _source_label(source):
    return source.get('title') or source.get('url', '')


def sheet_markdown(cfg, record, base='', licences=None):
    """One self-contained Markdown sheet. Links are absolute when base_url is configured."""
    base = _base(cfg, base)

    def link(page):
        return f'{base}/{page}' if base else page

    title = record.get('title', '')
    lines = [f'# Guidance: {md_escape(title)}', '']
    if record.get('review_status') != 'approved':
        lines += [f'**Not published.** Review status: {md_escape(record.get("review_status", ""))}. '
                  'This text is a candidate, not a reviewed note.', '']
    lines += [SHEET_NOTICE, '']
    if record.get('summary'):
        lines += [md_escape(record['summary']), '']
    for block in str(record.get('notes') or '').split('\n\n'):
        if block.strip():
            lines += [md_escape(block.strip()), '']

    facts = [f'Approved {md_escape(approved_month(record))}',
             f'Type: {md_escape(record.get("type", "skill"))}',
             f'Verification: {md_escape(record.get("verification", "unverified"))}']
    if record.get('topics'):
        facts.append('Topics: ' + md_escape(', '.join(record['topics'])))
    lines += ['## Provenance', '', '- ' + ' | '.join(facts)]

    sources = [s for s in (record.get('sources') or [])
               if isinstance(s, dict) and s.get('url')]
    if sources:
        for source in sources:
            lines.append(f'- {md_link(_source_label(source), source["url"])} '
                         f'({md_escape(_revision_text(source, licences))})')
            if source.get('position'):
                lines.append(f'- What this source says: {md_escape(source["position"])}')
        if not any(source.get('revision') for source in sources):
            lines += ['', 'The revision this guidance was read at is not recorded, so its '
                      'provenance is unverified. Pin the revision before treating the sheet '
                      'as a claim about a specific version.']
    else:
        lines.append('- No source is recorded for this skill.')
    lines.append('')

    evidence = public_evidence(record)
    lines += ['## Evidence', '']
    if evidence:
        for item in evidence:
            label = item.get('summary') or item.get('type') or 'evidence'
            stance = item.get('stance')
            line = f'- {md_link(label, item["url"])}'
            if stance:
                line += f' — stance: {md_escape(stance)}'
            if item.get('limitations'):
                line += f' (limits: {md_escape(item["limitations"])})'
            lines.append(line)
    else:
        lines.append('- No reviewed evidence is attached to this record yet.')
    lines.append('')

    annotations = [a for a in (record.get('annotations') or []) if isinstance(a, dict)]
    if annotations:
        lines += ['## Local readings', '']
        for annotation in annotations:
            who = annotation.get('node') or annotation.get('by') or 'a peer node'
            when = annotation.get('at')
            revision = annotation.get('on_revision')
            meta = f'{md_escape(who)}'
            if when:
                meta += f', {md_escape(when)}'
            if revision:
                meta += f', on revision {md_escape(revision)}'
            body = annotation.get('body') or ''
            lines.append(f'- {md_escape(body)} ({meta})')
        lines.append('')

    lines += ['## Before you use it', '']
    pinned = any(source.get('revision') for source in sources)
    lines += [f'- {md_escape(item)}' for item in _before_use(pinned)]
    lines.append('')
    lines.append('This sheet is generated from a reviewed record. Change the record, not the '
                 'sheet.')
    lines.append('')
    licence = md_escape(cfg.get('content_licence', 'unknown'))
    repo = cfg.get('repository', '')
    corrections = (' Corrections welcome: ' + md_link('open an issue', repo + '/issues')
                   if repo else '')
    lines += [f'Sheet licence: {licence}; the upstream skill keeps its own licence '
              f'above. Published by {md_escape(cfg.get("name", ""))}.' + corrections, '']
    lines.append('Record: ' + md_link(record.get('id', ''),
                                      link('index.html') + '#' + record.get('id', '')))
    lines.append('')
    return '\n'.join(lines)


def sheet_body_html(cfg, record, prefix='../', licences=None):
    """The body of one sheet page; build() wraps it in the node page template."""
    rid = esc(record.get('id', ''))
    parts = [f'<h2>{esc(record.get("title", ""))}</h2>']
    if record.get('review_status') != 'approved':
        parts.append(f'<p><strong>Not published.</strong> Review status: '
                     f'{esc(record.get("review_status", ""))}.</p>')
    parts.append(f'<p class="meta">{esc(SHEET_NOTICE)}</p>')
    if record.get('summary'):
        parts.append(f'<p>{esc(record["summary"])}</p>')
    if record.get('notes'):
        parts.append(_paragraphs(record['notes']))
    facts = [f'Approved {esc(approved_month(record))}',
             f'Type: {esc(record.get("type", "skill"))}',
             f'Verification: {esc(record.get("verification", "unverified"))}']
    if record.get('topics'):
        facts.append('Topics: ' + esc(', '.join(record['topics'])))
    parts.append(f'<p class="meta">{" | ".join(facts)}</p>')

    sources = [s for s in (record.get('sources') or [])
               if isinstance(s, dict) and s.get('url')]
    if sources:
        items = []
        for source in sources:
            item = (f'<li><a href="{esc(source["url"])}">{esc(_source_label(source))}</a> '
                    f'<span class="meta">({esc(_revision_text(source, licences))})</span>')
            if source.get('position'):
                item += f'<br>What this source says: {esc(source["position"])}'
            items.append(item + '</li>')
        parts.append(f'<h3>Provenance</h3><ul>{"".join(items)}</ul>')
        if not any(source.get('revision') for source in sources):
            parts.append('<p>The revision this guidance was read at is not recorded, so its '
                         'provenance is unverified. Pin the revision before treating the '
                         'sheet as a claim about a specific version.</p>')
    else:
        parts.append('<p>No source is recorded for this skill.</p>')

    evidence = public_evidence(record)
    if evidence:
        items = ''.join(
            '<li><a href="{url}">{label}</a>{stance}{limits}</li>'.format(
                url=esc(item['url']),
                label=esc(item.get('summary') or item.get('type') or 'evidence'),
                stance=f' — stance: {esc(item["stance"])}' if item.get('stance') else '',
                limits=(f' (limits: {esc(item["limitations"])})'
                        if item.get('limitations') else ''))
            for item in evidence)
        parts.append(f'<h3>Evidence</h3><ul>{items}</ul>')
    else:
        parts.append('<h3>Evidence</h3><p>No reviewed evidence is attached to this record yet.</p>')

    annotations = [a for a in (record.get('annotations') or []) if isinstance(a, dict)]
    if annotations:
        items = []
        for annotation in annotations:
            who = annotation.get('node') or annotation.get('by') or 'a peer node'
            meta = esc(who) + (f', {esc(annotation["at"])}' if annotation.get('at') else '')
            if annotation.get('on_revision'):
                meta += f', on revision {esc(annotation["on_revision"])}'
            items.append(f'<li>{esc(annotation.get("body", ""))} '
                         f'<span class="meta">({meta})</span></li>')
        parts.append(f'<h3>Local readings</h3><ul>{"".join(items)}</ul>')

    pinned = any(source.get('revision') for source in sources)
    steps = ''.join(f'<li>{esc(item)}</li>' for item in _before_use(pinned))
    parts.append(f'<h3>Before you use it</h3><ul>{steps}</ul>')
    parts.append('<p>This sheet is generated from a reviewed record. Change the record, not '
                 'the sheet.</p>')
    parts.append(f'<p class="meta">Record: <a href="{prefix}records/{rid}/">{rid}</a> | '
                 f'<a href="{rid}.md">Markdown sheet</a></p>')
    return ''.join(parts)


def index_entries(cfg, records, base='', licences=None):
    """Machine-readable index of the sheets. Deterministic: no timestamp, no counters."""
    base = _base(cfg, base)

    def link(page):
        return f'{base}/{page}' if base else page

    sheets = []
    for record in records:
        sources = [s for s in (record.get('sources') or [])
                   if isinstance(s, dict) and s.get('url')]
        sheets.append({
            'id': record.get('id', ''),
            'title': record.get('title', ''),
            'summary': record.get('summary', ''),
            'verification': record.get('verification', 'unverified'),
            'topics': list(record.get('topics') or []),
            'approved': approved_month(record),
            'record': link('index.html') + '#' + record.get('id', ''),
            'sheet': link('skills/' + record.get('id', '') + '.md'),
            'html': link('skills/' + record.get('id', '') + '.html'),
            'upstream': [{
                'url': source['url'],
                'title': source.get('title', ''),
                'licence': _licence_for(source['url'], licences),
                'revision': source.get('revision'),
                'pinned': bool(source.get('revision')),
                'position': source.get('position', ''),
            } for source in sources],
        })
    return {
        'schema_version': 1,
        'kind': 'guidance-sheet-index',
        'installable': False,
        'note': ('Reviewed notes about externally maintained skills. Nothing here is a skill '
                 'package; read a sheet, then fetch the skill from the upstream revision it '
                 'names.'),
        'node': {
            'id': cfg.get('id', ''),
            'name': cfg.get('name', ''),
            'url': cfg.get('base_url', ''),
        },
        'content_licence': cfg.get('content_licence', 'unknown'),
        'sheets': sheets,
    }


def index_body_html(cfg, records, licences=None):
    parts = ['<h2>Skill guidance</h2>',
             '<p>Reviewed notes about skills that other projects maintain. A sheet names the '
             'upstream source, its licence and the revision the guidance was read at. '
             'Nothing here is a package: read the sheet, then get the skill from upstream.</p>']
    parts.append('<p class="meta">New to OLN? '
                 '<a href="../how-oln-works.html">How OLN works</a> explains the shared '
                 'learning commons. A skill note is a source-linked description, not an '
                 'evaluation.</p>')
    if not records:
        parts.append('<p>No skill records yet. A record of type <code>skill</code> gets a '
                     'sheet once it is approved.</p>')
        return ''.join(parts)
    rows = []
    for record in records:
        rid = esc(record.get('id', ''))
        sources = [s for s in (record.get('sources') or [])
                   if isinstance(s, dict) and s.get('url')]
        pinned = [s['revision'] for s in sources if s.get('revision')]
        provenance = (f'reviewed at revision {esc(pinned[0])}' if pinned
                      else 'revision not pinned')
        rows.append(
            f'<li><a href="{rid}.html">{esc(record.get("title", ""))}</a> '
            f'<span class="meta">{provenance}</span><br>{esc(record.get("summary", ""))} '
            f'<br><a href="{rid}.md">Markdown sheet</a></li>')
    parts.append(f'<ul>{"".join(rows)}</ul>')
    parts.append('<p class="meta"><a href="index.json">Machine index</a> for tools that '
                 'want the list without parsing this page.</p>')
    parts.append('<p class="meta">The render-don\'t-install convention is adapted from '
                 '<a href="https://github.com/danielmiessler/Fabric">Fabric</a> (MIT).</p>')
    return ''.join(parts)


def index_json_text(cfg, records, base='', licences=None):
    return json.dumps(index_entries(cfg, records, base=base, licences=licences),
                      indent=2, ensure_ascii=False) + '\n'
