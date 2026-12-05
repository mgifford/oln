"""Discovery, record pages, structured data and citable MCP results.

These are the guarantees a person or an agent needs in order to find, read and cite one
record without loading the whole homepage.
"""
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from core import mcp_server
from core.build import build
from tests.support import node, record

SITEMAP = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
JSONLD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def configure(root):
    path = root / 'config/node.json'
    cfg = json.loads(path.read_text(encoding='utf-8'))
    cfg.update({
        'about': 'A test node for discovery.',
        'maintainer': {'name': 'Test Maintainer', 'url': 'https://example.org/people/test'},
        'mcp_endpoint': 'https://mcp.example.org/mcp',
        'mcp_description': 'Read-only MCP access to the test node.',
        'content_licence_url': 'https://creativecommons.org/licenses/by-sa/4.0/',
        'discovery': {'server_name': 'io.github.example/oln-test',
                      'protocol_versions': ['2024-11-05']},
        'language': 'en',
    })
    path.write_text(json.dumps(cfg, indent=2) + '\n', encoding='utf-8')
    topics = root / 'config/topics.json'
    topics.write_text(json.dumps({'topics': [
        {'id': 'testing', 'label': 'Testing', 'description': 'How things are checked.'},
        {'id': 'health', 'label': 'Health', 'description': 'Health information systems.'},
    ]}, indent=2) + '\n', encoding='utf-8')


def markup(page):
    text = Path(page).read_text(encoding='utf-8')
    blocks = []
    for raw in JSONLD.findall(text):
        blocks.append(json.loads(raw.replace('<\\/', '</')))
    return text, blocks


class TestRecordPages(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = node(self.directory.name, [
            record(id='alpha', title='Alpha: openEHR and FHIR',
                   summary='OpenEHR models content; FHIR moves it.',
                   review_status='approved', topics=['testing', 'health'],
                   captured_at='2026-12-01', updated_at='2026-12-02',
                   sources=[{'url': 'https://example.org/alpha', 'title': 'Alpha source',
                             'position': 'Describes both standards.'}],
                   claims=[{'id': 'alpha-one', 'text': 'The standards complement each other.'}],
                   evidence=[{'url': 'https://example.org/alpha', 'type': 'primary-documentation',
                              'stance': 'supports', 'claim': 'alpha-one',
                              'summary': 'The source describes the split.',
                              'limitations': 'One source only.',
                              'visibility': 'public', 'review_status': 'approved'}],
                   related=['beta', 'pending-one']),
            record(id='beta', title='Beta', summary='A second record.',
                   review_status='approved', topics=['testing'], captured_at='2026-11-01'),
            record(id='pending-one', title='PENDING SECRET', summary='Must not be published.',
                   review_status='pending', topics=['health']),
            record(id='private-one', title='PRIVATE SECRET', summary='Must not be published.',
                   visibility='private', review_status='approved'),
        ])
        configure(self.root)
        build(self.root)
        self.site = self.root / 'site'

    def tearDown(self):
        self.directory.cleanup()

    def test_every_approved_record_has_a_stable_page_json_and_markdown(self):
        for record_id in ('alpha', 'beta'):
            folder = self.site / 'records' / record_id
            for name in ('index.html', 'index.json', 'index.md'):
                self.assertTrue((folder / name).is_file(), f'{record_id}/{name}')
        page = (self.site / 'records/alpha/index.html').read_text(encoding='utf-8')
        self.assertIn('<link rel="canonical" '
                      'href="https://example.org/records/alpha/">', page)
        self.assertIn('<h1>Alpha: openEHR and FHIR</h1>', page)
        self.assertIn('Cite this record', page)
        self.assertIn('index.json', page)
        self.assertIn('index.md', page)
        data = json.loads((self.site / 'records/alpha/index.json').read_text(encoding='utf-8'))
        self.assertIn('beta', data['related'])
        self.assertNotIn('pending-one', data['related'])
        self.assertEqual(data['url'], 'https://example.org/records/alpha/')
        self.assertTrue(data['citation']['text'].startswith('Test Maintainer.'))
        self.assertEqual(data['snapshot'], self.snapshot)
        markdown = (self.site / 'records/alpha/index.md').read_text(encoding='utf-8')
        self.assertIn('# Alpha: openEHR and FHIR', markdown)
        self.assertIn('Test Maintainer.', markdown)

    def test_record_page_has_article_and_breadcrumb_structured_data(self):
        _text, blocks = markup(self.site / 'records/alpha/index.html')
        self.assertTrue(blocks)
        types = [item.get('@type') for item in blocks[0]['@graph']]
        self.assertIn('Article', types)
        self.assertIn('BreadcrumbList', types)
        article = next(item for item in blocks[0]['@graph'] if item['@type'] == 'Article')
        self.assertEqual(article['identifier'], 'alpha')
        self.assertEqual(article['headline'], 'Alpha: openEHR and FHIR')
        self.assertEqual(article['url'], 'https://example.org/records/alpha/')

    def test_homepage_is_canonical_and_states_the_mcp_offer(self):
        text, blocks = markup(self.site / 'index.html')
        self.assertIn('<link rel="canonical" href="https://example.org/">', text)
        self.assertIn('The Open Learning Network provides a public, read-only Model Context '
                      'Protocol (MCP) server', text)
        self.assertIn('api/index.html', text)
        types = [item.get('@type') for item in blocks[0]['@graph']]
        self.assertIn('WebSite', types)
        self.assertIn('CollectionPage', types)

    def test_records_index_lists_every_approved_record_and_no_pending_one(self):
        text = (self.site / 'records/index.html').read_text(encoding='utf-8')
        self.assertIn('href="alpha/"', text)
        self.assertIn('href="beta/"', text)
        self.assertNotIn('PENDING SECRET', text)
        index = json.loads((self.site / 'records/index.json').read_text(encoding='utf-8'))
        self.assertEqual(index['count'], 2)
        self.assertEqual({item['id'] for item in index['records']}, {'alpha', 'beta'})

    def test_pending_and_private_material_is_absent_from_every_discovery_file(self):
        for path in self.site.rglob('*'):
            if not path.is_file():
                continue
            text = path.read_text(encoding='utf-8', errors='replace')
            self.assertNotIn('PENDING SECRET', text, path.name)
            self.assertNotIn('PRIVATE SECRET', text, path.name)
            self.assertNotIn('pending-one', text, path.name)
            self.assertNotIn('private-one', text, path.name)

    def test_sitemap_is_valid_and_lists_canonical_pages_only(self):
        tree = ET.parse(self.site / 'sitemap.xml')
        locs = [item.text for item in tree.findall('.//s:loc', SITEMAP)]
        self.assertIn('https://example.org/', locs)
        self.assertIn('https://example.org/records/alpha/', locs)
        self.assertIn('https://example.org/api/', locs)
        self.assertIn('https://example.org/topics/testing.html', locs)
        self.assertNotIn('https://example.org/records/pending-one/', locs)
        self.assertEqual(len(locs), len(set(locs)))
        for item in tree.findall('.//s:url', SITEMAP):
            self.assertIsNotNone(item.find('s:lastmod', SITEMAP), item.find('s:loc', SITEMAP).text)

    def test_sitemap_lists_event_pages_in_a_stable_order(self):
        # Event ids came from a set, so each build could list them in another order.
        events = ['epsilon', 'alpha', 'delta', 'beta', 'gamma']
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id=f'r-{event}', title=event, summary='An event record.',
                                   review_status='approved', captured_at='2026-12-01',
                                   event=event) for event in events])
            configure(root)
            site = build(root)
            pages = [item.text for item in ET.parse(site / 'sitemap.xml').findall('.//s:loc', SITEMAP)
                     if re.search(r'/events/[^/]+\.html$', item.text)]
        for event in events:
            self.assertIn(f'https://example.org/events/{event}.html', pages)
        self.assertEqual(pages, sorted(pages))

    def test_api_page_names_the_endpoint_tools_and_non_mcp_alternatives(self):
        text, blocks = markup(self.site / 'api/index.html')
        self.assertIn('<a href="https://mcp.example.org/mcp">', text)
        self.assertIn('search_records', text)
        self.assertIn('server.json', text)
        self.assertIn('server-card.json', text)
        self.assertIn('records/index.json', text)
        self.assertIn('agents.md', text)
        types = [item.get('@type') for item in blocks[0]['@graph']]
        self.assertIn('WebAPI', types)

    def test_machine_readable_discovery_artifacts_agree(self):
        server = json.loads((self.site / 'server.json').read_text(encoding='utf-8'))
        card = json.loads((self.site / 'server-card.json').read_text(encoding='utf-8'))
        discovery = json.loads((self.site / 'discovery.json').read_text(encoding='utf-8'))
        self.assertEqual(server['name'], 'io.github.example/oln-test')
        self.assertEqual(server['remotes'][0]['url'], 'https://mcp.example.org/mcp')
        self.assertEqual(card['name'], server['name'])
        self.assertEqual(card['remotes'][0]['url'], server['remotes'][0]['url'])
        self.assertEqual(discovery['mcp']['endpoint'], server['remotes'][0]['url'])
        self.assertEqual(discovery['counts']['records'], 2)
        self.assertEqual(discovery['snapshot']['id'], self.snapshot)
        self.assertNotIn('secret', json.dumps(server).lower())
        self.assertNotIn('token', json.dumps(card).lower())

    def test_llms_agents_topics_changes_and_snapshot(self):
        llms = (self.site / 'llms.txt').read_text(encoding='utf-8')
        self.assertIn('records/index.json', llms)
        self.assertIn('https://mcp.example.org/mcp', llms)
        self.assertIn('Citation', llms)
        self.assertIn('verification', llms)
        agents = (self.site / 'agents.md').read_text(encoding='utf-8')
        self.assertIn('read-only', agents)
        self.assertIn('citation', agents.lower())
        topics = json.loads((self.site / 'topics.json').read_text(encoding='utf-8'))
        self.assertEqual({item['id'] for item in topics['topics']}, {'testing', 'health'})
        self.assertEqual(topics['topics'][0]['description'] != '', True)
        changes = json.loads((self.site / 'changes.json').read_text(encoding='utf-8'))
        self.assertEqual(changes['count'], 2)
        snapshot = json.loads((self.site / 'snapshot.json').read_text(encoding='utf-8'))
        self.assertEqual(snapshot['record_count'], 2)
        self.assertEqual(snapshot['id'], self.snapshot)

    def test_mcp_results_cite_the_record_page(self):
        found = mcp_server.handle(self.root, 'tools/call', {
            'name': 'search_records', 'arguments': {'query': 'openEHR FHIR', 'limit': 5}})
        rows = json.loads(found['content'][0]['text'])
        self.assertEqual(rows[0]['id'], 'alpha')
        self.assertEqual(rows[0]['url'], 'https://example.org/records/alpha/')
        full = mcp_server.handle(self.root, 'tools/call', {
            'name': 'get_record', 'arguments': {'id': 'alpha'}})
        payload = json.loads(full['content'][0]['text'])
        self.assertEqual(payload['url'], 'https://example.org/records/alpha/')
        self.assertIn('Test Maintainer', payload['citation']['text'])
        self.assertEqual(payload['snapshot'], self.snapshot)
        listed = mcp_server.handle(self.root, 'tools/call', {
            'name': 'list_records', 'arguments': {'type': 'resource'}})
        self.assertEqual([item['id'] for item in json.loads(listed['content'][0]['text'])],
                         ['alpha', 'beta'])
        recent = mcp_server.handle(self.root, 'tools/call', {
            'name': 'recent_changes', 'arguments': {'limit': 1}})
        self.assertEqual(json.loads(recent['content'][0]['text'])[0]['id'], 'alpha')

    @property
    def snapshot(self):
        return json.loads((self.site / 'snapshot.json').read_text(encoding='utf-8'))['id']


if __name__ == '__main__':
    unittest.main()
