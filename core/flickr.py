"""Read a Flickr photo page and draft what its slide says.

Photos of slides are evidence of a session, not a record. Optical character recognition on a
1024px conference photograph is lossy: it catches headings and misses body text, and it will
happily transcribe a name badge. So this creates a *local draft* for a person to condense,
never a public record.

No Flickr API key: the public page carries the image and description as metadata. OCR uses
the `tesseract` binary when it is installed; without it the draft is still created with the
link and description, and the command says so.
"""
import re, shutil, subprocess, tempfile
import urllib.request
from pathlib import Path

from .model import slug
from .notes import create_draft, draft_file, parse_draft, read_draft, render_draft

USER_AGENT = 'Mozilla/5.0 (compatible; OLN photo import; +https://mgifford.github.io/oln/)'
META_RE = r'<meta property="og:{name}" content="([^"]*)"'
ALLOWED_HOSTS = ('flickr.com', 'www.flickr.com')


def parse_page(html):
    """Extract the metadata the page already publishes."""
    def meta(name):
        match = re.search(META_RE.format(name=name), html)
        return match.group(1).strip() if match else ''

    return {
        'title': meta('title'),
        'description': meta('description'),
        'image': meta('image'),
        'page': meta('url'),
        'width': meta('image:width'),
        'height': meta('image:height'),
    }


def fetch_page(url, timeout=25):
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode('utf-8', 'replace')


def fetch_image(url, timeout=30):
    """Download to a temporary file and return its path."""
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    handle = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        handle.write(response.read())
    handle.close()
    return Path(handle.name)


def ocr_available():
    return shutil.which('tesseract') is not None


def ocr_image(path, timeout=120):
    if not ocr_available():
        raise RuntimeError('tesseract is not installed; install it to read text from images')
    completed = subprocess.run(['tesseract', str(path), '-', '-l', 'eng', '--psm', '3'],
                               capture_output=True, text=True, timeout=timeout)
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip() or 'tesseract failed')
    lines = [line.strip() for line in completed.stdout.splitlines()]
    return '\n'.join(line for line in lines if line)


def looks_like_url(text):
    return bool(re.match(r'^https?://', text)) or bool(
        re.match(r'^[\w.-]+\.[a-z]{2,}(/|$)', text))


def is_flickr_photo(url):
    from urllib.parse import urlsplit
    parts = urlsplit(url)
    return (parts.scheme in ('http', 'https')
            and (parts.hostname or '').lower() in ALLOWED_HOSTS)


def read_photo(url, fetch=fetch_page, ocr=ocr_image, download=fetch_image,
               available=ocr_available, run_ocr=True):
    """Read one Flickr photo. Returns metadata, recognised text and a note."""
    if not is_flickr_photo(url):
        raise ValueError('only public Flickr photo pages are accepted')
    meta = parse_page(fetch(url))
    image_url = meta.get('image')
    if not image_url:
        raise ValueError('the photo page did not expose an image')

    text, note = '', ''
    if run_ocr:
        if available():
            temporary = download(image_url)
            try:
                text = ocr(temporary)
            finally:
                temporary.unlink(missing_ok=True)
            if not text.strip():
                note = 'No text was recognised; the photo may show a room, people or a blank screen.'
        else:
            note = 'tesseract is not installed, so no text was read from the image.'
    return {'meta': meta, 'text': text, 'note': note, 'url': url}


def import_photo(root, url, event='', title='', topic=None, run_ocr=True,
                 fetch=fetch_page, ocr=ocr_image, download=fetch_image,
                 available=ocr_available, cfg=None, read=None):
    """Create a local draft from one Flickr photo. Returns (draft_id, info)."""
    read = read or read_photo(url, fetch=fetch, ocr=ocr, download=download,
                              available=available, run_ocr=run_ocr)
    meta, text, note = read['meta'], read['text'], read['note']

    description = meta.get('description', '')
    heading = title
    if not heading and description and not looks_like_url(description):
        heading = description
    if not heading:
        stamp = meta.get('title') or ''
        heading = f'Photo of a slide {stamp}'.strip()
    body_parts = ['## Context',
                  f'Photograph from the event. Source: {url}']
    if meta.get('description'):
        body_parts.append(f"Photo description: {meta['description']}")
    body_parts += ['', '## Extract from the image', text or note or '(nothing yet)', '',
                   '## Learnings', '', '## Open questions', '']

    draft_id, path = create_draft(root, heading, sources=[url], topics=topic or [],
                                  kind='lesson', cfg=cfg, event=event)
    draft = read_draft(root, draft_id, cfg)
    draft['body'] = '\n'.join(body_parts)
    draft_file(root, draft_id, cfg).write_text(render_draft(draft), encoding='utf-8')
    return draft_id, {'text': text, 'note': note, 'description': meta.get('description', ''),
                      'title': meta.get('title', ''), 'page': url}
