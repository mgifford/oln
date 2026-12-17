"""External knowledge collections.

An external collection is independently maintained. OLN does not mirror it. The registry
(`config/collections.json`) holds hand-reviewed facts about the collection, its discovery
mechanism, reuse status, topics, events and known limits. Discovery state lives under
`reports/collections/`, so it is not duplicated in the registry.

Discovery has two small adapters: a JSON document, or a JavaScript global assigned to a JSON
array (read with ``json.JSONDecoder``, never evaluated). It fetches one metadata document,
not a transcript, recording or PDF. Retrieved text is data. Nothing here writes a knowledge
record, approves a claim or calls an upstream MCP service.
"""
import hashlib
import json
import re
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

from .model import iter_records, safe_url
from .sources import USER_AGENT

REGISTRY_PATH = 'config/collections.json'
STATE_DIR = 'reports/collections'
COLLECTION_TYPES = ('external-knowledge-collection',)
ADAPTERS = ('js-array', 'json', 'manual')
STATUSES = ('pending', 'approved', 'rejected')
REVIEW_REQUIRED = (True, False)
INTERVALS = ('daily', 'weekly', 'monthly')
ACCESS_BOOLEAN = (True, False)
API_STATUSES = ('verified', 'unverified', 'none-published', 'blocked', 'not-applicable')
REUSE_STATUSES = ('link', 'index', 'reference', 'download', 'redistribute', 'unverified',
                  'not-applicable')
LICENCE_STATUSES = ('verified', 'unverified', 'restricted', 'not-applicable')
ID_RE = re.compile(r'^[a-z0-9][a-z0-9-]*$')
ENTRY_ID_RE = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._:-]{0,199}$')
MAX_BYTES = 2_000_000
MAX_ENTRIES = 5000


def _now():
    return datetime.now().strftime('%Y-%m-%d')


def load_registry(root):
    path = Path(root) / REGISTRY_PATH
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding='utf-8'))
    if isinstance(data, dict):
        return data.get('collections') or []
    return data


def by_id(root):
    return {entry['id']: entry for entry in load_registry(root)
            if isinstance(entry, dict) and entry.get('id')}


def state_path(root, collection_id):
    return Path(root) / STATE_DIR / f'{collection_id}.json'


def report_path(root, collection_id):
    return Path(root) / STATE_DIR / f'{collection_id}.md'


def load_state(root, collection_id):
    path = state_path(root, collection_id)
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def save_state(root, collection_id, state):
    path = state_path(root, collection_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, sort_keys=True, ensure_ascii=False) + '\n',
                    encoding='utf-8')


def validate_collections(entries, event_ids=None):
    """Return structural errors for the collection registry."""
    errors, seen = [], set()
    if not isinstance(entries, list):
        return ['collections must be a list']
    for index, entry in enumerate(entries, 1):
        label = entry.get('id') or f'entry {index}' if isinstance(entry, dict) else f'entry {index}'
        if not isinstance(entry, dict):
            errors.append(f'{label}: must be an object')
            continue
        if not isinstance(entry.get('id'), str) or not ID_RE.fullmatch(entry['id']):
            errors.append(f'{label}: id must match [a-z0-9][a-z0-9-]*')
        elif entry['id'] in seen:
            errors.append(f'{label}: duplicate id')
        else:
            seen.add(entry['id'])
        if not isinstance(entry.get('name'), str) or not entry['name'].strip():
            errors.append(f'{label}: name is required')
        if entry.get('type') not in COLLECTION_TYPES:
            errors.append(f'{label}: type must be one of {", ".join(COLLECTION_TYPES)}')
        if not safe_url(entry.get('url')):
            errors.append(f'{label}: url must be an absolute http(s) URL')
        if not isinstance(entry.get('description'), str) or not entry['description'].strip():
            errors.append(f'{label}: description is required')
        if entry.get('review_status') not in STATUSES:
            errors.append(f'{label}: review_status must be one of {", ".join(STATUSES)}')
        topics = entry.get('topics')
        if not isinstance(topics, list) or not all(isinstance(item, str) and item.strip()
                                                   for item in topics):
            errors.append(f'{label}: topics must be a list of non-empty strings')
        languages = entry.get('languages')
        if languages is not None and (not isinstance(languages, list)
                                      or not all(isinstance(item, str) for item in languages)):
            errors.append(f'{label}: languages must be a list of strings')
        if event_ids is not None:
            events = entry.get('events')
            if events is not None and (not isinstance(events, list)
                                       or not all(isinstance(item, str) for item in events)):
                errors.append(f'{label}: events must be a list of event ids')
            else:
                for event in events or []:
                    if event not in event_ids:
                        errors.append(f'{label}: event {event!r} is not in config/events.json')
        access = entry.get('access')
        if not isinstance(access, dict):
            errors.append(f'{label}: access must be an object')
        else:
            if access.get('public') not in ACCESS_BOOLEAN:
                errors.append(f'{label}: access.public must be true or false')
            if access.get('discovery_method') not in ADAPTERS:
                errors.append(f'{label}: access.discovery_method must be one of '
                              f'{", ".join(ADAPTERS)}')
            for key in ('api_status', 'mcp_status'):
                if access.get(key) not in API_STATUSES:
                    errors.append(f'{label}: access.{key} must be one of '
                                  f'{", ".join(API_STATUSES)}')
        reuse = entry.get('reuse')
        if not isinstance(reuse, dict):
            errors.append(f'{label}: reuse must be an object')
        else:
            for key in ('metadata', 'content', 'transcript'):
                if reuse.get(key) not in REUSE_STATUSES:
                    errors.append(f'{label}: reuse.{key} must be one of '
                                  f'{", ".join(REUSE_STATUSES)}')
            if reuse.get('licence_status') not in LICENCE_STATUSES:
                errors.append(f'{label}: reuse.licence_status must be one of '
                              f'{", ".join(LICENCE_STATUSES)}')
        refresh = entry.get('refresh')
        if not isinstance(refresh, dict):
            errors.append(f'{label}: refresh must be an object')
        else:
            if refresh.get('interval') not in INTERVALS:
                errors.append(f'{label}: refresh.interval must be one of '
                              f'{", ".join(INTERVALS)}')
            if refresh.get('review_required') not in REVIEW_REQUIRED:
                errors.append(f'{label}: refresh.review_required must be true or false')
        limitations = entry.get('limitations')
        if limitations is not None and (not isinstance(limitations, list)
                                        or not all(isinstance(item, str) for item in limitations)):
            errors.append(f'{label}: limitations must be a list of strings')
        if entry.get('enabled') is not None and not isinstance(entry.get('enabled'), bool):
            errors.append(f'{label}: enabled must be true or false')
        spec = entry.get('discovery')
        if not isinstance(spec, dict):
            errors.append(f'{label}: discovery must be an object')
            continue
        if spec.get('enabled') is not None and not isinstance(spec.get('enabled'), bool):
            errors.append(f'{label}: discovery.enabled must be true or false')
        adapter = spec.get('adapter')
        if adapter not in ADAPTERS:
            errors.append(f'{label}: discovery.adapter must be one of {", ".join(ADAPTERS)}')
        if adapter != 'manual':
            if not safe_url(spec.get('data_url')):
                errors.append(f'{label}: discovery.data_url must be an absolute http(s) URL')
            fields = spec.get('fields')
            if not isinstance(fields, dict) or not fields.get('id') or not fields.get('title'):
                errors.append(f'{label}: discovery.fields needs at least id and title')
            if adapter == 'js-array' and not isinstance(spec.get('variable'), str):
                errors.append(f'{label}: discovery.variable is required for js-array')
        if spec.get('robots_url') is not None and not safe_url(spec.get('robots_url')):
            errors.append(f'{label}: discovery.robots_url must be an absolute http(s) URL')
        for key in ('etag', 'last_modified', 'last_success', 'last_attempt', 'last_change'):
            if key in entry:
                errors.append(f'{label}: {key} is discovery state, not registry metadata; '
                              f'it belongs in reports/collections/')
    return errors


def record_collections(record, entries):
    """Effective collection ids for a record. Explicit ids plus matching event ids."""
    found = set(value for value in (record.get('collections') or [])
                if isinstance(value, str))
    event = record.get('event')
    if isinstance(event, str) and event:
        for entry in entries:
            if isinstance(entry, dict) and event in (entry.get('events') or []):
                found.add(entry.get('id'))
    known = {entry.get('id') for entry in entries if isinstance(entry, dict)}
    return sorted(found & known)


def membership(rows, entries):
    return {record['id']: record_collections(record, entries) for record in rows
            if isinstance(record, dict) and record.get('id')}


def records_for(collection_id, rows, entries):
    return [record for record in rows
            if collection_id in record_collections(record, entries)]


def fetch(url, headers=None, timeout=25, limit=MAX_BYTES, retries=2, backoff=1.0):
    """Bounded GET. Returns (status, headers, body). Retries only transient failures."""
    request = Request(url, headers={'User-Agent': USER_AGENT, **(headers or {})})
    last_error = None
    for attempt in range(retries + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                body = response.read(limit + 1)
                if len(body) > limit:
                    raise OSError(f'response is larger than {limit} bytes')
                return response.status, dict(response.headers), body
        except HTTPError as exc:
            body = exc.read(limit) if exc.fp else b''
            headers_out = dict(exc.headers or {})
            if exc.code == 304:
                return 304, headers_out, b''
            last_error = f'HTTP {exc.code}'
            if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(backoff * (2 ** attempt))
                continue
            # Return the status: a 404 robots.txt means no directives, and a caller can
            # report a 4xx/5xx body without pretending the transport failed.
            return exc.code, headers_out, body
        except (URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
            if attempt < retries:
                time.sleep(backoff * (2 ** attempt))
                continue
            raise OSError(last_error) from exc
    raise OSError(last_error or 'request failed')


def header(headers, name):
    wanted = name.lower()
    for key, value in (headers or {}).items():
        if str(key).lower() == wanted:
            return value
    return None


def parse_js_array(text, variable):
    """Read a JSON array assigned to a named JavaScript global. Never evaluates code."""
    pattern = re.compile(r'(?:(?:window|globalThis)\.)?' + re.escape(variable) + r'\s*=\s*')
    match = pattern.search(text)
    if not match:
        raise ValueError(f'could not find an assignment to {variable!r}')
    start = text.find('[', match.end())
    if start < 0:
        raise ValueError(f'{variable!r} is not assigned an array')
    try:
        value, _end = json.JSONDecoder().raw_decode(text, start)
    except ValueError as exc:
        raise ValueError(f'{variable!r} is not valid JSON: {exc}') from exc
    if not isinstance(value, list):
        raise ValueError(f'{variable!r} is not an array')
    return value


def _get(item, field):
    if not field:
        return None
    value = item
    for part in str(field).split('.'):
        if not isinstance(value, dict):
            return None
        value = value.get(part)
    return value


def _strings(value):
    if isinstance(value, list):
        return [str(item) for item in value if isinstance(item, (str, int, float))]
    if isinstance(value, str) and value.strip():
        return [value]
    return []


def _hash(value):
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()


def _flatten_ids(value):
    if isinstance(value, dict):
        found = []
        for item in value.values():
            found.extend(_flatten_ids(item))
        return found
    if isinstance(value, (list, tuple)):
        found = []
        for item in value:
            found.extend(_flatten_ids(item))
        return found
    return [str(value)] if isinstance(value, (str, int, float)) else []


def normalise_entry(item, spec):
    """One upstream entry reduced to linkable metadata and content hashes, not content."""
    if not isinstance(item, dict):
        raise ValueError('entry is not an object')
    fields = spec.get('fields') or {}
    entry_id = _get(item, fields.get('id', 'id'))
    if not isinstance(entry_id, (str, int)) or not str(entry_id).strip():
        raise ValueError('entry has no id')
    entry_id = str(entry_id).strip()
    if not ENTRY_ID_RE.fullmatch(entry_id):
        raise ValueError(f'entry id {entry_id!r} is not a stable identifier')
    title = _get(item, fields.get('title', 'title'))
    if not isinstance(title, (str, int, float)) or not str(title).strip():
        raise ValueError(f'entry {entry_id!r} has no title')
    title = ' '.join(str(title).split())[:500]

    template = spec.get('url_template')
    if template:
        url = str(template).replace('{id}', entry_id)
    else:
        url = _get(item, fields.get('url'))
    if not safe_url(url):
        raise ValueError(f'entry {entry_id!r} has no safe canonical URL')

    date = _get(item, fields.get('date'))
    date = ' '.join(str(date).split()) if date is not None else ''
    topics = _strings(_get(item, fields.get('topics')))
    themes = _strings(_get(item, fields.get('themes')))
    regions = _strings(_get(item, fields.get('regions')))
    transcript = _get(item, fields.get('transcript'))
    recording = _get(item, fields.get('recording'))
    transcript = transcript if safe_url(transcript) else ''
    recording = recording if safe_url(recording) else ''

    hashed = {}
    for key in ('summary', 'takeaways', 'questions', 'speakers', 'topics', 'themes',
                'regions', 'title', 'date', 'transcript', 'recording'):
        field = fields.get(key)
        if field is None and key in ('title', 'date'):
            field = key
        hashed[key] = _hash(_get(item, field) if field else None)
    return {
        'id': entry_id,
        'url': url,
        'title': title,
        'date': date,
        'topics': topics,
        'themes': themes,
        'regions': regions,
        'speaker_count': len(_strings(_get(item, fields.get('speakers')))),
        'transcript_url': transcript,
        'recording_url': recording,
        'has_transcript': bool(transcript),
        'has_recording': bool(recording),
        'content_hash': _hash(item),
        'field_hashes': hashed,
    }


def _entries_from_text(text, spec):
    adapter = spec.get('adapter')
    if adapter == 'json':
        data = json.loads(text)
        path = spec.get('items_path')
        if path:
            for part in str(path).split('.'):
                data = data.get(part) if isinstance(data, dict) else None
        if not isinstance(data, list):
            raise ValueError('the JSON document is not a list of entries')
    elif adapter == 'js-array':
        data = parse_js_array(text, str(spec.get('variable') or ''))
    else:
        raise ValueError(f'unsupported adapter {adapter!r}')
    if len(data) > MAX_ENTRIES:
        raise ValueError(f'{len(data)} entries exceeds the limit of {MAX_ENTRIES}')
    entries, warnings = {}, []
    for index, item in enumerate(data, 1):
        try:
            entry = normalise_entry(item, spec)
        except ValueError as exc:
            warnings.append(f'entry {index}: {exc}')
            continue
        if entry['id'] in entries:
            warnings.append(f'entry {index}: duplicate upstream id {entry["id"]!r}')
            continue
        entries[entry['id']] = entry
    return entries, warnings


def robots_allows(text, path, agent='oln'):
    """Apply the User-agent groups that match us. Longest matching prefix wins."""
    groups, current, last_agent = [], None, False
    for line in str(text).splitlines():
        line = line.split('#', 1)[0].strip()
        if not line or ':' not in line:
            continue
        key, value = line.split(':', 1)
        key, value = key.strip().lower(), value.strip()
        if key == 'user-agent':
            if current is None or not last_agent:
                current = {'agents': [], 'rules': []}
                groups.append(current)
            current['agents'].append(value.lower())
            last_agent = True
        elif key in ('allow', 'disallow'):
            if current is not None:
                current['rules'].append((key, value))
            last_agent = False
        else:
            last_agent = False
    rules = []
    for group in groups:
        if any(name == '*' or name == agent.lower() for name in group['agents']):
            rules.extend(group['rules'])
    best = None
    for rule, prefix in rules:
        if not prefix:
            continue
        if path.startswith(prefix):
            if best is None or len(prefix) > best[0] or (
                    len(prefix) == best[0] and rule == 'allow'):
                best = (len(prefix), rule)
    return best is None or best[1] == 'allow'


STOPWORDS = frozenset('''a an and are as at be been but by can could do does for from how in
into is it its of on or should that the their them then there these this to was were what
when where which who why will with would about each other between over under the global
digital health forum gdhf'''.split())


def _tokens(text):
    return {token for token in re.findall(r'[a-z0-9]+', str(text or '').lower())
            if token not in STOPWORDS and len(token) > 1}


def _title_overlap(left, right):
    a, b = _tokens(left), _tokens(right)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def duplicate_candidates(entries, records):
    """Potential overlaps between upstream entries and existing OLN records. Never a finding."""
    found = []
    for entry in entries:
        matches = []
        for record in records:
            if not isinstance(record, dict) or not record.get('id'):
                continue
            if record.get('visibility', 'public') != 'public':
                continue
            reasons = []
            for source in record.get('sources') or []:
                url = source.get('url') if isinstance(source, dict) else None
                if url and url == entry['url']:
                    reasons.append('cites the same collection URL')
                if url and entry.get('transcript_url') and url == entry['transcript_url']:
                    reasons.append('cites the same transcript URL')
            upstream = record.get('upstream')
            if isinstance(upstream, dict) and entry['id'] in _flatten_ids(upstream.get('ids')):
                reasons.append('records the same upstream id')
            overlap = _title_overlap(entry.get('title'), record.get('title'))
            if overlap >= 0.6:
                reasons.append(f'title overlap {overlap:.2f}')
            if reasons:
                matches.append({'id': record['id'], 'title': record.get('title', ''),
                                'reasons': sorted(set(reasons))})
        if matches:
            matches.sort(key=lambda item: item['id'])
            found.append({'entry': entry['id'], 'title': entry.get('title', ''),
                          'url': entry.get('url', ''), 'records': matches})
    return found


def _request(fetcher, url, headers):
    if fetcher is not None:
        return fetcher(url, headers)
    return fetch(url, headers)


def _collection_report(result, collection):
    name = collection.get('name', result['collection'])
    lines = ['## External knowledge discovery', '',
             f'Source: {name}',
             f'Collection: {result["collection"]}',
             f'URL: {collection.get("url", "")}',
             f'Status: {result["status"]}',
             f'Metadata review: {collection.get("review_status", "pending")}',
             f'Last successful discovery: {result.get("last_success") or "never"}',
             f'Last substantive change: {result.get("last_change") or "never"}',
             f'Last attempt: {result.get("last_attempt") or "never"}', '']
    if result.get('error'):
        lines += [f'Error: {result["error"]}', '']
    lines += [f'Upstream entries: {result.get("upstream_entries", 0)}',
              f'New resources: {len(result.get("new") or [])}',
              f'Changed resources: {len(result.get("changed") or [])}',
              f'Unchanged resources: {result.get("unchanged", 0)}',
              f'Removed upstream: {len(result.get("removed") or [])}',
              f'Potential duplicates: {len(result.get("duplicates") or [])}',
              f'Proposed new OLN records: {result.get("proposed_records", 0)}',
              '']
    if result.get('content_signal'):
        lines += [f'Content signal: {result["content_signal"]}', '']
    if result.get('warnings'):
        lines += ['### Discovery warnings', '']
        lines += [f'- {warning}' for warning in result['warnings'][:50]]
        lines.append('')
    if result.get('new') or result.get('changed') or result.get('removed'):
        lines.append('### Review priorities')
        lines.append('')
        for item in (result.get('new') or [])[:25]:
            lines.append(f'- New upstream entry: {item["title"]} — {item["url"]}')
        for item in (result.get('changed') or [])[:25]:
            fields = ', '.join(item.get('fields') or []) or 'content'
            lines.append(f'- Changed upstream entry ({fields}): {item["title"]} — {item["url"]}')
        for entry_id in (result.get('removed') or [])[:25]:
            lines.append(f'- No longer listed upstream: {entry_id} (existing OLN records were '
                         f'not deleted)')
        lines.append('')
    duplicates = result.get('duplicates') or []
    if duplicates:
        lines += ['### Potential duplicates (review, do not merge automatically)', '']
        for duplicate in duplicates[:25]:
            records = ', '.join(
                f'{item["id"]} ({"; ".join(item["reasons"])})'
                for item in duplicate['records'])
            lines.append(f'- {duplicate["title"]} — {duplicate["url"]} — overlaps {records}')
        lines.append('')
    lines += ['### Limitations', '']
    for limitation in collection.get('limitations') or []:
        lines.append(f'- {limitation}')
    lines += ['- Discovery reads linkable metadata and content hashes only; no transcripts, '
              'recordings or linked PDFs are downloaded.',
              '- A discovery result is a proposal. It does not establish accuracy, relevance, '
              'licensing or consent.',
              '- A failed run does not delete previously published knowledge.']
    return '\n'.join(lines) + '\n'


def discover_one(root, collection, fetcher=None, stamp=None, write=True):
    """Discover one collection. Returns a result dict. Never edits a knowledge record."""
    stamp = stamp or _now()
    cid = collection['id']
    spec = collection.get('discovery') or {}
    adapter = spec.get('adapter')
    previous = load_state(root, cid)
    result = {
        'collection': cid,
        'status': 'not-run',
        'new': [], 'changed': [], 'removed': [], 'unchanged': 0,
        'duplicates': [],
        'upstream_entries': len(previous.get('entries') or {}),
        'warnings': [],
        'last_attempt': previous.get('last_attempt'),
        'last_success': previous.get('last_success'),
        'last_change': previous.get('last_change'),
        'content_signal': previous.get('content_signal'),
        'proposed_records': 0,
    }
    if adapter == 'manual':
        result['status'] = 'manual'
        result['last_attempt'] = stamp
        result['last_success'] = previous.get('last_success')
        if write:
            state = dict(previous, last_attempt=stamp, last_error=None)
            save_state(root, cid, state)
        return result

    def failed(message):
        result['status'] = 'error'
        result['error'] = message
        result['last_attempt'] = stamp
        state = dict(previous, last_attempt=stamp, last_error=message)
        if write:
            save_state(root, cid, state)
            write_report(root, cid, _collection_report(result, collection))
        return result

    data_url = spec.get('data_url')
    if not safe_url(data_url):
        return failed('discovery.data_url is not a safe absolute URL')

    if spec.get('robots_url') and spec.get('respect_robots', True):
        try:
            status, _headers, body = _request(fetcher, spec['robots_url'], {})
            if status == 200:
                agent = str(spec.get('robots_user_agent') or 'oln')
                path = urlsplit(data_url).path or '/'
                if not robots_allows(body.decode('utf-8', 'replace'), path, agent):
                    return failed(f'{data_url} is disallowed by {spec["robots_url"]} for '
                                  f'user agent {agent!r}')
            elif status not in (404, 410):
                return failed(f'robots.txt answered HTTP {status}')
        except Exception as exc:  # noqa: BLE001 - an unavailable robots file is data
            return failed(f'could not check robots.txt: {exc}')

    headers = {}
    if previous.get('etag'):
        headers['If-None-Match'] = previous['etag']
    if previous.get('last_modified'):
        headers['If-Modified-Since'] = previous['last_modified']
    try:
        status, response_headers, body = _request(fetcher, data_url, headers)
    except Exception as exc:  # noqa: BLE001 - an unavailable source must not crash
        return failed(f'could not fetch {data_url}: {exc}')

    result['last_attempt'] = stamp
    if status == 304:
        result['status'] = 'not-modified'
        result['last_success'] = stamp
        state = dict(previous, last_attempt=stamp, last_success=stamp, last_error=None)
        result['content_signal'] = header(response_headers, 'content-signal') or \
            previous.get('content_signal')
        state['content_signal'] = result['content_signal']
        # Not modified upstream still means the stored entry index can be compared with the
        # records OLN has added since the last discovery.
        stored = previous.get('entries') or {}
        result['unchanged'] = len(stored)
        result['upstream_entries'] = len(stored)
        records = [record for _path, record, error in iter_records(root)
                   if error is None and isinstance(record, dict)]
        result['duplicates'] = duplicate_candidates(list(stored.values()), records)
        if write:
            save_state(root, cid, state)
            write_report(root, cid, _collection_report(result, collection))
        return result
    if status != 200:
        return failed(f'{data_url} answered HTTP {status}')

    try:
        entries, warnings = _entries_from_text(body.decode('utf-8'), spec)
    except (UnicodeDecodeError, ValueError) as exc:
        return failed(f'could not read {data_url}: {exc}')
    if not entries:
        return failed('the discovery document contained no usable entries; '
                      'existing knowledge was left unchanged')
    result['warnings'] = warnings
    result['content_signal'] = header(response_headers, 'content-signal') or \
        previous.get('content_signal')

    previous_entries = previous.get('entries') or {}
    new_ids = sorted(set(entries) - set(previous_entries))
    removed_ids = sorted(set(previous_entries) - set(entries))
    changed = []
    unchanged = 0
    for entry_id in sorted(set(entries) & set(previous_entries)):
        old, new = previous_entries[entry_id], entries[entry_id]
        if old.get('content_hash') == new.get('content_hash'):
            unchanged += 1
            continue
        old_hashes = old.get('field_hashes') or {}
        new_hashes = new.get('field_hashes') or {}
        fields = sorted(key for key in set(old_hashes) | set(new_hashes)
                        if old_hashes.get(key) != new_hashes.get(key))
        changed.append({'id': entry_id, 'title': new['title'], 'url': new['url'],
                        'fields': fields})
    result['new'] = [{'id': entry_id, 'title': entries[entry_id]['title'],
                      'url': entries[entry_id]['url']} for entry_id in new_ids]
    result['changed'] = changed
    result['removed'] = removed_ids
    result['unchanged'] = unchanged
    result['upstream_entries'] = len(entries)

    records = [record for _path, record, error in iter_records(root)
               if error is None and isinstance(record, dict)]
    duplicates = duplicate_candidates(list(entries.values()), records)
    result['duplicates'] = duplicates
    duplicate_ids = {item['entry'] for item in duplicates}
    result['proposed_records'] = len([entry_id for entry_id in new_ids
                                      if entry_id not in duplicate_ids])

    substantive = bool(new_ids or changed or removed_ids)
    state = {
        'schema_version': 1,
        'collection': cid,
        'last_attempt': stamp,
        'last_success': stamp,
        'last_change': stamp if substantive else previous.get('last_change'),
        'last_error': None,
        'etag': header(response_headers, 'etag') or previous.get('etag'),
        'last_modified': header(response_headers, 'last-modified') or
        previous.get('last_modified'),
        'content_sha256': hashlib.sha256(body).hexdigest(),
        'bytes': len(body),
        'content_signal': result['content_signal'],
        'entries': entries,
    }
    result['last_success'] = stamp
    result['last_change'] = state['last_change']
    result['status'] = 'success'
    if write:
        save_state(root, cid, state)
        write_report(root, cid, _collection_report(result, collection))
    return result


def report_text(result, collection):
    return _collection_report(result, collection)


def write_report(root, collection_id, text):
    path = report_path(root, collection_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')
    return path


def discover(root, collection_ids=None, fetcher=None, stamp=None, write=True):
    collections = load_registry(root)
    errors = validate_collections(collections)
    if errors:
        raise ValueError('; '.join(errors))
    if collection_ids:
        wanted = set(collection_ids)
        collections = [entry for entry in collections if entry.get('id') in wanted]
    collections = [entry for entry in collections
                   if entry.get('enabled', True)
                   and (entry.get('discovery') or {}).get('enabled', True)]
    results = []
    for collection in collections:
        try:
            results.append(discover_one(root, collection, fetcher=fetcher, stamp=stamp,
                                        write=write))
        except Exception as exc:  # noqa: BLE001 - one broken collection is not all of them
            results.append({'collection': collection.get('id'), 'status': 'error',
                            'error': str(exc), 'new': [], 'changed': [], 'removed': [],
                            'duplicates': [], 'unchanged': 0, 'warnings': [],
                            'upstream_entries': 0, 'proposed_records': 0})
    return results


def needs_review(results):
    for result in results:
        if result.get('status') == 'error':
            return True
        if result.get('new') or result.get('changed') or result.get('removed'):
            return True
    return False


def metadata(collection, state):
    """Public metadata for one collection, with freshness from discovery state only."""
    return {
        'id': collection.get('id'),
        'name': collection.get('name'),
        'type': collection.get('type'),
        'url': collection.get('url'),
        'publisher': collection.get('publisher'),
        'description': collection.get('description'),
        'topics': collection.get('topics', []),
        'languages': collection.get('languages', []),
        'events': collection.get('events', []),
        'access': collection.get('access', {}),
        'reuse': collection.get('reuse', {}),
        'refresh': collection.get('refresh', {}),
        'limitations': collection.get('limitations', []),
        'review_status': collection.get('review_status', 'pending'),
        'verified_at': collection.get('verified_at'),
        'verification_note': collection.get('verification_note'),
        'discovery': {
            key: collection.get('discovery', {}).get(key)
            for key in ('adapter', 'data_url', 'robots_url')
            if collection.get('discovery', {}).get(key)
        },
        'freshness': {
            'last_attempt': state.get('last_attempt'),
            'last_success': state.get('last_success'),
            'last_change': state.get('last_change'),
            'last_error': state.get('last_error'),
        },
        'coverage': {
            'upstream_entries': len(state.get('entries') or {}),
            'upstream_entries_observed_at': state.get('last_success'),
            'discovery_chars': state.get('bytes'),
        },
    }


def published_payload(root, rows, cfg, entries=None):
    """The site/MCP payload: collection metadata, freshness and member record ids."""
    entries = entries if entries is not None else load_registry(root)
    base = (cfg.get('base_url') or '').rstrip('/')
    items = []
    for collection in sorted(entries, key=lambda item: item.get('id', '')):
        if not isinstance(collection, dict) or not collection.get('id'):
            continue
        state = load_state(root, collection['id'])
        item = metadata(collection, state)
        member_ids = sorted(record['id'] for record in rows
                            if collection['id'] in record_collections(record, entries))
        item['records'] = member_ids
        item['record_count'] = len(member_ids)
        item['page'] = (f'{base}/collections/{collection["id"]}.html' if base
                        else f'collections/{collection["id"]}.html')
        items.append(item)
    return {'schema_version': 1, 'collections': items,
            'note': ('External collections are independently maintained. OLN links to them and '
                     'indexes limited metadata; it does not mirror their content.')}
