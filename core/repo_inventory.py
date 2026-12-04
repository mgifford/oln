"""On-demand inventory of the public repositories of a GitHub organisation.

A community such as GovStack keeps its specifications, tooling and governance in dozens of
repositories. A hand-kept list goes stale; this module asks GitHub for the list and records it
as a reviewed report, the way `skill-inventory` records what a skill collection publishes.

What the report is:

- a catalogue of what exists, with GitHub's own metadata (description, default branch, SPDX
  licence identifier, archived and fork flags, last push);
- a filing `kind` from the node's own naming rules in `config/inventories.json`, which is a
  convenience for readers and never an upstream classification;
- an `activity` band from the last push date, which says nothing about maturity, quality or
  authority. A busy repository can hold a draft; a quiet one can hold the current release.

What it is not: a record, a claim, or a recommendation. Nothing is cloned or executed, and the
build never runs this. Contributors are deliberately not collected: names are personal data
and a count would be read as a quality signal it is not.

Change detection is deterministic. The report carries a fingerprint of the repository list; an
unchanged list leaves the file untouched. With the organisation endpoint, the stored ETag is
sent as `If-None-Match`, so an unchanged first page costs GitHub nothing.
"""
import hashlib, json, os, re
from datetime import date
from pathlib import Path

from .sources import fetch

SCHEMA_VERSION = 1
CONFIG_PATH = 'config/inventories.json'
DEFAULT_OUT = 'reports/repositories'
PER_PAGE = 100
MAX_PAGES = 10          # GitHub search stops at 1,000 results; an org listing this large is rare
RECENT_DAYS = 180
QUIET_DAYS = 730
METHODS = ('org', 'search')

LIMITATIONS = {
    'org': 'Listed from the organisation endpoint, which includes forks, archived and template '
           'repositories visible without special access.',
    'search': 'Listed from the repository search endpoint with fork:true. Search can omit '
              'repositories GitHub has not indexed, such as empty ones; compare the count with '
              'the organisation page when completeness matters.',
    'file': 'Read from a saved API response, not fetched; the retrieval date is the date given.',
}
ACTIVITY_NOTE = (f'activity is from the last push: recent within {RECENT_DAYS} days, quiet within '
                 f'{QUIET_DAYS} days, dormant after that; archived and fork override it. It is '
                 'not a maturity, quality or authority signal.')
KIND_NOTE = ('kind comes from this node\'s naming rules in config/inventories.json, not from '
             'the publisher.')


def load_config(root):
    path = Path(root) / CONFIG_PATH
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding='utf-8'))
    return data if isinstance(data, list) else []


def validate_config(entries):
    errors, seen = [], set()
    for index, entry in enumerate(entries, 1):
        label = entry.get('id') or f'entry {index}'
        if not re.match(r'^[a-z0-9][a-z0-9-]*$', entry.get('id', '')):
            errors.append(f'{label}: id must be lowercase letters, digits and hyphens')
        if entry.get('id') in seen:
            errors.append(f'{label}: duplicate id')
        seen.add(entry.get('id'))
        if not entry.get('org'):
            errors.append(f'{label}: missing org')
        for rule in entry.get('kinds', []):
            try:
                re.compile(rule.get('match', ''))
            except re.error as error:
                errors.append(f'{label}: bad kind pattern {rule.get("match")!r}: {error}')
            if not rule.get('kind'):
                errors.append(f'{label}: a kind rule has no kind')
    return errors


def _headers(etag=''):
    headers = {'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN', '')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    if etag:
        headers['If-None-Match'] = etag
    return headers


def list_url(org, method, page):
    if method == 'search':
        return (f'https://api.github.com/search/repositories?q=org:{org}+fork:true'
                f'&per_page={PER_PAGE}&page={page}')
    return f'https://api.github.com/orgs/{org}/repos?type=all&per_page={PER_PAGE}&page={page}'


def fetch_repositories(org, method='org', fetcher=fetch, etag=''):
    """Return (raw items, etag, complete, unchanged). Raises ValueError on an HTTP failure."""
    if method not in METHODS:
        raise ValueError(f'unknown method {method!r}')
    items, first_etag, complete, total = [], '', True, None
    for page in range(1, MAX_PAGES + 1):
        try:
            status, headers, body = fetcher(list_url(org, method, page),
                                            _headers(etag if page == 1 else ''),
                                            limit=8 * 1024 * 1024)
        except Exception as error:  # urllib raises for 304 and every 4xx/5xx
            code = getattr(error, 'code', None)
            if code is None:
                raise
            status, headers, body = code, dict(getattr(error, 'headers', {}) or {}), b''
        if page == 1:
            if status == 304:
                return [], etag, True, True
            first_etag = (headers.get('ETag') or headers.get('etag') or '').strip()
        if status != 200:
            raise ValueError(f'{org}: GitHub answered {status} for page {page}')
        data = json.loads(body.decode('utf-8'))
        batch = data.get('items', []) if method == 'search' else data
        if method == 'search':
            total = data.get('total_count')
            if data.get('incomplete_results'):
                complete = False
        items.extend(batch)
        if len(batch) < PER_PAGE:
            break
    else:
        complete = False
    if total is not None and total != len(items):
        complete = False
    return items, first_etag, complete, False


def items_from_file(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if isinstance(data, dict):
        return data.get('items', [])
    return data


def _days(since, as_of):
    try:
        return (date.fromisoformat(as_of) - date.fromisoformat(since[:10])).days
    except (TypeError, ValueError):
        return None


def activity(entry, as_of):
    if entry.get('archived'):
        return 'archived'
    if entry.get('fork'):
        return 'fork'
    days = _days(entry.get('pushed_at') or '', as_of)
    if days is None:
        return 'unknown'
    if days <= RECENT_DAYS:
        return 'recent'
    if days <= QUIET_DAYS:
        return 'quiet'
    return 'dormant'


def kind_for(name, rules):
    for rule in rules:
        if re.search(rule['match'], name):
            return rule['kind']
    return 'other'


def normalise(raw, as_of, rules=()):
    licence = (raw.get('license') or {}).get('spdx_id') if raw.get('license') else None
    entry = {
        'name': raw.get('name', ''),
        'url': raw.get('html_url', ''),
        'description': (raw.get('description') or '').strip(),
        'default_branch': raw.get('default_branch', ''),
        'licence': licence,
        'archived': bool(raw.get('archived')),
        'fork': bool(raw.get('fork')),
        'template': bool(raw.get('is_template')),
        'created_at': (raw.get('created_at') or '')[:10],
        'pushed_at': (raw.get('pushed_at') or '')[:10],
        'homepage': (raw.get('homepage') or '').strip(),
        'topics': sorted(raw.get('topics') or []),
        'language': raw.get('language') or '',
        'open_issues_and_pull_requests': raw.get('open_issues_count', 0),
    }
    entry['activity'] = activity({**entry, 'pushed_at': raw.get('pushed_at') or ''}, as_of)
    entry['kind'] = kind_for(entry['name'], rules)
    return entry


def fingerprint(repositories):
    """Hash of what identifies a change worth reviewing; independent of the retrieval date."""
    keys = ('name', 'url', 'description', 'default_branch', 'licence', 'archived', 'fork',
            'pushed_at', 'homepage', 'topics')
    canonical = json.dumps([{k: r.get(k) for k in keys} for r in repositories],
                           sort_keys=True, ensure_ascii=False)
    return 'sha256:' + hashlib.sha256(canonical.encode('utf-8')).hexdigest()


def _count(values):
    counts = {}
    for value in values:
        key = value if value is not None else 'none detected'
        counts[key] = counts.get(key, 0) + 1
    return dict(sorted(counts.items()))


def changes(previous, current):
    """What differs between two repository lists, by name."""
    before = {r['name']: r for r in (previous or [])}
    after = {r['name']: r for r in current}
    result = {
        'added': sorted(set(after) - set(before)),
        'removed': sorted(set(before) - set(after)),
        'newly_archived': sorted(n for n in after if n in before
                                 and after[n]['archived'] and not before[n]['archived']),
        'pushed': sorted(n for n in after if n in before
                         and after[n]['pushed_at'] != before[n]['pushed_at']),
        'licence_changed': sorted(n for n in after if n in before
                                  and after[n]['licence'] != before[n]['licence']),
        'description_changed': sorted(n for n in after if n in before
                                      and after[n]['description'] != before[n]['description']),
    }
    return result


def build_report(config, items, method, as_of, etag='', complete=True, previous=None):
    rules = config.get('kinds', [])
    repositories = sorted((normalise(item, as_of, rules) for item in items),
                          key=lambda r: r['name'].lower())
    report = {
        'schema_version': SCHEMA_VERSION,
        'kind': 'repository-inventory',
        'id': config['id'],
        'org': config['org'],
        'label': config.get('label', config['org']),
        'retrieved_at': as_of,
        'method': method,
        'complete': bool(complete),
        'etag': etag if method == 'org' else '',
        'fingerprint': fingerprint(repositories),
        'notes': [LIMITATIONS[method], ACTIVITY_NOTE, KIND_NOTE]
                 + ([config['note']] if config.get('note') else []),
        'counts': {
            'repositories': len(repositories),
            'archived': sum(r['archived'] for r in repositories),
            'forks': sum(r['fork'] for r in repositories),
            'by_activity': _count(r['activity'] for r in repositories),
            'by_kind': _count(r['kind'] for r in repositories),
            'by_licence': _count(r['licence'] for r in repositories),
        },
        'repositories': repositories,
    }
    if previous:
        report['changes'] = {'since': previous.get('retrieved_at', ''),
                             **changes(previous.get('repositories'), repositories)}
    return report


def write_inventory(root, inventory_id='', method='org', input_path='', as_of='',
                    out_dir=None, fetcher=fetch, dry_run=False):
    """Write one report per configured organisation. Returns a list of (id, path, status)."""
    root = Path(root)
    as_of = as_of or date.today().isoformat()
    configs = load_config(root)
    errors = validate_config(configs)
    if errors:
        raise ValueError('; '.join(errors))
    selected = [c for c in configs if not inventory_id or c['id'] == inventory_id]
    if inventory_id and not selected:
        raise ValueError(f'{inventory_id}: not in {CONFIG_PATH}')
    if input_path and len(selected) != 1:
        raise ValueError('--input needs exactly one inventory; pass --id')
    directory = Path(out_dir) if out_dir else root / DEFAULT_OUT
    results = []
    for config in selected:
        target = directory / f'{config["id"]}.json'
        previous = None
        if target.exists():
            previous = json.loads(target.read_text(encoding='utf-8'))
        if input_path:
            items, etag, complete, unchanged = items_from_file(input_path), '', True, False
            used = 'file'
        else:
            known = previous.get('etag', '') if previous and method == 'org' else ''
            items, etag, complete, unchanged = fetch_repositories(config['org'], method,
                                                                  fetcher, known)
            used = method
        if unchanged:
            results.append((config['id'], target, 'unchanged (304)'))
            continue
        report = build_report(config, items, used, as_of, etag, complete, previous)
        if previous and previous.get('fingerprint') == report['fingerprint']:
            results.append((config['id'], target, 'unchanged (fingerprint)'))
            continue
        if not dry_run:
            directory.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                              encoding='utf-8')
        results.append((config['id'], target, summary(report)))
    return results


def summary(report):
    counts = report['counts']
    text = (f'{counts["repositories"]} repositories ({counts["archived"]} archived, '
            f'{counts["forks"]} forks); activity '
            + ', '.join(f'{k} {v}' for k, v in counts['by_activity'].items()))
    if not report['complete']:
        text += '; the listing may be incomplete'
    change = report.get('changes')
    if change:
        text += (f'; since {change["since"]}: {len(change["added"])} added, '
                 f'{len(change["removed"])} removed, {len(change["newly_archived"])} archived, '
                 f'{len(change["pushed"])} pushed')
    return text
