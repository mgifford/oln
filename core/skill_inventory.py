"""On-demand inventory of the skills a collection publishes.

A collection is a record of type `skill`: one org or project that publishes agent skills. This
module reads that collection at the revision the record pins and records what it currently
contains — name, description, path, licence, version and a content hash per `SKILL.md`.

The inventory is a catalogue, not a recommendation and not an adoption. Nothing is installed,
executed or copied. The build stays offline: this runs only when asked, and the report it writes
is a reviewed artifact like `reports/source-state.json`.

The description in a `SKILL.md` front matter is the publisher's own "use when" line, which is
the relevance signal a person shortlists from. The decision stays with the person.
"""
import hashlib, json
from pathlib import Path
from urllib.parse import urlsplit

from .sources import fetch, github_parts

SCHEMA_VERSION = 1
DEFAULT_OUT = 'reports/skills'
MAX_SKILLS = 300


def _unquote(value):
    text = str(value).strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ('"', "'"):
        inner = text[1:-1]
        return inner.replace('\\"', '"').replace("\\'", "'")
    return text


def parse_front_matter(text):
    """Parse the small YAML subset a SKILL.md front matter uses.

    No YAML dependency: keys, nested `metadata:`, quoted values and `|`/`>` blocks. Anything
    more elaborate is left as text rather than guessed at.
    """
    lines = str(text).splitlines()
    if not lines or lines[0].strip() != '---':
        return {}
    data, consumed = {}, False
    for index, line in enumerate(lines[1:], 1):
        if line.strip() == '---':
            consumed = True
            end = index
            break
    if not consumed:
        return {}
    block = lines[1:end]
    section, pending, buffer = None, None, []

    def flush():
        nonlocal pending, buffer
        if pending is not None:
            joined = ' '.join(part for part in buffer if part)
            data[pending] = joined
        pending, buffer = None, []

    for raw in block:
        if not raw.strip():
            if pending is not None:
                buffer.append('')
            continue
        indent = len(raw) - len(raw.lstrip(' '))
        stripped = raw.strip()
        if pending is not None and indent >= 2:
            buffer.append(stripped)
            continue
        flush()
        if ':' not in stripped:
            continue
        key, _, value = stripped.partition(':')
        key, value = key.strip(), value.strip()
        if indent == 0 and key == 'metadata' and not value:
            section = 'metadata'
            continue
        target = f'metadata.{key}' if (section == 'metadata' and indent >= 2) else key
        if indent == 0:
            section = None
        if value in ('|', '>', '|-', '>-', '|+', '>+'):
            pending = target
            buffer = []
        else:
            data[target] = _unquote(value)
    flush()
    return data


def skill_paths(tree_body):
    """Every SKILL.md path in a git tree response, sorted."""
    try:
        tree = (json.loads(tree_body or b'{}') if isinstance(tree_body, (bytes, str))
                else tree_body)
    except ValueError:
        return []
    entries = tree.get('tree', []) if isinstance(tree, dict) else []
    paths = [entry.get('path', '') for entry in entries
             if entry.get('type') == 'blob'
             and str(entry.get('path', '')).endswith('SKILL.md')]
    return sorted(path for path in paths if path)


def skill_entry(path, content):
    """One inventory row: what the file says about itself, plus a content hash."""
    meta = parse_front_matter(content.decode('utf-8', 'replace'))
    return {
        'front_matter': bool(meta),
        'name': meta.get('name', ''),
        'description': meta.get('description', ''),
        'license': meta.get('license', ''),
        'version': meta.get('metadata.version', ''),
        'author': meta.get('metadata.author', ''),
        'compatibility': meta.get('compatibility', ''),
        'path': path,
        'sha256': hashlib.sha256(content).hexdigest(),
    }


def _api_headers():
    import os
    headers = {'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN', '')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    return headers


def inventory_collection(url, revision, fetcher=fetch):
    """Read one repository at one revision. Returns the collection dict."""
    owner, repo = github_parts(url)
    if not owner or not revision:
        raise ValueError(f'{url}: needs a pinned revision on a GitHub repository')
    tree_url = (f'https://api.github.com/repos/{owner}/{repo}/git/trees/{revision}'
                '?recursive=1')
    # A recursive tree can be large (zivtech is 1.5 MB), so ask for more than the default
    # 256 KB and refuse a truncated tree rather than reporting a partial collection as empty.
    status, _headers, body = fetcher(tree_url, _api_headers(), limit=8 * 1024 * 1024)
    if status != 200:
        raise ValueError(f'{url}: tree request returned {status}')
    try:
        tree = json.loads(body or b'{}')
    except ValueError:
        raise ValueError(f'{url}: tree response was not JSON')
    if tree.get('truncated'):
        raise ValueError(f'{url}: tree response was truncated by GitHub')
    paths = skill_paths(tree)[:MAX_SKILLS]
    skills = []
    for path in paths:
        raw_url = f'https://raw.githubusercontent.com/{owner}/{repo}/{revision}/{path}'
        status, _headers, content = fetcher(raw_url)
        if status != 200:
            raise ValueError(f'{path}: file request returned {status}')
        skills.append(skill_entry(path, content))
    return {'url': url, 'revision': revision, 'skill_count': len(skills), 'skills': skills}


def inventory_record(record, licences=None, fetcher=fetch):
    """Inventory every pinned GitHub collection a skill record cites."""
    collections, errors = [], []
    for source in record.get('sources') or []:
        if not isinstance(source, dict) or not source.get('url'):
            continue
        owner, _repo = github_parts(source['url'])
        if not owner:
            continue
        if not source.get('revision'):
            errors.append(f'{source["url"]}: no revision pinned; pin one before inventorying')
            continue
        try:
            collection = inventory_collection(source['url'], source['revision'], fetcher)
        except ValueError as error:
            errors.append(str(error))
            continue
        licence = (licences or {}).get(source['url'].rstrip('/'))
        if licence:
            collection['collection_licence'] = licence
        collections.append(collection)
    report = {
        'schema_version': SCHEMA_VERSION,
        'kind': 'skill-inventory',
        'record': record.get('id', ''),
        'collections': collections,
    }
    return report, errors


def select_records(root, record_ids=()):
    """Approved public skill records, or the named ones. Returns (records, errors)."""
    from .model import iter_records
    records, errors, seen = [], [], set()
    for _path, record, error in iter_records(root):
        if error or not isinstance(record, dict):
            continue
        rid = record.get('id')
        if record.get('type') != 'skill':
            continue
        if record_ids and rid not in record_ids:
            continue
        if record.get('visibility') != 'public' or record.get('review_status') != 'approved':
            if rid in record_ids:
                errors.append(f'{rid}: only approved public skill records can be inventoried '
                              f'(this one is {record.get("visibility")}/'
                              f'{record.get("review_status")})')
            continue
        if rid in seen:
            errors.append(f'{rid}: duplicate id')
            continue
        seen.add(rid)
        records.append((_path, record))
    for wanted in record_ids:
        if wanted not in seen:
            errors.append(f'{wanted}: no approved public skill record with that id')
    records.sort(key=lambda item: item[1].get('title', ''))
    return records, errors


def write_inventories(root, record_ids=(), out_dir=None, fetcher=fetch):
    """Write one report per collection record. Returns (paths, errors)."""
    from .model import load
    from .sources import load_registry
    root = Path(root)
    directory = Path(out_dir) if out_dir else root / DEFAULT_OUT
    licences = {}
    for entry in load_registry(root):
        if isinstance(entry, dict) and entry.get('url') and entry.get('licence'):
            licences[entry['url'].rstrip('/')] = entry['licence']
    records, errors = select_records(root, record_ids)
    paths = []
    if records:
        directory.mkdir(parents=True, exist_ok=True)
    for _path, record in records:
        report, record_errors = inventory_record(record, licences, fetcher)
        errors.extend(f'{record.get("id", "")}: {message}' for message in record_errors)
        if not report['collections']:
            continue
        target = directory / f'{report["record"]}.json'
        target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                          encoding='utf-8')
        paths.append(target)
    return paths, errors
