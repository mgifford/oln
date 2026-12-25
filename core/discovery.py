"""Machine-readable discovery artifacts and structured data.

Everything here is derived from one source: ``config/node.json``, the public record rows,
the shared MCP contract and ``VERSION``.  Nothing is hand-maintained twice, so a node can
change its endpoint or name without editing several JSON files.

The MCP Registry ``server.json`` and the experimental MCP Server Card follow their published
schemas.  ``discovery.json`` is an OLN project convention, not a standard; it says so.
"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from .model import slug

SERVER_SCHEMA = 'https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json'
SERVER_CARD_SCHEMA = 'https://static.modelcontextprotocol.io/schemas/v1/server-card.schema.json'
PROJECT_SCHEMA_VERSION = 1

LICENCE_URLS = {
    'CC-BY-SA-4.0': 'https://creativecommons.org/licenses/by-sa/4.0/',
    'CC-BY-4.0': 'https://creativecommons.org/licenses/by/4.0/',
    'CC-BY-ND-4.0': 'https://creativecommons.org/licenses/by-nd/4.0/',
    'CC0-1.0': 'https://creativecommons.org/publicdomain/zero/1.0/',
    'AGPL-3.0-only': 'https://www.gnu.org/licenses/agpl-3.0.html',
    'AGPL-3.0-or-later': 'https://www.gnu.org/licenses/agpl-3.0.html',
    'MIT': 'https://opensource.org/license/mit',
    'Apache-2.0': 'https://www.apache.org/licenses/LICENSE-2.0',
}


def site_url(cfg, path=''):
    """Absolute URL for a path in this node, keeping the configured base path."""
    base = (cfg.get('base_url') or '').rstrip('/')
    path = (path or '').lstrip('/')
    if not base:
        return path
    return f'{base}/{path}' if path else base + '/'


def record_path(record_id):
    return f'records/{record_id}/'


def record_url(cfg, record_id):
    return site_url(cfg, record_path(record_id))


def record_json_url(cfg, record_id):
    return record_url(cfg, record_id) + 'index.json'


def record_markdown_url(cfg, record_id):
    return record_url(cfg, record_id) + 'index.md'


def topic_url(cfg, topic_id):
    return site_url(cfg, f'topics/{topic_id}.html')


def api_url(cfg):
    return site_url(cfg, 'api/')


def maintainer(cfg):
    value = cfg.get('maintainer')
    if isinstance(value, str) and value.strip():
        return {'@type': 'Person', 'name': value.strip()}
    if isinstance(value, dict) and value.get('name'):
        person = {'@type': 'Person', 'name': str(value['name'])}
        if value.get('url'):
            person['url'] = str(value['url'])
        return person
    return {'@type': 'Organization', 'name': cfg.get('name', '')}


def publisher(cfg):
    result = {'@type': 'Organization', 'name': cfg.get('name', '')}
    url = site_url(cfg)
    if url:
        result['url'] = url
    return result


def licence_url(cfg, key='content_licence'):
    explicit = cfg.get(key + '_url')
    if explicit:
        return explicit
    return LICENCE_URLS.get(cfg.get(key, ''))


def _clean(value):
    return ' '.join(str(value or '').split())


def _iso_date(record):
    for key in ('updated_at', 'captured_at'):
        value = record.get(key)
        if isinstance(value, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
            return value
    return None


def _topic_terms(record, topics):
    terms = []
    for topic in record.get('topics') or []:
        topic_id = slug(topic)
        entry = {'@type': 'DefinedTerm', 'termCode': topic_id,
                 'name': topics.get(topic_id, str(topic))}
        terms.append(entry)
    return terms


def record_jsonld(cfg, record, topics=None, related_titles=None):
    """Article + BreadcrumbList for one record page."""
    topics = topics or {}
    url = record_url(cfg, record['id'])
    article = {
        '@type': 'Article',
        '@id': url + '#article',
        'url': url,
        'mainEntityOfPage': url,
        'headline': _clean(record.get('title')),
        'name': _clean(record.get('title')),
        'description': _clean(record.get('summary')),
        'identifier': record['id'],
        'inLanguage': cfg.get('language', 'en'),
        'author': maintainer(cfg),
        'publisher': publisher(cfg),
        'isPartOf': {'@id': site_url(cfg) + '#website'},
        'creativeWorkStatus': record.get('review_status', ''),
        'additionalProperty': [
            {'@type': 'PropertyValue', 'name': 'review_status',
             'value': record.get('review_status', '')},
            {'@type': 'PropertyValue', 'name': 'verification',
             'value': record.get('verification', 'unverified')},
        ],
    }
    if _iso_date(record):
        article['datePublished'] = record.get('captured_at') or _iso_date(record)
        article['dateModified'] = _iso_date(record)
    licence = licence_url(cfg)
    if licence:
        article['license'] = licence
    terms = _topic_terms(record, topics)
    if terms:
        article['about'] = terms
    sources = []
    for source in record.get('sources') or []:
        if not isinstance(source, dict) or not source.get('url'):
            continue
        item = {'@type': 'CreativeWork', 'url': source['url']}
        if source.get('title'):
            item['name'] = source['title']
        sources.append(item)
    if sources:
        article['citation'] = sources
    related = []
    for other in (record.get('related') or [])[:25]:
        if isinstance(other, str):
            item = {'@type': 'WebPage', 'url': record_url(cfg, other)}
            if related_titles and related_titles.get(other):
                item['name'] = related_titles[other]
            related.append(item)
    if related:
        article['mentions'] = related
    breadcrumb = breadcrumb_jsonld([
        ('Home', site_url(cfg)),
        ('Records', site_url(cfg, 'records/')),
        (record.get('title', record['id']), url),
    ])
    return {'@context': 'https://schema.org', '@graph': [article, breadcrumb]}


def breadcrumb_jsonld(items):
    return {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': index, 'name': name, 'item': url}
            for index, (name, url) in enumerate(items, 1)
        ],
    }


def collection_jsonld(cfg, url, name, description, items, topics=None):
    """CollectionPage + ItemList for an index page."""
    page = {
        '@type': 'CollectionPage',
        '@id': url + '#collection',
        'url': url,
        'name': name,
        'description': _clean(description),
        'inLanguage': cfg.get('language', 'en'),
        'isPartOf': {'@id': site_url(cfg) + '#website'},
        'mainEntity': {
            '@type': 'ItemList',
            'numberOfItems': len(items),
            'itemListElement': [
                {'@type': 'ListItem', 'position': index, 'url': item[0], 'name': item[1]}
                for index, item in enumerate(items, 1)
            ],
        },
    }
    licence = licence_url(cfg)
    if licence:
        page['license'] = licence
    if topics:
        page['about'] = [{'@type': 'DefinedTerm', 'termCode': key, 'name': value}
                         for key, value in topics]
    return {'@context': 'https://schema.org', '@graph': [page]}


def website_jsonld(cfg, rows):
    base = site_url(cfg)
    library = site_url(cfg, 'records/')
    graph = [{
        '@type': 'WebSite',
        '@id': base + '#website',
        'url': base,
        'name': cfg.get('name', ''),
        'description': _clean(cfg.get('description')),
        'inLanguage': cfg.get('language', 'en'),
        'publisher': maintainer(cfg),
    }, {
        '@type': 'CollectionPage',
        '@id': library + '#collection',
        'url': library,
        'name': cfg.get('name', '') + ' knowledge records',
        'description': _clean(cfg.get('description')),
        'inLanguage': cfg.get('language', 'en'),
        'isPartOf': {'@id': base + '#website'},
        'mainEntity': {
            '@type': 'ItemList',
            'numberOfItems': len(rows),
            'itemListElement': [
                {'@type': 'ListItem', 'position': index, 'url': record_url(cfg, row['id']),
                 'name': row.get('title', row['id'])}
                for index, row in enumerate(rows, 1)
            ],
        },
    }]
    return {'@context': 'https://schema.org', '@graph': graph}


def dataset_jsonld(cfg, name, description, url, encoding='application/json'):
    item = {
        '@type': 'Dataset',
        'name': name,
        'description': _clean(description),
        'url': url,
        'isPartOf': {'@id': site_url(cfg) + '#website'},
        'distribution': [{
            '@type': 'DataDownload',
            'contentUrl': url,
            'encodingFormat': encoding,
        }],
    }
    licence = licence_url(cfg)
    if licence:
        item['license'] = licence
    return item


def api_jsonld(cfg, tools):
    url = api_url(cfg)
    web_api = {
        '@type': 'WebAPI',
        '@id': url + '#api',
        'url': url,
        'name': cfg.get('name', '') + ' read-only MCP API',
        'description': ('Read-only Model Context Protocol access to approved public records, '
                        'sources and relationships.'),
        'documentation': url,
        'provider': publisher(cfg),
        'inLanguage': cfg.get('language', 'en'),
        'isPartOf': {'@id': site_url(cfg) + '#website'},
    }
    graph = [web_api, breadcrumb_jsonld([
        ('Home', site_url(cfg)),
        ('API and AI access', url),
    ])]
    graph.append(dataset_jsonld(
        cfg, cfg.get('name', '') + ' records', 'Approved public knowledge records as JSON.',
        site_url(cfg, 'resources.json')))
    graph.append(dataset_jsonld(
        cfg, cfg.get('name', '') + ' sources', 'The source catalogue as JSON.',
        site_url(cfg, 'sources.json')))
    return {'@context': 'https://schema.org', '@graph': graph}


def _server_name(cfg):
    value = (cfg.get('discovery') or {}).get('server_name')
    if isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9.-]+/[A-Za-z0-9._-]+', value):
        return value
    return None


def server_json(cfg, version):
    """Official MCP Registry manifest, or None when this node has no declared name."""
    name = _server_name(cfg)
    endpoint = cfg.get('mcp_endpoint')
    if not name or not endpoint:
        return None
    manifest = {
        '$schema': SERVER_SCHEMA,
        'name': name,
        'description': _clean(cfg.get('mcp_description') or cfg.get('description')),
        'title': cfg.get('name', ''),
        'websiteUrl': site_url(cfg),
        'version': version,
        'remotes': [{'type': 'streamable-http', 'url': endpoint}],
    }
    repository = cfg.get('repository')
    if repository:
        manifest['repository'] = {'url': repository, 'source': 'github'}
    return manifest


def server_card(cfg, version):
    """Experimental MCP Server Card, or None when the node has no declared name."""
    name = _server_name(cfg)
    endpoint = cfg.get('mcp_endpoint')
    if not name or not endpoint:
        return None
    card = {
        '$schema': SERVER_CARD_SCHEMA,
        'name': name,
        'version': version,
        'title': cfg.get('name', ''),
        'description': _clean(cfg.get('mcp_description') or cfg.get('description')),
        'websiteUrl': site_url(cfg),
        'remotes': [{
            'type': 'streamable-http',
            'url': endpoint,
            'supportedProtocolVersions': list(
                (cfg.get('discovery') or {}).get('protocol_versions') or ['2024-11-05']),
        }],
    }
    repository = cfg.get('repository')
    if repository:
        card['repository'] = {'url': repository, 'source': 'github'}
    return card


DEPLOYED_TOOLS = 'config/mcp-deployed-tools.json'
CLIENT_NAME = 'oln'


def deployed_tools(root, cfg):
    """Tools the deployed server listed for tools/list, as committed in DEPLOYED_TOOLS.

    None when there is no snapshot, or when it was taken from another endpoint, so a fork
    never advertises this node's tools as its own.
    """
    path = Path(root) / DEPLOYED_TOOLS
    if not cfg.get('mcp_endpoint') or not path.is_file():
        return None
    snapshot = json.loads(path.read_text(encoding='utf-8'))
    if snapshot.get('endpoint') != cfg['mcp_endpoint'] or not snapshot.get('tools'):
        return None
    return snapshot


def well_known_mcp(cfg, deployed):
    """/.well-known/mcp.json in the field names and nesting of Cloudflare's published example
    (community.cloudflare.com/.well-known/mcp.json, read 2026-12-05).

    That file is one site's convention, not a specification; server-card.json is the
    standard-shaped document. serverInfo, capabilities, tools and authentication are what the
    deployed server returned when probed, so nothing is written without a snapshot of this
    endpoint. The example describes a stdio server; an HTTP endpoint goes in `transport.url`.
    """
    if not deployed:
        return None
    server = deployed.get('server') or {}
    offered = set(server.get('capabilities') or [])
    result = {
        'name': (cfg.get('discovery') or {}).get('well_known_name') or server.get('name', ''),
        'serverInfo': {'name': server.get('name', ''), 'version': server.get('version', '')},
        'description': _clean(cfg.get('mcp_description') or cfg.get('description')),
        'url': site_url(cfg),
        'transport': {'type': 'streamable-http', 'url': cfg['mcp_endpoint']},
        'capabilities': {kind: kind in offered for kind in ('tools', 'resources', 'prompts')},
        'tools': [{'name': tool['name'], 'description': tool['description']}
                  for tool in deployed['tools']],
    }
    if server.get('authentication_challenge') is False:
        result['authentication'] = {
            'type': 'none',
            'description': 'No authentication. The server is read-only and has no write tools.'}
    return result


def install_lines(cfg):
    """Copy-paste client setup: a Claude Code command and a minimal mcpServers entry."""
    endpoint = cfg.get('mcp_endpoint')
    if not endpoint:
        return []
    return [f'claude mcp add --transport http {CLIENT_NAME} {endpoint}',
            json.dumps({'mcpServers': {CLIENT_NAME: {'url': endpoint}}}, separators=(',', ':'))]


def discovery_manifest(cfg, rows, sources, snapshot, tools, version):
    """OLN project convention, not an accepted standard. Links every public surface."""
    endpoint = cfg.get('mcp_endpoint')
    result = {
        'schema_version': PROJECT_SCHEMA_VERSION,
        '_note': ('OLN project-specific discovery manifest. It is not an MCP standard; '
                  'server.json and server-card.json are the standard-shaped documents.'),
        'node': {'id': cfg.get('id'), 'name': cfg.get('name'),
                 'description': cfg.get('description'),
                 'url': site_url(cfg), 'repository': cfg.get('repository')},
        'snapshot': snapshot,
        'website': {
            'home': site_url(cfg),
            'records': site_url(cfg, 'records/'),
            'topics': site_url(cfg, 'topics/'),
            'sources': site_url(cfg, 'sources.html'),
            'collections': site_url(cfg, 'collections/'),
            'api': api_url(cfg),
            'llms': site_url(cfg, 'llms.txt'),
            'sitemap': site_url(cfg, 'sitemap.xml'),
        },
        'data': {
            'records': site_url(cfg, 'resources.json'),
            'record_index': site_url(cfg, 'records/index.json'),
            'sources': site_url(cfg, 'sources.json'),
            'topics': site_url(cfg, 'topics.json'),
            'changes': site_url(cfg, 'changes.json'),
            'graph': site_url(cfg, 'graph/manifest.json'),
            'federation': site_url(cfg, 'federation.json'),
            'collections': site_url(cfg, 'collections.json'),
        },
        'counts': {'records': len(rows), 'sources': len(sources)},
        'software_version': version,
    }
    if cfg.get('crawlers'):
        result['crawler_policy'] = cfg['crawlers']
    if endpoint:
        result['mcp'] = {
            'endpoint': endpoint,
            'transport': 'streamable-http',
            'authentication': 'none',
            'read_only': True,
            'documentation': api_url(cfg),
            'server_json': site_url(cfg, 'server.json'),
            'server_card': site_url(cfg, 'server-card.json'),
            'protocol_versions': list(
                (cfg.get('discovery') or {}).get('protocol_versions') or ['2024-11-05']),
            'tools': [tool.get('name') for tool in tools],
        }
    return result


def mcp_client_config(cfg):
    endpoint = cfg.get('mcp_endpoint')
    if not endpoint:
        return None
    return {'mcpServers': {cfg.get('id', 'oln'): {'type': 'http', 'url': endpoint}}}


def records_index(rows, cfg):
    keys = ('id', 'title', 'type', 'summary', 'topics', 'verification',
            'review_status', 'needs_review', 'learning_kinds', 'ai_processing',
            'redistribution', 'origin', 'captured_at', 'updated_at')
    index = []
    for row in sorted(rows, key=lambda item: (item.get('title') or '').lower()):
        entry = {key: row[key] for key in keys if key in row}
        entry['url'] = record_url(cfg, row['id'])
        entry['json'] = record_json_url(cfg, row['id'])
        entry['markdown'] = record_markdown_url(cfg, row['id'])
        index.append(entry)
    return {'schema_version': 1, 'count': len(index), 'records': index}


def topics_json(cfg, topics):
    """topics is an iterable of (id, label, description, count)."""
    items = []
    for topic_id, label, description, count in topics:
        items.append({'id': topic_id, 'label': label, 'description': description,
                      'records': count, 'url': topic_url(cfg, topic_id)})
    return {'schema_version': 1, 'topics': sorted(items, key=lambda item: item['label'].lower())}


def changes_json(cfg, rows, limit=None):
    ordered = sorted(rows, key=lambda item: (_iso_date(item) or '', item['id']), reverse=True)
    if limit:
        ordered = ordered[:limit]
    entries = [{
        'id': row['id'],
        'title': row.get('title', ''),
        'type': row.get('type', ''),
        'review_status': row.get('review_status', ''),
        'verification': row.get('verification', 'unverified'),
        'captured_at': row.get('captured_at'),
        'updated_at': _iso_date(row),
        'url': record_url(cfg, row['id']),
    } for row in ordered]
    for entry, row in zip(entries, ordered):
        if row.get('needs_review') is True:
            entry['needs_review'] = True
        if row.get('learning_kinds'):
            entry['learning_kinds'] = row['learning_kinds']
    return {'schema_version': 1, 'count': len(entries), 'records': entries}


def snapshot_json(cfg, rows, sources, resources_sha256, graph_fingerprint, version):
    snapshot_id = f'{resources_sha256[:12]}.{graph_fingerprint[:12]}'
    return {
        'schema_version': 1,
        'id': snapshot_id,
        'node': cfg.get('id'),
        'record_count': len(rows),
        'source_count': len(sources),
        'resources_sha256': resources_sha256,
        'graph_fingerprint': graph_fingerprint,
        'software_version': version,
        'mcp_endpoint': cfg.get('mcp_endpoint'),
        'files': {
            'records': 'resources.json',
            'record_index': 'records/index.json',
            'sources': 'sources.json',
            'topics': 'topics.json',
            'changes': 'changes.json',
            'graph': 'graph/manifest.json',
            'federation': 'federation.json',
        },
    }


def sitemap_xml(entries):
    """entries: iterable of (loc, lastmod) or dicts with loc/lastmod."""
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for entry in entries:
        if isinstance(entry, dict):
            loc, lastmod = entry.get('loc'), entry.get('lastmod')
        else:
            loc, lastmod = entry
        if not loc:
            continue
        lines.append('  <url>')
        lines.append(f'    <loc>{xml_escape(loc)}</loc>')
        if lastmod:
            lines.append(f'    <lastmod>{xml_escape(str(lastmod))}</lastmod>')
        lines.append('  </url>')
    lines.append('</urlset>')
    return '\n'.join(lines) + '\n'


def write_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
