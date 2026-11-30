"""Turn a bookmark export into private drafts.

The point is the handoff, not a second bookmark manager: a library (or a browser) exports the
Netscape format, and this reads it into `local/drafts`. Nothing is published; each draft still
needs a public summary before it can be promoted.
"""
import html
import re
from pathlib import Path

from .model import banned_host, normalise_url, safe_url
from .notes import create_draft, list_drafts

ENTRY = re.compile(
    r'<DT>\s*<A\s+[^>]*HREF\s*=\s*"([^"]+)"[^>]*>(.*?)</A>'
    r'(?:\s*<DD>(.*?))?(?=\s*<DT>|\s*</DL>|\Z)',
    re.IGNORECASE | re.DOTALL)
TAG = re.compile(r'<[^>]+>')


def _text(value):
    return ' '.join(html.unescape(TAG.sub(' ', value or '')).split())


def parse(text):
    bookmarks = []
    for match in ENTRY.finditer(text):
        url = html.unescape(match.group(1)).strip()
        title = _text(match.group(2))
        description = _text(match.group(3))
        bookmarks.append({'url': url, 'title': title, 'description': description})
    return bookmarks


def plan(root, path, cfg=None, limit=0):
    bookmarks = parse(Path(path).read_text(encoding='utf-8', errors='replace'))
    from .model import iter_records
    recorded = set()
    for _path, record, _error in iter_records(root):
        if isinstance(record, dict):
            for source in record.get('sources') or []:
                if isinstance(source, dict) and source.get('url'):
                    recorded.add(normalise_url(source['url']))
    drafted = set()
    for draft in list_drafts(root, cfg):
        for source in draft['meta'].get('sources', []):
            drafted.add(normalise_url(source))

    create, skipped, blocked, invalid = [], [], [], []
    seen = set()
    for bookmark in bookmarks:
        url = bookmark['url']
        key = normalise_url(url)
        if not safe_url(url):
            invalid.append((url, 'not an absolute http(s) URL'))
        elif banned_host(url):
            blocked.append((url, banned_host(url)))
        elif key in recorded:
            skipped.append((url, 'already recorded'))
        elif key in drafted or key in seen:
            skipped.append((url, 'already drafted or repeated'))
        else:
            create.append(bookmark)
            seen.add(key)
        if limit and len(create) >= limit:
            break
    return {'total': len(bookmarks), 'create': create, 'skipped': skipped,
            'blocked': blocked, 'invalid': invalid}


def apply(root, path, cfg=None, topics=(), limit=0):
    result = plan(root, path, cfg=cfg, limit=limit)
    created = []
    for bookmark in result['create']:
        title = bookmark['title'] or bookmark['url']
        draft_id, draft_path = create_draft(
            root, title, sources=[bookmark['url']], topics=topics,
            kind='resource', cfg=cfg)
        if bookmark['description']:
            text = draft_path.read_text(encoding='utf-8')
            marker = '## Context'
            addition = f'Bookmarked: {bookmark["url"]}\n\n{bookmark["description"]}\n\n'
            draft_path.write_text(
                text.replace(marker, addition + marker, 1), encoding='utf-8')
        created.append((bookmark['url'], draft_id))
    result['created'] = created
    return result


def report(result, applied=True):
    lines = [f"Bookmarks in file: {result['total']}"]
    if applied:
        lines.append(f"Created {len(result['created'])} private draft(s) in local/drafts")
        for url, draft_id in result['created'][:10]:
            lines.append(f'  + {draft_id} ({url})')
    else:
        lines.append(f"Would create {len(result['create'])} private draft(s)")
        for bookmark in result['create'][:10]:
            lines.append(f"  + {bookmark['title'] or bookmark['url']} ({bookmark['url']})")
    if result['skipped']:
        lines.append(f"Skipped {len(result['skipped'])} (already recorded or drafted)")
    if result['blocked']:
        lines.append(f"Skipped {len(result['blocked'])} blocked domain(s)")
    if result['invalid']:
        lines.append(f"Skipped {len(result['invalid'])} invalid URL(s)")
    lines.append('Drafts are private until you write a public summary and promote them.')
    return '\n'.join(lines)
