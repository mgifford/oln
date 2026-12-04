"""Static public build.

Rendering only. Record primitives live in core.model; validation in core.validate.
No node identity, owner or product name is hardcoded here: everything comes from
config/node.json.
"""
import hashlib, json, shutil
from pathlib import Path
from .model import safe_url
from .model import (ROOT, esc, load, iter_records, is_public, PUBLIC_FIELDS, slug,
                    source_id, AUDIENCE_RANK, visible_to, ID_RE, approved_month,
                    public_evidence as _public_evidence)
from .mdtext import md_escape as _md_escape, md_url as _md_url, md_link as _md_link
from . import skills as skill_sheets
from .events import load_events, describe
from .federation import MANIFEST_VERSION
from .sources import source_change_gaps, load_registry as load_source_registry
from .validate import export_errors

TYPE_LABELS = {
    'resource': 'Resources', 'project': 'Projects', 'practice': 'Practices',
    'skill': 'Skills', 'question': 'Questions', 'experiment': 'Experiments',
    'lesson': 'Lessons', 'disagreement': 'Disagreements', 'evidence': 'Evidence',
}

CSS = (
    'body{font:1.1rem/1.6 system-ui;max-width:78ch;margin:auto;padding:1rem;'
    'color-scheme:light dark;background:Canvas;color:CanvasText;overflow-wrap:break-word}'
    'a{overflow-wrap:anywhere;color:LinkText}'
    ':focus-visible{outline:3px solid;outline-offset:3px}'
    'article{border-block-start:1px solid;padding-block:1rem}'
    '.meta{font-size:1rem}'
    '.needs-review{border:2px solid;padding:.5rem .75rem}'
    'nav ul{display:flex;flex-wrap:wrap;gap:.75rem;list-style:none;padding:0}'
    'input,select,textarea,button{font:inherit;max-width:100%}'
    '[hidden]{display:none}'
    '@media print{nav{display:none}article{break-inside:avoid}}'
)


def records(root, preview=False, audience='public'):
    """Exported record shapes, filtered by audience scope and review status."""
    result, ids = [], set()
    for _, r, _error in iter_records(root):
        if not visible_to(r, audience):
            continue
        allowed = ('approved', 'pending') if preview else ('approved',)
        if r.get('review_status') not in allowed:
            continue
        if r['id'] in ids:
            raise ValueError(f'duplicate id {r["id"]}')
        ids.add(r['id'])
        item = {k: r[k] for k in PUBLIC_FIELDS if k in r}
        item['sources'] = [
            {'id': source_id(s['url']),
             **{k: s[k] for k in ('url', 'title', 'position', 'revision', 'role')
                if k in s}}
            for s in r.get('sources', []) if safe_url(s.get('url'))
        ]
        item['media'] = [
            {k: m[k] for k in ('path', 'alt', 'caption', 'credit', 'width', 'height')
             if k in m}
            for m in r.get('media', [])
            if isinstance(m, dict) and isinstance(m.get('path'), str)
            and m['path'].startswith('media/') and '..' not in m['path']
        ]
        item['evidence'] = [
            {k: e[k] for k in ('url', 'type', 'stance', 'summary', 'limitations',
                               'visibility', 'review_status', 'claim') if k in e}
            for e in r.get('evidence', [])
            if isinstance(e, dict) and safe_url(e.get('url'))
            and e.get('visibility') == 'public' and e.get('review_status') == 'approved'
        ]
        result.append(item)
    return result


def _paragraphs(text):
    return ''.join(f'<p>{esc(block)}</p>' for block in str(text).split('\n\n') if block.strip())


def _nav(cfg, current, preview, prefix=''):
    repo = cfg.get('repository', '')
    items = [('index.html', 'Knowledge library'), ('topics/index.html', 'Topics'),
             ('sources.html', 'Sources'), ('events/index.html', 'Events'),
             ('guides/index.html', 'Guides'), ('skills/index.html', 'Skills'),
             ('disagreements.html', 'Disagreements'), ('connections.html', 'Connections'),
             ('gaps.html', 'Gaps'), ('contribute.html', 'Contribute')]
    if repo:
        items.append((repo + '/blob/main/governance/GOVERNANCE.md', 'Governance'))
        items.append((repo, 'Repository'))
    links = ''.join(
        '<li><a href="{href}"{current}>{label}</a></li>'.format(
            href=esc(href if href.startswith(('http://', 'https://')) else prefix + href),
            label=esc(label),
            current=' aria-current="page"' if label == current else '')
        for href, label in items)
    return f'<nav aria-label="Main"><ul>{links}</ul></nav>'


AUDIENCE_NOTE = {
    'public': 'Reviewed public knowledge. Open questions are not established findings.',
    'team': 'Team view: includes team-scoped records. Not for public distribution.',
    'private': 'Private view: includes private records. Never publish this directory.',
}


def _page(cfg, title, body, current, preview, prefix='', audience='public'):
    repo = esc(cfg.get('repository', ''))
    note = esc(cfg.get('licence_note', ''))
    footer_bits = [f'<a href="{repo}/blob/main/governance/GOVERNANCE.md">Governance</a>'] if repo else []
    if repo:
        footer_bits.append(f'<a href="{repo}/blob/main/AGENTS.md">Agent guide</a>')
    if not preview:
        footer_bits.append(f'<a href="{prefix}resources.json">Knowledge JSON</a>')
        footer_bits.append(f'<a href="{prefix}federation.json">Federation manifest</a>')
        footer_bits.append(f'<a href="{prefix}llms.txt">For AI tools</a>')
    footer = ' | '.join(footer_bits)
    licence = f'<p>{note}</p>' if note else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(cfg.get('description',''))}"><link rel="icon" href="data:,"><title>{esc(title)}</title><style>{CSS}</style></head><body><a href="#main">Skip to content</a><header><h1>{esc(cfg['name'])}</h1><p>{esc(cfg.get('description',''))}</p><p>{'Local preview: includes pending candidates. Do not publish.' if preview else AUDIENCE_NOTE.get(audience, AUDIENCE_NOTE['public'])}</p>{_nav(cfg, current, preview, prefix)}</header><main id="main" tabindex="-1">{body}</main><footer><p>{footer}</p>{licence}<p>Targets WCAG 2.2 AA. No conformance claim is made.</p></footer></body></html>'''


def _neighborhood_html(data, prefix, sub):
    """Render related knowledge derived from the graph; suggestions stay separate."""
    if not data:
        return ''
    parts = []
    backlinks = data.get('backlinks') or []
    if backlinks:
        items = ''.join(
            f'<li><a href="{prefix}index.html#{esc(item["id"])}">{esc(item["title"])}</a></li>'
            for item in backlinks)
        parts.append(f'<{sub}>Referenced by</{sub}><ul>{items}</ul>')
    shared = data.get('shared_sources') or []
    if shared:
        items = []
        for entry in shared:
            records = ', '.join(
                f'<a href="{prefix}index.html#{esc(item["id"])}">{esc(item["title"])}</a>'
                for item in entry['records'])
            source = (f'<a href="{esc(entry["url"])}">{esc(entry["label"])}</a>'
                      if entry.get('url') else esc(entry['label']))
            items.append(f'<li>{source} — also cited by {records}</li>')
        parts.append(f'<{sub}>Shared sources</{sub}><ul>{"".join(items)}</ul>')
    suggestions = data.get('suggestions') or []
    if suggestions:
        items = ''.join(
            f'<li><a href="{prefix}index.html#{esc(item["id"])}">{esc(item["title"])}</a>: '
            f'{esc(item["explanation"])} '
            f'<span class="meta">(score {item["score"]:.2f}; suggested, not reviewed)</span>'
            '</li>' for item in suggestions)
        parts.append(
            f'<{sub}>Suggested connections</{sub}>'
            '<p class="meta">Generated from uncommon shared sources or topics. '
            'A suggestion is not a finding.</p>'
            f'<ul>{items}</ul>')
    return ''.join(parts)


NEEDS_REVIEW_NOTE = ('Published at the maintainer\'s request before a full review of its '
                     'sources, summary and sharing. Treat it as a draft.')


def _needs_review_html(r):
    if r.get('needs_review') is not True or r.get('review_status') != 'approved':
        return ''
    return f'<p class="meta needs-review"><strong>Needs review.</strong> {NEEDS_REVIEW_NOTE}</p>'


def _render_record(r, prefix='', registry=None, events=None, level=3, titles=None,
                   neighborhood=None, edges=None):
    head, sub = f'h{level}', f'h{level + 1}'
    verification = r.get('verification', 'unverified')
    meta = [f'Type: {esc(r["type"])}', f'Status: {esc(r["review_status"])}',
            f'Verification: {esc(verification.replace("-", " "))}']
    if r.get('relationship'):
        meta.append(f'Relationship: {esc(r["relationship"])}')
    if r.get('captured_at'):
        meta.append(f'Captured: {esc(r["captured_at"])}')
    if r.get('licence') and r['licence'] != 'unknown':
        meta.append(f'Licence: {esc(r["licence"])}')
    if r.get('assisted_by'):
        labels = []
        for item in r['assisted_by']:
            label = item.get('tool', '')
            if item.get('model'):
                label += f" ({item['model']})"
            if item.get('role'):
                label += f", {item['role']}"
            labels.append(esc(label))
        meta.append('AI-assisted: ' + '; '.join(labels))
    if r.get('question_status'):
        state = r['question_status']
        readable = {'open': 'open', 'testing': 'being tested',
                    'answered': 'answered', 'abandoned': 'abandoned'}.get(state, state)
        meta.append(f'Question: {esc(readable)}')
    if r.get('origin'):
        origin = r['origin']
        node = esc(origin.get('node', ''))
        source = (f'<a href="{esc(origin["repository"])}">{node}</a>'
                  if origin.get('repository') else node)
        meta.append(f'Imported from {source}, record {esc(origin.get("record", ""))}'
                    f' on {esc(origin.get("imported_at", ""))}')
    if r.get('event'):
        events = events or {}
        label = events.get(r['event'], {}).get('name', r['event'])
        meta.append(f'Event: <a href="{prefix}events/{esc(r["event"])}.html">{esc(label)}</a>')

    registry = registry or {}
    figures = ''.join(
        '<figure><img src="{src}" alt="{alt}"{size} loading="lazy">{caption}</figure>'.format(
            src=esc(prefix + item['path']), alt=esc(item['alt']),
            size=(f' width="{int(item["width"])}" height="{int(item["height"])}"'
                  if item.get('width') and item.get('height') else ''),
            caption=(f'<figcaption>{esc(item["caption"])}'
                     + (f' ({esc(item["credit"])})' if item.get('credit') else '')
                     + '</figcaption>')
            if item.get('caption') or item.get('credit') else '')
        for item in (r.get('media') or []))

    topics = ''
    if r.get('topics'):
        parts = []
        for topic in r['topics']:
            topic_id = slug(topic)
            parts.append(f'<a href="{prefix}topics/{topic_id}.html">'
                         f'{esc(registry.get(topic_id, topic))}</a>')
        topics = '<p>Topics: ' + ', '.join(parts) + '</p>'
    notes = _paragraphs(r['notes']) if r.get('notes') else ''
    related = ''
    if r.get('related'):
        links = ', '.join(f'<a href="{prefix}index.html#{esc(x)}">{esc(x)}</a>'
                          for x in r['related'])
        related = f'<p>Related: {links}</p>'
    if r.get('relations'):
        from .relations import render as render_relations
        related += render_relations(r, prefix, esc, titles)

    links = ''.join(
        '<li>{role}<a href="{url}">{label}</a>{position}</li>'.format(
            role=(f'<span class="meta">{esc(s["role"])}</span> ' if s.get('role') else ''),
            url=esc(s['url']),
            label=esc(s.get('title') or s['url']),
            position=': ' + esc(s['position']) if s.get('position') else '')
        for s in r['sources'])
    if not links:
        links = '<li>No public source recorded.</li>'
    def label(value):
        return str(value or '').replace('-', ' ').capitalize()

    def evidence_item(item):
        return ('<li><strong>{stance}</strong> — <a href="{url}">{kind}</a>: '
                '{summary}{limitation}</li>'
                .format(stance=esc(label(item.get('stance', 'informs'))),
                        url=esc(item['url']), kind=esc(label(item.get('type', 'evidence'))),
                        summary=esc(item.get('summary', '')),
                        limitation=(f' <em>Limitation:</em> {esc(item["limitations"])}'
                                    if item.get('limitations') else '')))

    claims_html = ''
    evidence_items = ''.join(evidence_item(item) for item in r['evidence'])
    if r.get('claims'):
        claim_list = []
        claimed = set()
        for claim in r['claims']:
            claimed.add(claim.get('id'))
            attached = [item for item in r['evidence']
                        if item.get('claim') == claim.get('id')]
            body = (f'<ul>{"".join(evidence_item(item) for item in attached)}</ul>'
                    if attached else '<p class="meta">No reviewed evidence yet.</p>')
            claim_note = ''
            state = claim.get('reconciliation')
            if state:
                note = f' — {esc(state["note"])}' if state.get('note') else ''
                claim_note = (f'<p class="meta">Difference: {esc(state.get("status", ""))}'
                              f'{note}</p>')
            claim_list.append(
                f'<li><strong>{esc(claim.get("text", ""))}</strong>{claim_note}{body}</li>')
        unclaimed = [item for item in r['evidence'] if item.get('claim') not in claimed]
        other = (f'<{sub}>Other evidence</{sub}><ul>'
                 f'{"".join(evidence_item(item) for item in unclaimed)}</ul>'
                 if unclaimed else '')
        claims_html = f'<{sub}>Claims</{sub}><ul>{"".join(claim_list)}</ul>{other}'
        evidence_items = ''
    annotations = ''
    if r.get('annotations'):
        items = ''.join(
            '<li>{body}{by}</li>'.format(
                body=esc(item.get('body', '')),
                by=(f' <span class="meta">— {esc(item.get("by", ""))}, '
                    f'{esc(item.get("at", ""))}</span>' if item.get('by') else ''))
            for item in r['annotations'])
        annotations = f'<{sub}>Local annotations</{sub}><ul>{items}</ul>'

    readings = ''
    if r.get('readings'):
        items = ''.join(
            '<li><strong>{node}</strong>: {body} <span class="meta">imported {when}</span></li>'
            .format(node=esc(item.get('node', '')), body=esc(item.get('body', '')),
                    when=esc(item.get('imported_at', '')))
            for item in r['readings'])
        readings = f'<{sub}>Readings from other nodes</{sub}><ul>{items}</ul>'

    reconciliation_html = ''
    if r.get('reconciliation'):
        state = r['reconciliation']
        note = f' — {esc(state["note"])}' if state.get('note') else ''
        reconciliation_html = (f'<{sub}>Reconciliation</{sub}>'
                               f'<p>Status: {esc(state.get("status", ""))}{note}</p>')

    experiment_html = ''
    if r.get('type') == 'experiment':
        rows = []
        question_id = r.get('question')
        if question_id:
            titles = titles or {}
            rows.append(('Question', f'<a href="{prefix}index.html#{esc(question_id)}">'
                                     f'{esc(titles.get(question_id, question_id))}</a>'))
        for key, label in (('hypothesis', 'Hypothesis'), ('method', 'Method'),
                           ('expected', 'Expected'), ('observed', 'Observed'),
                           ('limitations', 'Limitations'), ('result', 'Result')):
            if r.get(key):
                rows.append((label, esc(r[key])))
        if rows:
            experiment_html = (f'<{sub}>Experiment</{sub}><dl>'
                               + ''.join(f'<dt>{label}</dt><dd>{value}</dd>'
                                         for label, value in rows)
                               + '</dl>')

    if claims_html:
        evidence_html = (f'<p>{esc(r["verification_note"])}</p>'
                         if r.get('verification_note') else '') + claims_html
    elif evidence_items:
        note = (f'<p>{esc(r["verification_note"])}</p>'
                if r.get('verification_note') else '')
        evidence_html = f'{note}<ul>{evidence_items}</ul>'
    else:
        evidence_html = ('<p>No reviewed evidence yet. Approval means a person published this '
                         'text; it does not mean the claim was tested or verified.</p>')
    steps = (f'<{sub}>Next steps</{sub}><p>{esc(r["next_steps"])}</p>'
             if r.get('next_steps') else '')
    superseded = ''
    newer_info = (edges or {}).get(r['id'])
    if newer_info:
        parts = []
        for newer, edge in newer_info:
            when = f' on {esc(edge["at"])}' if edge.get('at') else ''
            note = f' — {esc(edge["note"])}' if edge.get('note') else ''
            parts.append(
                f'<a href="{prefix}index.html#{esc(newer["id"])}">'
                f'{esc(newer.get("title", newer["id"]))}</a>{when}{note}')
        superseded = ('<p class="meta superseded"><strong>Superseded</strong> by '
                      + '; '.join(parts) + '.</p>')
    supersedes_html = ''
    if r.get('supersedes'):
        items = ''.join(
            '<li><a href="{prefix}index.html#{target}">{label}</a>{when}{note}</li>'.format(
                prefix=prefix, target=esc(edge.get('id', '')),
                label=esc((titles or {}).get(edge.get('id'), edge.get('id', ''))),
                when=f' on {esc(edge["at"])}' if edge.get('at') else '',
                note=f' — {esc(edge["note"])}' if edge.get('note') else '')
            for edge in r['supersedes'] if isinstance(edge, dict))
        if items:
            supersedes_html = f'<{sub}>Supersedes</{sub}><ul>{items}</ul>'
    return (f'<article id="{esc(r["id"])}" data-type="{esc(r["type"])}">'
            f'<{head}>{esc(r["title"])}</{head}>'
            f'<p class="meta">{". ".join(meta)}.</p>{superseded}{_needs_review_html(r)}'
            f'<p>{esc(r["summary"])}</p>{notes}{figures}{topics}{related}{supersedes_html}'
            f'{_neighborhood_html(neighborhood, prefix, sub)}'
            f'<{sub}>Sources and positions</{sub}><ul>{links}</ul>'
            f'{annotations}{readings}{reconciliation_html}{experiment_html}'
            f'<{sub}>What supports this</{sub}>'
            f'{evidence_html}{steps}</article>')


def _sorted_rows(rows):
    """Newest capture first; ties alphabetical by title."""
    ordered = sorted(rows, key=lambda r: r['title'].lower())
    return sorted(ordered, key=lambda r: r.get('captured_at') or '', reverse=True)


def _supersession_edges(records):
    """old id -> (new record, edge), computed from the supersedes lists (ADR 0015)."""
    by_id = {r['id']: r for r in records}
    edges = {}
    for record in records:
        for edge in record.get('supersedes') or []:
            if not isinstance(edge, dict):
                continue
            target = edge.get('id')
            if isinstance(target, str) and target in by_id:
                edges.setdefault(target, []).append((record, edge))
    return edges


def _index(cfg, rows, preview, registry=None, prefix='', events=None, titles=None,
           audience='public', edges=None, neighborhoods=None):
    rows = _sorted_rows(rows)
    by_type = {}
    for r in rows:
        by_type.setdefault(r['type'], []).append(r)
    order = [t for t in TYPE_LABELS if t in by_type] + sorted(t for t in by_type if t not in TYPE_LABELS)

    sections = []
    options = []
    for kind in order:
        label = TYPE_LABELS.get(kind, kind.replace('-', ' ').capitalize() + 's')
        options.append(f'<option value="{esc(kind)}">{esc(label)}</option>')
        cards = ''.join(_render_record(r, prefix, registry, events, 3, titles,
                                       neighborhood=(neighborhoods or {}).get(r['id']),
                                       edges=edges)
                        for r in by_type[kind])
        sections.append(f'<section data-type="{esc(kind)}"><h2>{esc(label)}</h2>{cards}</section>')

    total = len(rows)
    count_text = f'{total} record' + ('' if total == 1 else 's')
    if not rows:
        body_records = (f'<p>No approved knowledge records yet. Contributions are proposed '
                        f'through the <a href="{prefix}contribute.html">contribute page</a> and '
                        f'published only after review.</p>')
    else:
        body_records = (f'<div id="filters" hidden><label for="search">Search records</label> '
                        f'<input id="search" type="search"> '
                        f'<label for="kind">Knowledge type</label> <select id="kind">'
                        f'<option value="">All types</option>{"".join(options)}</select></div>'
                        f'<p id="count" role="status">{count_text}</p>'
                        + ''.join(sections))
    body = (f'<h2>Knowledge library</h2>'
            f'<p>Every record names its public sources. Positions are recorded per source; '
            f'they are not merged into a single conclusion.</p>{body_records}'
            f'<script>const q=document.querySelector("#search"),k=document.querySelector("#kind");'
            f'const f=document.querySelector("#filters");if(f)f.hidden=false;'
            f'function apply(){{let n=0;document.querySelectorAll("article").forEach(a=>{{'
            f'const match=a.textContent.toLowerCase().includes(q.value.toLowerCase())&&(!k.value||a.dataset.type===k.value);'
            f'a.hidden=!match;if(match)n++}});'
            f'document.querySelectorAll("section[data-type]").forEach(s=>{{s.hidden=!s.querySelector("article:not([hidden])")}});'
            f'document.querySelector("#count").textContent=n+(n===1?" matching record":" matching records")}}'
            f'if(q){{q.addEventListener("input",apply);k.addEventListener("change",apply)}}</script>')
    return _page(cfg, cfg['name'], body, 'Knowledge library', preview, prefix, audience)


def _contribute(cfg, preview, audience='public'):
    repo = cfg.get('repository', '')
    if not repo:
        body = ('<h2>Contribute</h2><p>This node has no repository configured, so no '
                'contribution channel is available yet.</p>')
        return _page(cfg, 'Contribute | ' + cfg['name'], body, 'Contribute', preview,
                 audience=audience)

    chooser = esc(repo + '/issues/new/choose')
    bookmarklet = (f"javascript:(()=>{{const t=document.title,u=location.href;"
                   f"open('{repo}/issues/new?title='+encodeURIComponent(t)+'&body='+encodeURIComponent(u),'_blank')}})()")
    template = ("Source URL:\n"
                "What I learned, or what question this raises:\n"
                "Topics:\n"
                "Relationship to existing knowledge (agree, extend, contradict, unsure):")
    body = f'''<h2>Contribute a resource or an observation</h2>
<p>Contributions are public. Submitting opens a GitHub issue, which a maintainer reviews
before anything is published. Nothing you submit is added to the knowledge library
automatically, and no repository credentials are used in this page.</p>
<form method="get" action="{esc(repo)}/issues/new">
<p><label for="issue-title">Title</label><br>
<input id="issue-title" name="title" type="text" size="60" value=""></p>
<p><label for="issue-body">Details</label><br>
<textarea id="issue-body" name="body" rows="8" cols="60">{esc(template)}</textarea></p>
<p><button type="submit">Open a public issue</button>
<a href="{chooser}">Choose another issue form</a></p>
</form>
<noscript><p>JavaScript is off. The form still opens GitHub with your text. If GitHub does
not pre-fill the issue, copy the details across.</p></noscript>
<h3>Record a link from any page</h3>
<p>Drag this link to your bookmarks bar, then activate it on any page to open a public
issue about that page: <a href="{esc(bookmarklet)}">Record this page</a>.</p>
<h3>Short guides</h3>
<p><a href="{repo}/blob/main/docs/ENGAGE.md">Engaging with this node</a> is the technical
version. <a href="{repo}/blob/main/AGENTS.md">AGENTS.md</a> is the same for AI tools. Both are
short; the long version is the workflow documentation.</p>
<h3>Or prepare the text first</h3>
<p id="copyhint" hidden>Copy the details above, then paste them into the issue.</p>
<p><button type="button" id="copy" hidden>Copy details</button> <span id="copystatus" role="status"></span></p>
<p>Contributions are reviewed by a person. Lived experience is recorded as lived
experience, and no automated check is treated as an accessibility conformance claim.</p>
<script>const b=document.querySelector('#copy'),t=document.querySelector('#issue-body'),s=document.querySelector('#copystatus');if(b&&t){{b.hidden=false;document.querySelector('#copyhint').hidden=false;b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(t.value);s.textContent='Details copied.'}}catch(e){{t.select();s.textContent='Copy failed; the text is selected, press Command+C.'}}}})}}</script>'''
    return _page(cfg, 'Contribute | ' + cfg['name'], body, 'Contribute', preview,
                 audience=audience)

    chooser = esc(repo + '/issues/new/choose')
    bookmarklet = (f"javascript:(()=>{{const t=document.title,u=location.href;"
                   f"open('{repo}/issues/new?title='+encodeURIComponent(t)+'&body='+encodeURIComponent(u),'_blank')}})()")
    body = f'''<h2>Contribute a resource or an observation</h2>
<p>Contributions are public. Submitting opens a GitHub issue, which a maintainer reviews
before anything is published. Nothing you submit is added to the knowledge library
automatically, and no repository credentials are used in this page.</p>
<h3>Send a link from the page you are reading</h3>
<p>Drag this link to your bookmarks bar, then activate it on any page to open a
pre-filled public issue: <a href="{esc(bookmarklet)}">Record this page</a>.</p>
<h3>Or open the contribution form</h3>
<p><a href="{chooser}">Open the contribution form on GitHub</a>. Do not submit private,
confidential or personal information; issues are public.</p>
<h3>Prepare the text first</h3>
<p>Some browsers do not pre-fill issue forms. Copy this template into the issue instead.</p>
<p><label for="template">Contribution template</label></p>
<p><textarea id="template" rows="8" cols="60">Source URL:
What I learned, or what question this raises:
Topics:
Relationship to existing knowledge (agree, extend, contradict, unsure):</textarea></p>
<p><button type="button" id="copy">Copy template</button> <span id="copystatus" role="status"></span></p>
<p>There is no automated accessibility conformance claim here: contributions are
reviewed by a person, and lived experience is recorded as lived experience.</p>
<script>const b=document.querySelector('#copy'),t=document.querySelector('#template'),s=document.querySelector('#copystatus');b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(t.value);s.textContent='Template copied.'}}catch(e){{t.select();s.textContent='Copy failed; the text is selected, press Command+C.'}}}})</script>'''
    return _page(cfg, 'Contribute | ' + cfg['name'], body, 'Contribute', preview,
                 audience=audience)



def load_registry(root):
    path = Path(root) / 'config/topics.json'
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding='utf-8'))
    return {t['id']: t.get('label', t['id'].replace('-', ' ').capitalize())
            for t in data.get('topics', [])}


def _topic_buckets(rows, registry=None):
    """One bucket per registered topic, plus any topic a record names but the registry
    does not. Registered topics get a stable page even before their first record."""
    buckets = {topic_id: {'label': label, 'records': []}
               for topic_id, label in (registry or {}).items()}
    for record in rows:
        for topic in record.get('topics') or []:
            topic_id = slug(topic)
            bucket = buckets.setdefault(topic_id, {'label': topic, 'records': []})
            bucket['records'].append(record)
    return buckets


def _plural(count, one, many):
    return f'{count} {one if count == 1 else many}'


def _topics_index(cfg, buckets, registry, preview, audience='public'):
    def describe(bucket):
        count = len(bucket['records'])
        return 'no records yet' if count == 0 else _plural(count, 'record', 'records')

    items = ''.join(
        f'<li><a href="{topic_id}.html">{esc(registry.get(topic_id, bucket["label"]))}</a>'
        f' ({describe(bucket)})</li>'
        for topic_id, bucket in sorted(
            buckets.items(), key=lambda item: registry.get(item[0], item[1]['label']).lower()))
    body = ('<h2>Topics</h2><p>Browse the knowledge library by subject. '
            'A record can belong to more than one topic.</p>'
            + (f'<ul>{items}</ul>' if items else
               '<p>No topics yet; records are added after review.</p>'))
    return _page(cfg, 'Topics | ' + cfg['name'], body, 'Topics', preview, '../', audience)


def _topic_page(cfg, topic_id, bucket, registry, preview, events=None, titles=None,
                audience='public', edges=None, neighborhoods=None):
    label = registry.get(topic_id, bucket['label'])
    records = _sorted_rows(bucket['records'])
    if records:
        intro = f'<p>{_plural(len(records), "record", "records")} tagged {esc(label)}.</p>'
        listing = ''.join(_render_record(r, '../', registry, events, 3, titles,
                                         neighborhood=(neighborhoods or {}).get(r['id']),
                                         edges=edges)
                          for r in records)
    else:
        intro = (f'<p>No published records in this topic yet. Records appear here after '
                 f'a reviewer approves them.</p>')
        listing = (f'<p><a href="../contribute.html">Propose a source or a learning</a> '
                   f'for this topic, or <a href="../index.html">browse the whole '
                   f'knowledge library</a>.</p>')
    body = f'<h2>{esc(label)}</h2>' + intro + listing
    return _page(cfg, f'{label} | {cfg["name"]}', body, 'Topics', preview, '../', audience)



def _events_index(cfg, rows, events, preview, audience='public'):
    by_event = {}
    for record in rows:
        if record.get('event'):
            by_event.setdefault(record['event'], []).append(record)
    items = []
    for event_id, event in sorted(events.items(),
                                  key=lambda item: item[1].get('start', ''), reverse=True):
        records = _sorted_rows(by_event.get(event_id, []))
        count = _plural(len(records), 'record', 'records')
        when = esc(describe(event))
        items.append(
            f'<li><a href="{event_id}.html">{esc(event.get("name", event_id))}</a>'
            f' ({when}) — {count}</li>')
    unknown = sorted(set(by_event) - set(events))
    for event_id in unknown:
        items.append(f'<li><a href="{event_id}.html">{esc(event_id)}</a> '
                     f'({_plural(len(by_event[event_id]), "record", "records")})</li>')
    body = ('<h2>Events</h2><p>Where a record came from. Conferences, workshops and other '
            'gatherings, so an idea can be traced back to the room it was heard in.</p>'
            + (f'<ul>{"".join(items)}</ul>' if items else
               '<p>No events recorded yet.</p>'))
    return _page(cfg, 'Events | ' + cfg['name'], body, 'Events', preview, '../', audience)


def _event_page(cfg, event_id, event, records, registry, events, preview, titles=None,
                audience='public', edges=None, neighborhoods=None):
    name = event.get('name', event_id) if event else event_id
    details = []
    if event:
        if event.get('start'):
            details.append(esc(describe(event)))
        if event.get('url'):
            details.append(f'<a href="{esc(event["url"])}">Event website</a>')
        if event.get('note'):
            details.append(esc(event['note']))
    intro = f'<p>{" · ".join(details)}</p>' if details else ''
    summary_id = (event or {}).get('summary_record', '')
    ordered = _sorted_rows(records)
    summary = [r for r in ordered if r['id'] == summary_id]
    rest = [r for r in ordered if r['id'] != summary_id]
    parts = [f'<h2>{esc(name)}</h2>{intro}']
    if summary:
        parts.append('<h3>Summary</h3>')
        parts.append(''.join(_render_record(r, '../', registry, events, 4, titles,
                                            neighborhood=(neighborhoods or {}).get(r['id']),
                                            edges=edges)
                             for r in summary))
    if rest:
        parts.append('<h3>Records linked to this event</h3>')
        parts.append(''.join(_render_record(r, '../', registry, events, 4, titles,
                                            neighborhood=(neighborhoods or {}).get(r['id']),
                                            edges=edges)
                             for r in rest))
    elif not summary:
        parts.append('<p>No published records from this event yet. Records appear here '
                     'after review.</p>')
    body = ''.join(parts)
    return _page(cfg, f'{name} | {cfg["name"]}', body, 'Events', preview, '../', audience)



def _gaps_page(cfg, rows, graph, preview, audience='public', source_gaps=None):
    from .graph import knowledge_gaps
    gaps = knowledge_gaps(graph, rows)
    titles = {record['id']: record.get('title', record['id']) for record in rows}

    def link(record_id):
        return (f'<a href="index.html#{esc(record_id)}">'
                f'{esc(titles.get(record_id, record_id))}</a>')

    sections = []
    if gaps['records_without_edges']:
        items = ''.join(f'<li>{link(rid)}</li>' for rid in gaps['records_without_edges'])
        sections.append('<h3>No record-to-record connections '
                        f'({len(gaps["records_without_edges"])})</h3>'
                        '<p>No explicit reference, investigation or supersession in either '
                        'direction. Suggested connections may still exist.</p>'
                        f'<ul>{items}</ul>')
    if gaps['claims_without_evidence']:
        items = ''.join(
            f'<li>{link(item["record"])} — {esc(item["text"])}</li>'
            for item in gaps['claims_without_evidence'])
        sections.append('<h3>Claims without their own evidence '
                        f'({len(gaps["claims_without_evidence"])})</h3>'
                        '<p>The record may have evidence attached to the record rather than '
                        'to this claim.</p>' + f'<ul>{items}</ul>')
    if gaps['questions_without_experiments']:
        items = ''.join(f'<li>{link(rid)}</li>'
                        for rid in gaps['questions_without_experiments'])
        sections.append('<h3>Questions without experiments '
                        f'({len(gaps["questions_without_experiments"])})</h3>'
                        f'<ul>{items}</ul>')
    if gaps['experiments_without_questions']:
        items = ''.join(f'<li>{link(rid)}</li>'
                        for rid in gaps['experiments_without_questions'])
        sections.append('<h3>Experiments without questions '
                        f'({len(gaps["experiments_without_questions"])})</h3>'
                        f'<ul>{items}</ul>')
    if gaps['records_without_shared_features']:
        items = ''.join(f'<li>{link(rid)}</li>'
                        for rid in gaps['records_without_shared_features'])
        sections.append('<h3>No shared source or topic '
                        f'({len(gaps["records_without_shared_features"])})</h3>'
                        '<p>Nothing in this record is shared with another public record.</p>'
                        f'<ul>{items}</ul>')
    if source_gaps:
        changed = source_gaps.get('changed') or []
        if changed:
            items = []
            for item in changed:
                detail = f' — {esc(item["detail"])}' if item.get('detail') else ''
                when = (f' (detected {esc(item["detected_at"])})'
                        if item.get('detected_at') else '')
                reviewed = (f'; last reviewed {esc(item["reviewed_at"])}'
                            if item.get('reviewed_at') else '')
                affected = (', '.join(link(rid) for rid in item['records'])
                            if item['records'] else 'no public record is mapped to it')
                items.append(f'<li><strong>{esc(item["id"])}</strong>{detail}{when}'
                             f'{reviewed}. Affects: {affected}.</li>')
            sections.append('<h3>Tracked sources changed since review '
                            f'({len(changed)})</h3>'
                            '<p>A changed revision is a review task, not a finding. Read the '
                            'source and record whether the affected record still holds. This is '
                            'derived from the last committed source check.</p>'
                            f'<ul>{"".join(items)}</ul>')
        without = source_gaps.get('records_without_tracked_source') or []
        if without:
            items = ''.join(f'<li>{link(rid)}</li>' for rid in without)
            sections.append('<h3>Records with no tracked source '
                            f'({len(without)} of {len(rows)})</h3>'
                            f'<p>The registry tracks '
                            f'{_plural(source_gaps["tracked"], "source", "sources")}. '
                            'These records cite no source it tracks (some cite no sources at '
                            'all), so a change does not open a review task. This is a coverage '
                            'limit, not a judgement about the record.</p>'
                            f'<ul>{items}</ul>')
    if sections:
        body = ('<h2>Knowledge gaps</h2>'
                '<p>Review opportunities, not quality judgements. A new or specialised record '
                'may have few connections; a claim may deliberately sit at record level.</p>'
                + ''.join(sections))
    else:
        body = ('<h2>Knowledge gaps</h2>'
                '<p>No gaps at these definitions.</p>')
    return _page(cfg, 'Gaps | ' + cfg['name'], body, 'Gaps', preview, '', audience)


def _connections_page(cfg, graph, preview, audience='public'):
    nodes = {item['id']: item for item in graph['nodes']}
    prefix = f"oln:{graph['manifest']['node']}:record:"

    def short(node_id):
        return node_id[len(prefix):] if node_id.startswith(prefix) else node_id

    suggestions = graph.get('suggestions') or []
    if suggestions:
        cards = []
        for suggestion in suggestions:
            left, right = suggestion['source'], suggestion['target']
            reasons = [reason['label'] for reason in suggestion['reasons']
                       if reason.get('specific')]
            cards.append(
                '<article><h3><a href="index.html#{left}">{left_title}</a> and '
                '<a href="index.html#{right}">{right_title}</a></h3>'
                '<p>{explanation}</p>'
                '<p class="meta">Score {score:.2f}; generated from {reasons}. '
                'Suggested, not reviewed; not a finding.</p></article>'.format(
                    left=esc(short(left)),
                    right=esc(short(right)),
                    left_title=esc(nodes.get(left, {}).get('label', short(left))),
                    right_title=esc(nodes.get(right, {}).get('label', short(right))),
                    explanation=esc(suggestion.get('explanation', '')),
                    score=suggestion.get('score', 0),
                    reasons=esc(', '.join(reasons) or 'shared features')))
        body = ('<h2>Connections</h2>'
                '<p>Records that share an uncommon source or topic. These are generated '
                'candidates for a person to review; they are not relationships and not '
                'findings.</p>' + ''.join(cards))
    else:
        body = ('<h2>Connections</h2>'
                '<p>No suggested connections at the current threshold. This is not a '
                'judgement that the knowledge is disconnected.</p>')
    return _page(cfg, 'Connections | ' + cfg['name'], body, 'Connections', preview,
                 '', audience)


def _disagreements(cfg, rows, preview, prefix='', audience='public'):
    """Every record where readings or sources differ, so differences are discoverable."""
    groups = (('open', 'Open differences'), ('converged', 'Converged'),
              ('accepted-divergence', 'Accepted divergence'))
    buckets = {status: [] for status, _label in groups}
    context_only = []
    for record in _sorted_rows(rows):
        reconciliation = record.get('reconciliation') or {}
        status = reconciliation.get('status')
        if status in buckets:
            buckets[status].append(record)
        elif record.get('relationship'):
            context_only.append(record)

    parts = ['<h2>Disagreements</h2>',
             '<p>Where sources or nodes read something differently. A difference is allowed '
             'to exist; it is expected to converge or to be recorded as deliberate.</p>']
    if not any(buckets.values()) and not context_only:
        parts.append('<p>No differences recorded.</p>')
    for status, label in groups:
        records = buckets[status]
        if not records:
            continue
        parts.append(f'<h3>{label} ({len(records)})</h3><ul>')
        for record in records:
            note = (record['reconciliation'].get('note') or '')
            parts.append(
                f'<li><a href="{prefix}index.html#{esc(record["id"])}">{esc(record["title"])}</a>'
                + (f' — {esc(note)}' if note else '') + '</li>')
        parts.append('</ul>')
    if context_only:
        parts.append(f'<h3>Contextual differences ({len(context_only)})</h3><ul>')
        for record in context_only:
            parts.append(
                f'<li><a href="{prefix}index.html#{esc(record["id"])}">{esc(record["title"])}</a>'
                f' — recorded as {esc(record["relationship"])}</li>')
        parts.append('</ul>')
    return _page(cfg, 'Disagreements | ' + cfg['name'], ''.join(parts), 'Disagreements',
                 preview, prefix, audience)



def source_catalogue(rows):
    """One entry per unique source, with the records that cite it."""
    entries = {}
    for record in rows:
        for source in record['sources']:
            entry = entries.setdefault(source['id'], {
                'id': source['id'], 'url': source['url'], 'titles': [], 'cited_by': []})
            if source.get('title') and source['title'] not in entry['titles']:
                entry['titles'].append(source['title'])
            if record['id'] not in entry['cited_by']:
                entry['cited_by'].append(record['id'])
    return sorted(entries.values(), key=lambda entry: entry['url'])


def _sources_page(cfg, rows, preview, prefix='', audience='public'):
    catalogue = source_catalogue(rows)
    titles = {record['id']: record['title'] for record in rows}
    items = []
    for entry in catalogue:
        label = entry['titles'][0] if entry['titles'] else entry['url']
        citing = ', '.join(
            f'<a href="{prefix}index.html#{esc(record_id)}">{esc(titles.get(record_id, record_id))}</a>'
            for record_id in entry['cited_by'])
        extra = (f' <span class="meta">also titled: {esc(", ".join(entry["titles"][1:]))}</span>'
                 if len(entry['titles']) > 1 else '')
        items.append(f'<li><a href="{esc(entry["url"])}">{esc(label)}</a>{extra}'
                     f' — cited by {citing}</li>')
    body = ('<h2>Sources</h2>'
            f'<p>{len(catalogue)} unique source(s) across {len(rows)} record(s). '
            'Each source has a stable id, so two records citing the same URL are visibly '
            'citing the same thing while keeping their own readings.</p>'
            + (f'<ul>{"".join(items)}</ul>' if items else '<p>No sources recorded yet.</p>'))
    return _page(cfg, 'Sources | ' + cfg['name'], body, 'Sources', preview, prefix, audience)


def llms_text(cfg, rows):
    base = (cfg.get('base_url') or '').rstrip('/')
    repo = cfg.get('repository', '')
    def path(name):
        return f'{base}/{name}' if base else name
    sources = len({source['id'] for record in rows for source in record['sources']})
    lines = [f"# {cfg['name']}", '',
             f"> {cfg.get('description', '')}", '',
             'A review-gated public knowledge node. Records are JSON; each names its sources '
             "and keeps each source's position separate. Approval is not verification.", '',
             '## Files',
             f'- [Knowledge records]({path("resources.json")})',
             f'- [Source catalogue]({path("sources.json")})',
             f'- [Federation manifest]({path("federation.json")})',
             f'- [Knowledge graph]({path("graph/manifest.json")}): relationships between '
             'records, sources, topics and claims. The manifest describes each edge type; '
             'suggestions.json holds candidates, not relationships.',
             f'- [Contribute]({path("contribute.html")})',
             f'- [Connections]({path("connections.html")})',
             f'- [Knowledge gaps]({path("gaps.html")})']
    if any(row.get('type') == 'skill' for row in rows):
        lines.append(
            f'- [Skill guidance]({path("skills/index.json")}): reviewed notes about '
            'externally maintained skills, each naming the upstream revision it was read at. '
            'Nothing there is installable.')
    if repo:
        lines += [f'- [Agent guide]({repo}/blob/main/AGENTS.md)',
                  f'- [Technical guide]({repo}/blob/main/docs/ENGAGE.md)',
                  f'- [Fabric interop]({repo}/blob/main/docs/FABRIC.md): try a reviewed '
                  'guidance sheet as a Fabric pattern, and what is not tested.']
    lines += ['', '## For AI tools',
              '- Read AGENTS.md before changing anything.',
              '- The files above need no install: fetch them directly.']
    endpoint = cfg.get('mcp_endpoint')
    if endpoint:
        lines += [f'- Remote read-only MCP server (Streamable HTTP, no install, no account): '
                  f'{endpoint}. It serves the same tools as the local server from the files '
                  'above.']
    if repo:
        lines += [f'- Read-only MCP server (stdio, no writes) for local tools: clone {repo}, '
                  'then run `python3 scripts/oln_mcp.py --root .` in the clone. Client '
                  f'configuration: [MCP guide]({repo}/blob/main/docs/MCP.md).']
    else:
        lines += ['- Read-only MCP server (stdio, no writes) for local tools: run '
                  '`python3 scripts/oln_mcp.py --root .` in a clone of this node.']
    if any(row.get('type') == 'skill' for row in rows):
        lines += ['- A skill sheet is a reviewed note, not a package. Read the sheet, then '
                  'fetch the skill from the upstream revision it names.']
    lines += ['', '## Counts', f'- {len(rows)} records, {sources} unique sources', '']
    return '\n'.join(lines)


GUIDES_FILE = 'config/guides.json'


def load_guides(root):
    """Guides configured for this node. An absent file means no guides."""
    path = Path(root) / GUIDES_FILE
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding='utf-8'))
    guides = []
    for item in data.get('guides', []):
        if not isinstance(item, dict) or not isinstance(item.get('series'), str):
            raise ValueError(f'{GUIDES_FILE}: every guide needs a series id')
        if not ID_RE.fullmatch(item['series']):
            raise ValueError(f'{GUIDES_FILE}: series {item["series"]!r} must match '
                             f'[a-z0-9][a-z0-9-]*')
        if not isinstance(item.get('title'), str) or not item['title'].strip():
            raise ValueError(f'{GUIDES_FILE}: guide {item["series"]!r} needs a title')
        guides.append(item)
    return guides


def _approved_edition(record):
    """YYYY-MM of the latest approval. Kept as an alias for the shared helper."""
    return approved_month(record)


def _series_records(root, series, preview, audience):
    """Full records in one series. PUBLIC_FIELDS drops review_history, so read records."""
    allowed = ('approved', 'pending') if preview else ('approved',)
    found = []
    for _path, record, error in iter_records(root):
        if error or not isinstance(record, dict):
            continue
        if record.get('series') != series:
            continue
        if record.get('review_status') not in allowed or not visible_to(record, audience):
            continue
        found.append(record)
    return found


def _skill_records(root, preview, audience):
    """Full skill records. PUBLIC_FIELDS drops review_history and annotations, so read records."""
    allowed = ('approved', 'pending') if preview else ('approved',)
    found = []
    for _path, record, error in iter_records(root):
        if error or not isinstance(record, dict):
            continue
        if record.get('type') != 'skill':
            continue
        if record.get('review_status') not in allowed or not visible_to(record, audience):
            continue
        found.append(record)
    return sorted(found, key=lambda record: record.get('title', ''))


def _guide_items(records, superseded=None, upto=None):
    """Current items, newest edition first, with superseded records excluded."""
    live = [r for r in records if r['id'] not in (superseded or {})]
    if upto is not None:
        live = [r for r in live if _approved_edition(r) <= upto]
    return sorted(live, key=lambda r: (_approved_edition(r), r.get('title', '')),
                  reverse=True)


def _guide_item(record, prefix):
    rid = esc(record.get('id', ''))
    parts = [
        f'<h3 id="{rid}">{esc(record.get("title", ""))}</h3>',
        '<p class="meta">'
        + esc(str(record.get('type', 'practice')).capitalize())
        + f' | approved {esc(_approved_edition(record))}'
        + f' | verification: {esc(record.get("verification", "unverified"))}'
        + (' | needs review' if record.get('needs_review') is True else '') + '</p>',
    ]
    if record.get('summary'):
        parts.append(f'<p>{esc(record["summary"])}</p>')
    if record.get('notes'):
        parts.append(_paragraphs(record['notes']))
    if record.get('next_steps'):
        parts.append('<h4>What I would do differently</h4>'
                     f'<p>{esc(record["next_steps"])}</p>')
    evidence = _public_evidence(record)
    if evidence:
        items = ''.join(
            '<li><a href="{url}">{label}</a>{summary}</li>'.format(
                url=esc(e['url']), label=esc(e.get('type', 'evidence')),
                summary=': ' + esc(e.get('summary', '')) if e.get('summary') else '')
            for e in evidence)
        parts.append(f'<h4>Evidence</h4><ul>{items}</ul>')
    parts.append(f'<p class="meta">Record: <a href="{prefix}index.html#{rid}">{rid}</a></p>')
    return '<article>' + ''.join(parts) + '</article>'


def _citation(guide, edition):
    text = (guide.get('citation') or '').strip()
    return text.replace('{edition}', edition) if text else ''


def _edition_links(editions):
    items = [f'<li><a href="{esc(edition)}.html">{esc(edition)}</a> | '
             f'<a href="{esc(edition)}.md">Markdown</a></li>' for edition in editions]
    items.append('<li><a href="changelog.md">Changelog</a></li>')
    return '<h3>Editions</h3><ul>' + ''.join(items) + '</ul>'


def _guide_page(cfg, guide, records, edition, preview, prefix, audience,
                editions=None, edges=None):
    superseded = edges if edges is not None else _supersession_edges(records)
    rows = _guide_items(records, superseded, None if edition == 'latest' else edition)
    toc = ''.join(f'<li><a href="#{esc(r.get("id", ""))}">{esc(r.get("title", ""))}</a></li>'
                  for r in rows)
    label = 'Latest edition' if edition == 'latest' else f'Edition {esc(edition)}'
    citation = ''
    cite_edition = (editions[0] if edition == 'latest' and editions
                    else ('' if edition == 'latest' else edition))
    if guide.get('citation') and cite_edition:
        citation = (f'<p class="meta">Cite this edition: '
                    f'{esc(_citation(guide, cite_edition))}</p>')
    body = (f'<h2>{esc(guide["title"])}</h2>'
            f'<p>{label}. {esc(guide.get("description", ""))}</p>'
            + _paragraphs(guide.get('intro', ''))
            + citation
            + _edition_links(editions or [])
            + (f'<nav aria-label="In this edition"><h3>In this edition</h3>'
               f'<ul>{toc}</ul></nav>' if toc else
               '<p>No practices in this edition yet. Items appear after a reviewer '
               'approves them.</p>')
            + ''.join(_guide_item(r, prefix) for r in rows))
    by_id = {r['id']: r for r in records}
    retired = []
    for target, pairs in superseded.items():
        old = by_id.get(target)
        if old is None:
            continue
        for newer, edge in pairs:
            retired.append((old, newer, edge))
    if retired:
        items = ''.join(
            '<li>{old} superseded by {new}{when}{note}.</li>'.format(
                old=esc(old.get('title', old['id'])),
                new=(f'<a href="{prefix}index.html#{esc(newer["id"])}">'
                     f'{esc(newer.get("title", newer["id"]))}</a>'),
                when=f' on {esc(edge["at"])}' if edge.get('at') else '',
                note=f' ({esc(edge["note"])})' if edge.get('note') else '')
            for old, newer, edge in sorted(retired, key=lambda item: item[0].get('title', '')))
        body += ('<h3>Retired</h3><p>These practices were replaced. Each old record keeps '
                 f'its page and its text.</p><ul>{items}</ul>')
    return _page(cfg, f'{guide["title"]} | {cfg["name"]}', body, 'Guides', preview,
                 prefix, audience)


def _guide_markdown(cfg, guide, records, edition, editions=None, edges=None):
    base = (cfg.get('base_url') or '').rstrip('/')

    def link(page):
        return f'{base}/{page}' if base else page

    superseded = edges if edges is not None else _supersession_edges(records)
    rows = _guide_items(records, superseded, None if edition == 'latest' else edition)
    series = guide.get('series', '')
    lines = [f'# {_md_escape(guide["title"])}', '']
    if edition != 'latest':
        lines += [f'Edition {_md_escape(edition)}.', '']
    if guide.get('description'):
        lines += [_md_escape(guide['description']), '']
    for block in str(guide.get('intro', '')).split('\n\n'):
        if block.strip():
            lines += [_md_escape(block.strip()), '']
    if guide.get('citation'):
        cite_edition = (editions[0] if edition == 'latest' and editions else edition)
        lines += [f'Citation: {_md_escape(_citation(guide, cite_edition))}', '']
    edition_links = [_md_link(entry, link(f'guides/{series}/{entry}.html'))
                     for entry in editions or []]
    edition_links.append(_md_link('changelog', link(f'guides/{series}/changelog.md')))
    lines += ['Editions: ' + ', '.join(edition_links), '']
    for r in rows:
        lines += [f'## {_md_escape(r.get("title", ""))}', '',
                  f'Approved {_md_escape(_approved_edition(r))}. '
                  f'Type: {_md_escape(r.get("type", ""))}.', '']
        if r.get('summary'):
            lines += [_md_escape(r['summary']), '']
        for block in str(r.get('notes') or '').split('\n\n'):
            if block.strip():
                lines += [_md_escape(block.strip()), '']
        if r.get('next_steps'):
            lines += ['What I would do differently: ' + _md_escape(r['next_steps']), '']
        for e in _public_evidence(r):
            label = e.get('summary') or e.get('type') or 'evidence'
            lines.append(f'- Evidence: {_md_link(label, e["url"])}')
        lines += ['', 'Record: ' + _md_link(r.get('id', ''),
                                            link('index.html') + '#' + r.get('id', '')), '']
    licence = _md_escape(cfg.get('content_licence', 'unknown'))
    lines += [f'Licence: {licence}. Published by {_md_escape(cfg["name"])}. '
              'Corrections welcome.', '']
    return '\n'.join(lines)


def _guide_changelog(guide, records, edges=None):
    superseded = edges if edges is not None else _supersession_edges(records)
    live = [r for r in records if r['id'] not in superseded]
    by_edition = {}
    for record in live:
        by_edition.setdefault(_approved_edition(record), []).append(record)
    lines = [f'# Changelog: {_md_escape(guide["title"])}', '']
    for edition in sorted(by_edition, reverse=True):
        lines += [f'## {_md_escape(edition)}', '']
        for record in sorted(by_edition[edition], key=lambda r: r.get('title', '')):
            lines.append(f'- Added or revised: {_md_escape(record.get("title", ""))}')
        lines.append('')
    by_id = {r['id']: r for r in records}
    retired = []
    for target, pairs in superseded.items():
        old = by_id.get(target)
        if old is None:
            continue
        for newer, edge in pairs:
            retired.append((old, newer, edge))
    if retired:
        lines += ['## Retired', '']
        for old, newer, edge in sorted(retired,
                                       key=lambda item: (item[0].get('title', ''),
                                                         item[1].get('title', ''))):
            when = f", {edge['at']}" if edge.get('at') else ''
            note = f": {edge['note']}" if edge.get('note') else ''
            lines.append(f'- {_md_escape(old.get("title", old["id"]))} superseded by '
                         f'{_md_escape(newer.get("title", newer["id"]))}{_md_escape(when)}'
                         f'{_md_escape(note)}')
        lines.append('')
    return '\n'.join(lines)


def _guides_index(cfg, guides, counts, preview, audience):
    if guides:
        items = ''.join(
            '<li><a href="{series}/index.html">{title}</a> | {count} item(s). {description}</li>'
            .format(series=esc(g['series']), title=esc(g['title']),
                    count=counts.get(g['series'], 0),
                    description=esc(g.get('description', '')))
            for g in guides)
        body = ('<h2>Guides</h2><p>Curated editions generated from approved records. '
                'An item is a practice with evidence, not a feed post.</p>'
                f'<ul>{items}</ul>')
    else:
        body = ('<h2>Guides</h2><p>No guides are configured for this node yet. Add them '
                'in <code>config/guides.json</code>.</p>')
    return _page(cfg, 'Guides | ' + cfg['name'], body, 'Guides', preview, '', audience)


def build(root=ROOT, preview=False, audience='public', out=None):
    if audience not in AUDIENCE_RANK:
        raise ValueError(f'audience must be one of {", ".join(AUDIENCE_RANK)}')
    root = Path(root)
    cfg = load(root / 'config/node.json')
    from .validate import validate_node_config
    config_errors = validate_node_config(cfg)
    if config_errors:
        raise ValueError('; '.join(config_errors))
    if cfg['visibility'] != 'public':
        raise ValueError('Public build disabled for a non-public node')
    blocking = export_errors(root, preview)
    if blocking:
        raise ValueError('Refusing to publish invalid records: ' + '; '.join(blocking))

    rows = records(root, preview, audience)
    if out is not None:
        out = Path(out)
    elif audience == 'public':
        out = root / ('preview' if preview else 'site')
    else:
        out = root / 'local' / 'build' / audience
    if audience != 'public' and out.resolve() == (root / 'site').resolve():
        raise ValueError('refusing to write a non-public build into site/')
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    if not preview:
        resources_text = json.dumps(rows, indent=2, ensure_ascii=False) + '\n'
        (out / 'resources.json').write_text(resources_text, encoding='utf-8')
        catalogue = source_catalogue(rows)
        (out / 'sources.json').write_text(
            json.dumps({'schema_version': 1, 'sources': catalogue},
                       indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        manifest = {
            'schema_version': MANIFEST_VERSION,
            'id': cfg['id'],
            'name': cfg['name'],
            'description': cfg.get('description', ''),
            'url': cfg.get('base_url', ''),
            'repository': cfg.get('repository', ''),
            'resources': 'resources.json',
            'sources': 'sources.json',
            'llms': 'llms.txt',
            'graph': 'graph/manifest.json',
            'source_count': len(catalogue),
            'resources_sha256': hashlib.sha256(resources_text.encode('utf-8')).hexdigest(),
            'record_count': len(rows),
            'licence': cfg.get('software_licence', cfg.get('licence', 'unknown')),
            'software_licence': cfg.get('software_licence', 'unknown'),
            'content_licence': cfg.get('content_licence', 'unknown'),
            'sharing': {'public_only': True, 'pending_excluded': True, 'scopes': ['public']},
        }
        if cfg.get('mcp_endpoint'):
            manifest['mcp'] = {'endpoint': cfg['mcp_endpoint'], 'transport': 'streamable-http',
                               'read_only': True, 'tools': 'schemas/mcp-tools.json'}
        if audience == 'public':
            (out / 'federation.json').write_text(
                json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    registry = load_registry(root)
    events = load_events(root)
    titles = {row['id']: row['title'] for row in rows}
    from .graph import build_graph, neighborhoods as graph_neighborhoods, write_graph
    graph = build_graph(root, audience=audience, rows=rows)
    neighborhoods = graph_neighborhoods(graph)
    write_graph(graph, out / 'graph')
    edges = _supersession_edges(rows)
    source_gaps = source_change_gaps(root, rows)
    (out / 'index.html').write_text(
        _index(cfg, rows, preview, registry, '', events, titles, audience,
               edges=edges, neighborhoods=neighborhoods),
        encoding='utf-8')
    (out / 'contribute.html').write_text(_contribute(cfg, preview, audience), encoding='utf-8')
    (out / 'disagreements.html').write_text(
        _disagreements(cfg, rows, preview, '', audience), encoding='utf-8')
    (out / 'connections.html').write_text(
        _connections_page(cfg, graph, preview, audience), encoding='utf-8')
    (out / 'gaps.html').write_text(
        _gaps_page(cfg, rows, graph, preview, audience, source_gaps=source_gaps),
        encoding='utf-8')
    (out / 'llms.txt').write_text(llms_text(cfg, rows), encoding='utf-8')
    (out / 'sources.html').write_text(
        _sources_page(cfg, rows, preview, '', audience), encoding='utf-8')

    buckets = _topic_buckets(rows, registry)
    topics_dir = out / 'topics'
    topics_dir.mkdir()
    (topics_dir / 'index.html').write_text(
        _topics_index(cfg, buckets, registry, preview, audience), encoding='utf-8')
    for topic_id, bucket in buckets.items():
        (topics_dir / f'{topic_id}.html').write_text(
            _topic_page(cfg, topic_id, bucket, registry, preview, events, titles, audience,
                        edges=edges),
            encoding='utf-8')

    by_event = {}
    for record in rows:
        if record.get('event'):
            by_event.setdefault(record['event'], []).append(record)
    events_dir = out / 'events'
    events_dir.mkdir()
    (events_dir / 'index.html').write_text(
        _events_index(cfg, rows, events, preview, audience), encoding='utf-8')
    for event_id in set(by_event) | set(events):
        (events_dir / f'{event_id}.html').write_text(
            _event_page(cfg, event_id, events.get(event_id), by_event.get(event_id, []),
                        registry, events, preview, titles, audience,
                        edges=edges),
            encoding='utf-8')

    guides = load_guides(root)
    guides_dir = out / 'guides'
    guides_dir.mkdir()
    counts, by_series = {}, {}
    for guide in guides:
        found = _series_records(root, guide['series'], preview, audience)
        by_series[guide['series']] = found
        counts[guide['series']] = len(_guide_items(found, edges))
    (guides_dir / 'index.html').write_text(
        _guides_index(cfg, guides, counts, preview, audience), encoding='utf-8')
    for guide in guides:
        series_dir = guides_dir / guide['series']
        series_dir.mkdir()
        series_records = by_series[guide['series']]
        editions = sorted({_approved_edition(r) for r in series_records} - {'undated'},
                          reverse=True)
        for edition in editions:
            (series_dir / f'{edition}.html').write_text(
                _guide_page(cfg, guide, series_records, edition, preview, '../../',
                            audience, editions=editions, edges=edges), encoding='utf-8')
            (series_dir / f'{edition}.md').write_text(
                _guide_markdown(cfg, guide, series_records, edition, editions=editions,
                                edges=edges), encoding='utf-8')
        (series_dir / 'index.html').write_text(
            _guide_page(cfg, guide, series_records, 'latest', preview, '../../', audience,
                        editions=editions, edges=edges),
            encoding='utf-8')
        (series_dir / 'changelog.md').write_text(
            _guide_changelog(guide, series_records, edges=edges), encoding='utf-8')

    skill_rows = _skill_records(root, preview, audience)
    licences = {}
    for entry in load_source_registry(root):
        url = entry.get('url')
        if isinstance(url, str) and entry.get('licence'):
            licences[url.rstrip('/')] = entry['licence']
    skills_dir = out / 'skills'
    skills_dir.mkdir()
    for record in skill_rows:
        rid = record['id']
        (skills_dir / f'{rid}.md').write_text(
            skill_sheets.sheet_markdown(cfg, record, licences=licences), encoding='utf-8')
        (skills_dir / f'{rid}.html').write_text(
            _page(cfg, f'{record.get("title", rid)} | {cfg["name"]}',
                  skill_sheets.sheet_body_html(cfg, record, licences=licences),
                  'Skills', preview, '../', audience), encoding='utf-8')
    (skills_dir / 'index.html').write_text(
        _page(cfg, 'Skill guidance | ' + cfg['name'],
              skill_sheets.index_body_html(cfg, skill_rows, licences=licences),
              'Skills', preview, '../', audience), encoding='utf-8')
    if not preview:
        (skills_dir / 'index.json').write_text(
            skill_sheets.index_json_text(cfg, skill_rows, licences=licences),
            encoding='utf-8')

    # Copy only images that an exported record references: a file in media/ belonging to a
    # pending or non-public record must not reach the site by being on disk.
    for item in (entry for row in rows for entry in row.get('media', [])):
        source = Path(root) / item['path']
        if source.is_file():
            target = out / item['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    return out


if __name__ == '__main__':
    build()
