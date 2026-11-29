"""Import a curated Markdown compilation without duplicating sources.

The compilation is a human document: headings, tables of links with annotations, and
sometimes paragraphs or numbered lists. Importing it must be idempotent, because the same
file will be handed over more than once.

Rules:

* A section is matched to an existing record by exact title, then by source overlap. A
  matched record is updated, never duplicated.
* A URL that is already recorded anywhere is reported as skipped, not re-added.
* A URL listed in ``config/import-exclusions.json`` is never added again. Exclusions are
  kept in the node, not in an agent's memory between sessions.
* Sources present in a record but absent from the file are reported, never deleted: the
  record may have been edited deliberately.
* Imported records are `pending`. Import does not approve anything.
"""
import json, re
from pathlib import Path

from .model import ID_RE, banned_host, safe_url, slug, today, write_record

EXCLUSIONS_PATH = 'config/import-exclusions.json'
LINK_RE = re.compile(r'\[([^\]]*)\]\((https?://[^)\s]+)\)')
NUMBERED_RE = re.compile(r'^\d+\.\s')
TITLE_MATCH_MIN = 0.5


def strip_links(text):
    return LINK_RE.sub(r'\1', text).strip()


def links(text):
    return [url for _label, url in LINK_RE.findall(text)]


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
    """Ordered [(url, position)] for one section, deduplicated by URL."""
    seen, sources = set(), []

    def add(url, position):
        if url in seen or not safe_url(url):
            return
        seen.add(url)
        sources.append({'url': url, 'position': position})

    for cells in section['rows']:
        position = strip_links(' '.join(cells[1:]))
        for url in links(cells[0]) + links(' '.join(cells[1:])):
            add(url, position)
    for paragraph in section['paragraphs']:
        for url in links(paragraph):
            add(url, strip_links(paragraph))
    return sources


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
    """{url: record_id} and {lowercase title: record_id} across every record."""
    by_url, by_title = {}, {}
    for record_file in sorted((Path(root) / 'knowledge').rglob('*.json')):
        try:
            record = json.loads(record_file.read_text(encoding='utf-8'))
        except ValueError:
            continue
        if not isinstance(record, dict):
            continue
        if record.get('title'):
            by_title.setdefault(record['title'].strip().lower(), record['id'])
        for source in record.get('sources') or []:
            if isinstance(source, dict) and source.get('url'):
                by_url.setdefault(source['url'], record['id'])
    return by_url, by_title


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
    """Work out what an import would do. Returns (plan_dict, exclusions)."""
    document = parse_document(Path(path).read_text(encoding='utf-8'))
    topics_map = topics_map or {}
    ids_map = ids_map or {}
    summaries_map = summaries_map or {}
    by_url, by_title = record_index(root)
    excluded = load_exclusions(root)
    today_str = today()

    for url in excludes:
        if not safe_url(url):
            raise ValueError(f'--exclude needs an absolute http(s) URL: {url!r}')
        excluded.setdefault(url, {'url': url, 'reason': reason or 'excluded by maintainer',
                                  'added': today_str})

    records, skipped, unmatched_sections = [], [], []
    for section in document['sections']:
        sources = section_sources(section)
        if not sources and not section['items'] and not section['paragraphs']:
            continue
        record_id, matched_by = _match(section, sources, by_url, by_title)
        if not record_id:
            derived = ids_map.get(section['title']) or slug(
                (prefix + '-' if prefix else '') + section['title'])
            if not ID_RE.fullmatch(derived):
                raise ValueError(f'cannot derive a record id from section {section["title"]!r}')
            record_id = derived
            matched_by = 'new'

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
            else:
                new_sources.append(source)

        notes = section_notes(section)
        auto_summary, supplied = None, False
        if matched_by == 'new':
            supplied = bool(summaries_map.get(section['title']))
            first = section['paragraphs'][0] if section['paragraphs'] else ''
            if summaries_map.get(section['title']):
                auto_summary = summaries_map[section['title']]
            elif first:
                auto_summary = strip_links(first)[:280].strip()
            elif sources:
                auto_summary = f'{len(sources)} annotated sources on {section["title"].lower()}.'
            else:
                auto_summary = section['title'] + '.'
            unmatched_sections.append(record_id)

        section_topics = topics_map.get(section['title'], list(topics))
        records.append({
            'id': record_id,
            'topics': list(section_topics),
            'section': section['title'],
            'matched_by': matched_by,
            'type': kind or ('practice' if section['items'] and not sources else 'resource'),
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
        'new_records': unmatched_sections,
        'exclusions': excluded,
        'topics': list(topics),
        'event': event,
    }
    result['missing_from_file'] = _missing_from_file(root, records)
    return result


def _missing_from_file(root, records):
    """Sources a matched record holds that this document no longer lists.

    Reported, never deleted: the record may have been edited deliberately.
    """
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
    """Create or update records from a plan. Returns a summary of writes."""
    root = Path(root)
    created, updated, added = [], [], 0
    for entry in result['records']:
        path = root / 'knowledge' / f'{entry["id"]}.json'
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
            'next_steps': 'Edit the auto-generated summary, then review the sources before approval.',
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
    return {'created': created, 'updated': updated, 'added': added}


def report(result, applied=None):
    lines = [f"Document: {result['document'] or '(untitled)'}",
             f"Sections: {len(result['records'])}"]
    new = [r for r in result['records'] if r['is_new']]
    matched = [r for r in result['records'] if not r['is_new']]
    lines.append(f"New records: {len(new)}")
    for entry in new:
        label = ('summary supplied' if entry['summary_supplied']
                 else 'summary auto-generated, edit before approving')
        lines.append(f"  + {entry['id']} ({entry['sources_in_file']} sources, {label})")
    lines.append(f"Matched existing records: {len(matched)}")
    for entry in matched:
        extra = f", +{len(entry['new_sources'])} new" if entry['new_sources'] else ''
        lines.append(f"  = {entry['id']} [{entry['matched_by']}]{extra}")
    lines.append(f"Sources already recorded or excluded: {len(result['skipped'])}")
    excluded = [s for s in result['skipped'] if s[1].startswith('excluded')]
    elsewhere = [s for s in result['skipped'] if not s[1].startswith('excluded')]
    for url, why in excluded:
        lines.append(f"  - excluded: {url} ({why.split(': ', 1)[-1]})")
    if elsewhere:
        lines.append(f"  - already recorded: {len(elsewhere)} (not re-added)")
    if result.get('missing_from_file'):
        lines.append('In the record but no longer in the document (kept):')
        for record_id, urls in result['missing_from_file']:
            lines.append(f'  ! {record_id}: {len(urls)} source(s)')
    if applied:
        lines.append(f"Wrote: {len(applied['created'])} created, "
                     f"{len(applied['updated'])} updated, {applied['added']} sources added")
    return '\n'.join(lines)
