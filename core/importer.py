"""Import a curated Markdown compilation without duplicating sources.

Importing must be idempotent, because the same file will be handed over more than once, and
it must respect the review boundary: an approved record is never mutated by an import. New
material for a published record is staged in `knowledge/updates/` for review.

Rules:

* A section is matched to an existing record by exact title, then by source overlap.
* New record -> created as `pending`.
* Existing `pending` record -> sources merged directly (it is not published).
* Existing `approved` record -> the change is staged as a reviewable update.
* Existing `rejected` record -> skipped and reported.
* A URL already recorded anywhere is reported with the record that holds it.
* A URL in `config/import-exclusions.json` is never added, and the reason is shown.
* A source missing from the document is reported, never deleted.
"""
import json, re
from pathlib import Path

from .model import ID_RE, banned_host, record_file, safe_url, slug, today, write_record
from .terminology import term_hits

EXCLUSIONS_PATH = 'config/import-exclusions.json'
LINK_RE = re.compile(r'\[([^\]]*)\]\((https?://[^)\s]+)\)')
NUMBERED_RE = re.compile(r'^\d+\.\s')
TITLE_MATCH_MIN = 0.5
PLACEHOLDER_TITLES = {'link', 'here', 'this', 'source', 'website', 'read more'}


def strip_links(text):
    return LINK_RE.sub(r'\1', text).strip()


def links(text):
    return [url for _label, url in LINK_RE.findall(text)]


def link_pairs(text):
    return [(label.strip(), url) for label, url in LINK_RE.findall(text)]


def meaningful_title(label, url):
    """A Markdown label is the source title when it says something the URL does not."""
    text = (label or '').strip()
    if not text or text == url:
        return None
    if text.lower() in PLACEHOLDER_TITLES:
        return None
    return text


def parse_document(text):
    """Return {'title', 'intro', 'sections': [{'title','rows','paragraphs','items'}]}."""
    title, intro, sections, current = '', [], [], None
    for raw in text.replace('\r\n', '\n').split('\n'):
        line = raw.strip()
        if line.startswith('# ') and not title:
            title = line[2:].strip()
            continue
        if line.startswith('## '):
            current = {'title': line[3:].strip(), 'rows': [], 'paragraphs': [], 'items': []}
            sections.append(current)
            continue
        if not line:
            continue
        target = current['paragraphs'] if current else intro
        if line.startswith('|'):
            if current is None:
                continue
            cells = [c.strip() for c in line.strip('|').split('|')]
            if len(cells) < 2:
                continue
            if set(cells[0]) <= {'-', ' '} or cells[0].lower() == 'resource':
                continue
            current['rows'].append(cells)
        elif NUMBERED_RE.match(line) and current is not None:
            current['items'].append(line)
        else:
            target.append(line)
    return {'title': title, 'intro': '\n\n'.join(intro), 'sections': sections}


def section_sources(section):
    """Ordered [{'url','position', maybe 'title'}] plus shared annotations.

    Returns (sources, shared) where `shared` lists positions that a row applied to more
    than one link, so a reviewer can split them rather than guessing which link owns them.
    """
    seen, sources, shared = set(), [], []

    def add(url, position, label=''):
        if url in seen or not safe_url(url):
            return
        seen.add(url)
        entry = {'url': url}
        title = meaningful_title(label, url)
        if title:
            entry['title'] = title
        if position:
            entry['position'] = position
        sources.append(entry)

    for cells in section['rows']:
        description = ' '.join(cells[1:])
        position = strip_links(description)
        pairs = link_pairs(cells[0]) + link_pairs(description)
        for label, url in pairs:
            add(url, position, label)
        row_urls = [url for _label, url in pairs if safe_url(url)]
        if len(set(row_urls)) > 1 and position:
            shared.append({'urls': list(dict.fromkeys(row_urls)), 'position': position})

    for paragraph in section['paragraphs']:
        position = strip_links(paragraph)
        pairs = link_pairs(paragraph)
        for label, url in pairs:
            add(url, position, label)
        if len({url for _label, url in pairs}) > 1 and position:
            shared.append({'urls': [url for _label, url in pairs], 'position': position})
    return sources, shared


def section_notes(section):
    paragraphs = [strip_links(p) for p in section['paragraphs']]
    if section['items']:
        paragraphs.extend(strip_links(item) for item in section['items'])
    return '\n\n'.join(p for p in paragraphs if p)


def load_exclusions(root):
    path = Path(root) / EXCLUSIONS_PATH
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding='utf-8'))
    return {entry['url']: entry for entry in data.get('excluded', [])}


def save_exclusions(root, entries):
    path = Path(root) / EXCLUSIONS_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {'excluded': [entries[url] for url in sorted(entries)]}
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def record_index(root):
    """({url: record_id}, {lowercase title: record_id}, {record_id: record})."""
    by_url, by_title, by_id = {}, {}, {}
    for record_file in sorted((Path(root) / 'knowledge').glob('*.json')):
        try:
            record = json.loads(record_file.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if not isinstance(record, dict) or not record.get('id'):
            continue
        by_id[record['id']] = record
        if record.get('title'):
            by_title.setdefault(record['title'].strip().lower(), record['id'])
        for source in record.get('sources') or []:
            if isinstance(source, dict) and source.get('url'):
                by_url.setdefault(source['url'], record['id'])
    return by_url, by_title, by_id


def _match(section, sources, by_url, by_title):
    title_match = by_title.get(section['title'].strip().lower())
    if title_match:
        return title_match, 'title'
    counts = {}
    for source in sources:
        owner = by_url.get(source['url'])
        if owner:
            counts[owner] = counts.get(owner, 0) + 1
    if not counts:
        return None, None
    best = max(counts, key=counts.get)
    if counts[best] / max(len(sources), 1) >= TITLE_MATCH_MIN:
        return best, f'{counts[best]}/{len(sources)} sources already recorded'
    return None, None


def plan(root, path, prefix='', kind='', topics=(), excludes=(), reason='',
         topics_map=None, ids_map=None, summaries_map=None, event=''):
    """Work out what an import would do. Returns (plan_dict)."""
    raw_text = Path(path).read_text(encoding='utf-8')
    document = parse_document(raw_text)
    by_url, by_title, by_id = record_index(root)
    from . import updates as update_store
    staged = {u['record_id']: u for u in update_store.load_updates(root)
              if u.get('status') == 'pending'}
    staged_urls = {source['url']: record_id
                   for record_id, update in staged.items()
                   for source in update.get('add_sources', [])}
    excluded = load_exclusions(root)
    topics_map = topics_map or {}
    ids_map = ids_map or {}
    summaries_map = summaries_map or {}

    for url in excludes:
        if not safe_url(url):
            raise ValueError(f'--exclude needs an absolute http(s) URL: {url!r}')
        excluded.setdefault(url, {'url': url, 'reason': reason or 'excluded by maintainer',
                                  'added': today()})

    records, skipped, new_records, shared_all = [], [], [], []
    for section in document['sections']:
        sources, shared = section_sources(section)
        if not sources and not section['items'] and not section['paragraphs']:
            continue
        shared_all.extend({'section': section['title'], **item} for item in shared)
        record_id, matched_by = _match(section, sources, by_url, by_title)
        if not record_id:
            derived = ids_map.get(section['title']) or slug(
                (prefix + '-' if prefix else '') + section['title'])
            if not ID_RE.fullmatch(derived):
                raise ValueError(f'cannot derive a record id from section {section["title"]!r}')
            record_id = derived
            matched_by = 'new'

        existing = by_id.get(record_id)
        status = (existing or {}).get('review_status')
        if matched_by == 'new':
            action = 'create'
        elif status == 'approved':
            action = 'stage'
        elif status == 'pending':
            action = 'update'
        else:
            action = 'skip'

        new_sources, skipped_here = [], []
        for source in sources:
            url = source['url']
            banned = banned_host(url)
            if banned:
                skipped_here.append((url, 'blocked domain: ' + banned))
            elif url in excluded:
                skipped_here.append((url, 'excluded: ' + excluded[url].get('reason', '')))
            elif url in by_url:
                skipped_here.append((url, 'already recorded in ' + by_url[url]))
            elif url in staged_urls:
                skipped_here.append((url, 'already staged for ' + staged_urls[url]))
            else:
                new_sources.append(source)

        notes = section_notes(section)
        auto_summary, supplied = None, False
        if action == 'create':
            supplied = bool(summaries_map.get(section['title']))
            first = section['paragraphs'][0] if section['paragraphs'] else ''
            if supplied:
                auto_summary = summaries_map[section['title']]
            elif first:
                auto_summary = strip_links(first)[:280].strip()
            elif sources:
                auto_summary = f'{len(sources)} annotated sources on {section["title"].lower()}.'
            else:
                auto_summary = section['title'] + '.'
            new_records.append(record_id)

        records.append({
            'id': record_id,
            'section': section['title'],
            'matched_by': matched_by,
            'action': action,
            'status': status,
            'type': kind or ('practice' if section['items'] and not sources else 'resource'),
            'topics': list(topics_map.get(section['title'], list(topics))),
            'sources_in_file': len(sources),
            'document_urls': [source['url'] for source in sources],
            'new_sources': new_sources,
            'notes': notes,
            'summary': auto_summary,
            'summary_supplied': supplied,
            'is_new': matched_by == 'new',
        })
        skipped.extend(skipped_here)
        for source in new_sources:
            by_url[source['url']] = record_id

    result = {
        'document': document['title'],
        'intro': document['intro'],
        'records': records,
        'skipped': skipped,
        'new_records': new_records,
        'exclusions': excluded,
        'topics': list(topics),
        'event': event,
        'shared': shared_all,
        'terminology': sorted({term for term, _guidance in term_hits(raw_text)}),
    }
    result['missing_from_file'] = _missing_from_file(root, records)
    return result


def _missing_from_file(root, records):
    """Sources a matched record holds that this document no longer lists."""
    missing = []
    for entry in records:
        if entry['is_new']:
            continue
        path = Path(root) / 'knowledge' / f'{entry["id"]}.json'
        if not path.exists():
            continue
        record = json.loads(path.read_text(encoding='utf-8'))
        listed = {source.get('url') for source in record.get('sources') or []}
        gone = sorted(listed - set(entry['document_urls']))
        if gone:
            missing.append((entry['id'], gone))
    return missing


def apply(root, result):
    """Create, merge or stage what the plan described. Returns a summary of writes."""
    from . import updates as update_store

    root = Path(root)
    created, updated, staged, skipped = [], [], [], []
    added = 0
    for entry in result['records']:
        path = record_file(root, entry['id']) or (root / 'knowledge' / f'{entry["id"]}.json')
        if entry['action'] == 'skip':
            skipped.append(entry['id'])
            continue
        if entry['action'] == 'stage':
            if not entry['new_sources']:
                continue
            update_store.stage(root, entry['id'], add_sources=entry['new_sources'],
                               origin=f'import: {result["document"] or "document"}')
            staged.append(entry['id'])
            added += len(entry['new_sources'])
            continue
        if path.exists():
            record = json.loads(path.read_text(encoding='utf-8'))
            current = [s.get('url') for s in record.get('sources') or []]
            new = [s for s in entry['new_sources'] if s['url'] not in current]
            if new:
                record.setdefault('sources', []).extend(new)
                write_record(path, record)
                updated.append(entry['id'])
                added += len(new)
            continue
        record = {
            'id': entry['id'],
            'type': entry['type'],
            'title': entry['section'],
            'summary': entry['summary'] or entry['section'] + '.',
            'topics': entry['topics'],
            'visibility': 'public',
            'review_status': 'pending',
            'captured_at': today(),
            'sources': entry['new_sources'],
            'evidence': [],
            'summary_status': 'written' if entry['summary_supplied'] else 'auto',
        }
        if result.get('event'):
            record['event'] = result['event']
        if entry['notes']:
            record['notes'] = entry['notes']
        write_record(path, record)
        created.append(entry['id'])
        added += len(entry['new_sources'])
    if result['exclusions'] or (root / EXCLUSIONS_PATH).exists():
        save_exclusions(root, result['exclusions'])
    return {'created': created, 'updated': updated, 'staged': staged,
            'skipped': skipped, 'added': added}


def report(result, applied=None):
    lines = [f"Document: {result['document'] or '(untitled)'}",
             f"Sections: {len(result['records'])}"]
    up_to_date = [entry for entry in result['records']
                  if entry['action'] in ('stage', 'update') and not entry['new_sources']]
    for action, label in (('create', 'New records'), ('stage', 'Staged updates for review'),
                          ('update', 'Pending records updated'), ('skip', 'Skipped')):
        entries = [entry for entry in result['records'] if entry['action'] == action]
        if action == 'stage':
            entries = [entry for entry in entries if entry['new_sources']]
        if not entries:
            continue
        lines.append(f'{label}: {len(entries)}')
        for entry in entries:
            detail = f"{entry['sources_in_file']} sources"
            if action == 'create':
                detail += (', summary supplied' if entry['summary_supplied']
                           else ', summary auto-generated — edit before approving')
            if entry['new_sources']:
                detail += f", +{len(entry['new_sources'])} new"
            lines.append(f"  {entry['id']} [{entry['matched_by']}] ({detail})")
    if up_to_date:
        lines.append(f'Already up to date: {len(up_to_date)} matched record(s)')

    lines.append(f"Sources already recorded or excluded: {len(result['skipped'])}")
    excluded = [s for s in result['skipped'] if s[1].startswith('excluded')]
    blocked = [s for s in result['skipped'] if s[1].startswith('blocked')]
    elsewhere = [s for s in result['skipped'] if s[1] not in excluded and s[1] not in blocked]
    for url, why in blocked:
        lines.append(f"  - blocked domain: {url} ({why.split(': ', 1)[-1]})")
    for url, why in excluded:
        lines.append(f"  - excluded: {url} ({why.split(': ', 1)[-1]})")
    if elsewhere:
        lines.append(f"  - already recorded: {len(elsewhere)} (not re-added)")
        for url, why in elsewhere[:10]:
            lines.append(f"      {url} ({why.split(' in ')[-1]})")

    if result.get('shared'):
        lines.append(f"Shared annotations needing review: {len(result['shared'])}")
        for item in result['shared'][:5]:
            lines.append(f"  ? {item['section']}: one annotation covers "
                         f"{len(item['urls'])} links")

    if result.get('terminology'):
        lines.append('Terminology to review: ' + ', '.join(result['terminology']))
        lines.append('  Use Indigenous in this node\'s own words; use Inuit, Inuktut or '
                     'Inuktitut, never Eskimo. Official names may keep their wording.')
    if result.get('missing_from_file'):
        lines.append('In the record but no longer in the document (kept):')
        for record_id, urls in result['missing_from_file']:
            lines.append(f'  ! {record_id}: {len(urls)} source(s)')
    if applied:
        lines.append(f"Wrote: {len(applied['created'])} created, "
                     f"{len(applied['updated'])} updated, "
                     f"{len(applied['staged'])} staged, {applied['added']} sources added")
    return '\n'.join(lines)
