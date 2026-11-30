"""Export this node's sources as a standard bookmarks file.

A link library is better than this project at capture, tagging, read-later and archiving. This
module does not duplicate that: it writes the Netscape bookmarks format that Linkding,
Linkwarden, Shaarli and browsers already import, with each source's position and the records
that cite it.
"""
import json
from datetime import datetime, timezone
from html import escape
from pathlib import Path

from .model import normalise_url


def _rows(root):
    from .build import records
    entries = {}
    for record in records(root):
        for source in record.get('sources', []):
            url = source.get('url')
            if not url:
                continue
            key = normalise_url(url)
            entry = entries.setdefault(key, {
                'url': url, 'titles': [], 'descriptions': [], 'records': []})
            title = (source.get('title') or '').strip()
            if title and title not in entry['titles']:
                entry['titles'].append(title)
            position = (source.get('position') or '').strip()
            if position and position not in entry['descriptions']:
                entry['descriptions'].append(position)
            label = record.get('title') or record.get('id', '')
            if label and label not in entry['records']:
                entry['records'].append(label)
    return sorted(entries.values(), key=lambda entry: entry['url'])


def _title(entry):
    return entry['titles'][0] if entry['titles'] else entry['url']


def _description(entry):
    parts = []
    if entry['descriptions']:
        parts.append(' '.join(entry['descriptions']))
    if entry['records']:
        parts.append('Cited by: ' + ', '.join(entry['records']))
    return ' — '.join(parts)


def _timestamp(entry_date):
    try:
        parsed = datetime.strptime(entry_date, '%Y-%m-%d').replace(tzinfo=timezone.utc)
        return int(parsed.timestamp())
    except (TypeError, ValueError):
        return 0


def render(root):
    rows = _rows(root)
    lines = [
        '<!DOCTYPE NETSCAPE-Bookmark-file-1>',
        '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
        '<TITLE>Bookmarks</TITLE>',
        '<H1>Bookmarks</H1>',
        '<DL><p>',
    ]
    for entry in rows:
        lines.append(
            f'    <DT><A HREF="{escape(entry["url"], quote=True)}" '
            f'ADD_DATE="{_timestamp("")}">{escape(_title(entry))}</A>')
        description = _description(entry)
        if description:
            lines.append(f'    <DD>{escape(description)}')
    lines.append('</DL><p>')
    return '\n'.join(lines) + '\n', len(rows)


def export(root, out):
    text, count = render(root)
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')
    return count
