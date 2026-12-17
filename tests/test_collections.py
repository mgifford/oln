import json
import tempfile
import unittest
from pathlib import Path

from core import collections
from core import mcp_server
from core.build import build
from core.collections import validate_collections
from core.validate import validate_record
from tests.support import node, record

DATA_URL = 'https://example.org/js/entries.js'
ROBOTS_URL = 'https://example.org/robots.txt'
HUB_URL = 'https://example.org/hub'
ENTRY_A = {
    'id': 'entry-a', 'title': 'Alpha session on institutional ownership',
    'date': '1 January 2027', 'format': 'Panel',
    'topic_tags': ['Governance'], 'themes': ['Track'], 'regions': ['Global'],
    'speakers': ['Speaker One (Organisation One)'],
    'summary': 'UNIQUE_SUMMARY_MARKER describes the session.',
    'takeaways': ['UNIQUE_TAKEAWAY_MARKER'],
    'questions': ['UNIQUE_QUESTION_MARKER'],
    'source': 'Session transcript',
    'transcript_url': 'https://example.org/transcripts/alpha.pdf',
    'recording_url': '',
}
ENTRY_B = {
    'id': 'entry-b', 'title': 'Beta session on open standards and procurement',
    'date': '2 January 2027', 'format': 'Workshop',
    'topic_tags': ['Standards'], 'themes': ['Track'], 'regions': ['Global'],
    'speakers': [],
    'summary': 'A second summary.',
    'takeaways': [], 'questions': [],
    'source': 'Session transcript',
    'transcript_url': 'https://example.org/transcripts/beta.pdf',
    'recording_url': '',
}


def registry(adapter='js-array', robots=True, events=None):
    return [{
        'id': 'example-collection',
        'name': 'Example collection',
        'type': 'external-knowledge-collection',
        'url': HUB_URL,
        'publisher': {'name': 'Example publisher'},
        'description': 'A collection used by tests.',
        'topics': ['testing'],
        'languages': ['en'],
        'events': events or [],
        'access': {'public': True, 'discovery_method': adapter,
                   'api_status': 'none-published', 'mcp_status': 'none-published'},
        'reuse': {'metadata': 'index', 'content': 'reference', 'transcript': 'link',
                  'licence_status': 'unverified'},
        'refresh': {'interval': 'weekly', 'review_required': True},
        'review_status': 'pending',
        'limitations': ['Fixture only.'],
        'discovery': {
            'adapter': adapter,
            'data_url': DATA_URL,
            'variable': 'KH_ENTRIES',
            'url_template': HUB_URL + '#s-{id}',
            'robots_url': ROBOTS_URL if robots else None,
            'respect_robots': True,
            'fields': {
                'id': 'id', 'title': 'title', 'date': 'date', 'topics': 'topic_tags',
                'themes': 'themes', 'regions': 'regions', 'speakers': 'speakers',
                'summary': 'summary', 'takeaways': 'takeaways', 'questions': 'questions',
                'transcript': 'transcript_url', 'recording': 'recording_url',
            },
        },
    }]


def node_with_collection(directory, entries, records=(), adapter='js-array', robots=True,
                         events=None):
    root = node(directory, records)
    (root / 'config/collections.json').write_text(
        json.dumps({'schema_version': 1, 'collections': registry(adapter, robots, events)},
                   indent=2), encoding='utf-8')
    return root


def fake_fetcher(entries, etag='v1', robots='User-agent: *\nAllow: /\n', calls=None,
                 status=200, raise_error=False, headers=None, robots_status=200):
    body = ('window.KH_ENTRIES = ' + json.dumps(entries) + ';').encode('utf-8')
    calls = calls if calls is not None else []

    def fetch(url, request_headers=None):
        calls.append((url, dict(request_headers or {})))
        if url == ROBOTS_URL:
            return robots_status, {}, (
                robots.encode('utf-8') if robots_status == 200 else b'')
        if raise_error:
            raise OSError('network down')
        if status != 200:
            return status, {}, b''
        if request_headers and request_headers.get('If-None-Match') == etag:
            return 304, {'ETag': etag}, b''
        return 200, {'ETag': etag, **(headers or {})}, body

    return fetch, calls


class TestRegistry(unittest.TestCase):
    def test_valid_registry(self):
        self.assertEqual(validate_collections(registry(events=['event-one']),
                                              {'event-one'}), [])

    def test_rejects_bad_values(self):
        entries = registry()
        entries[0]['url'] = 'javascript:alert(1)'
        entries[0]['access']['api_status'] = 'maybe'
        entries[0]['discovery']['fields'] = {'id': 'id'}
        entries[0]['last_success'] = '2026-01-01'
        errors = validate_collections(entries)
        self.assertTrue(any('absolute http(s)' in item for item in errors))
        self.assertTrue(any('api_status' in item for item in errors))
        self.assertTrue(any('at least id and title' in item for item in errors))
        self.assertTrue(any('discovery state' in item for item in errors))


class TestAdapter(unittest.TestCase):
    def test_reads_a_js_array_without_executing_it(self):
        text = '/* note */\nwindow.KH_ENTRIES = ' + json.dumps([ENTRY_A, ENTRY_B]) + ';\n'
        value = collections.parse_js_array(text, 'KH_ENTRIES')
        self.assertEqual([item['id'] for item in value], ['entry-a', 'entry-b'])

    def test_rejects_a_missing_or_malformed_array(self):
        with self.assertRaises(ValueError):
            collections.parse_js_array('nothing here', 'KH_ENTRIES')
        with self.assertRaises(ValueError):
            collections.parse_js_array('window.KH_ENTRIES = [not json];', 'KH_ENTRIES')

    def test_normalises_metadata_without_content(self):
        entry = collections.normalise_entry(ENTRY_A, registry()[0]['discovery'])
        self.assertEqual(entry['url'], HUB_URL + '#s-entry-a')
        self.assertTrue(entry['has_transcript'])
        self.assertFalse(entry['has_recording'])
        self.assertNotIn('summary', entry)
        self.assertNotIn('takeaways', entry)
        self.assertNotIn('UNIQUE_SUMMARY_MARKER', json.dumps(entry))

    def test_json_adapter_reads_a_list_at_a_path(self):
        root = Path(tempfile.mkdtemp())
        entries = collections._entries_from_text(
            json.dumps({'data': {'items': [ENTRY_B]}}),
            dict(registry()[0]['discovery'], adapter='json', items_path='data.items'))
        self.assertEqual(list(entries[0]), ['entry-b'])


class TestDiscovery(unittest.TestCase):
    def test_discovers_entries_and_reports_without_copying_content(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(
                directory, [ENTRY_A, ENTRY_B],
                records=[record(id='existing', type='resource', review_status='pending',
                                title='Beta session on open standards and procurement')])
            fetch, calls = fake_fetcher([ENTRY_A, ENTRY_B], headers={
                'Content-Signal': 'search=yes, ai-input=yes, ai-train=no'})
            results = collections.discover(root, fetcher=fetch, stamp='2026-01-01')
            result = results[0]
            self.assertEqual(result['status'], 'success')
            self.assertEqual({item['id'] for item in result['new']}, {'entry-a', 'entry-b'})
            self.assertEqual(len(result['duplicates']), 1)
            self.assertEqual(result['duplicates'][0]['records'][0]['id'], 'existing')
            self.assertEqual(result['proposed_records'], 1)
            self.assertEqual(result['content_signal'], 'search=yes, ai-input=yes, ai-train=no')
            urls = [url for url, _headers in calls]
            self.assertIn(DATA_URL, urls)
            self.assertNotIn('https://example.org/transcripts/alpha.pdf', urls)
            state_text = (root / 'reports/collections/example-collection.json').read_text()
            report_text = (root / 'reports/collections/example-collection.md').read_text()
            for marker in ('UNIQUE_SUMMARY_MARKER', 'UNIQUE_TAKEAWAY_MARKER',
                           'UNIQUE_QUESTION_MARKER'):
                self.assertNotIn(marker, state_text)
                self.assertNotIn(marker, report_text)

    def test_conditional_request_and_not_modified(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [ENTRY_A])
            fetch, _calls = fake_fetcher([ENTRY_A], etag='v1')
            collections.discover(root, fetcher=fetch, stamp='2026-01-01')
            fetch2, calls2 = fake_fetcher([ENTRY_A], etag='v1')
            result = collections.discover(root, fetcher=fetch2, stamp='2026-01-02')[0]
            self.assertEqual(result['status'], 'not-modified')
            data_calls = [headers for url, headers in calls2 if url == DATA_URL]
            self.assertEqual(data_calls[0].get('If-None-Match'), 'v1')
            state = collections.load_state(root, 'example-collection')
            self.assertEqual(state['last_change'], '2026-01-01')
            self.assertEqual(state['last_success'], '2026-01-02')

    def test_change_detection_reports_changed_sections(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [ENTRY_A])
            fetch, _calls = fake_fetcher([ENTRY_A], etag='v1')
            collections.discover(root, fetcher=fetch, stamp='2026-01-01')
            changed = dict(ENTRY_A, summary='A changed summary.')
            fetch2, _calls2 = fake_fetcher([changed], etag='v2')
            result = collections.discover(root, fetcher=fetch2, stamp='2026-01-02')[0]
            self.assertEqual(result['status'], 'success')
            self.assertEqual(len(result['changed']), 1)
            self.assertIn('summary', result['changed'][0]['fields'])
            self.assertEqual(result['last_change'], '2026-01-02')

    def test_failed_run_keeps_previously_observed_entries(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [ENTRY_A, ENTRY_B])
            fetch, _calls = fake_fetcher([ENTRY_A, ENTRY_B], etag='v1')
            collections.discover(root, fetcher=fetch, stamp='2026-01-01')
            failing, _calls2 = fake_fetcher([ENTRY_A], raise_error=True)
            result = collections.discover(root, fetcher=failing, stamp='2026-01-02')[0]
            self.assertEqual(result['status'], 'error')
            state = collections.load_state(root, 'example-collection')
            self.assertEqual(state['last_success'], '2026-01-01')
            self.assertEqual(len(state['entries']), 2)
            self.assertIn('could not fetch', state['last_error'])
            self.assertEqual(state['last_change'], '2026-01-01')

    def test_malformed_document_is_an_error_not_a_deletion(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [ENTRY_A])
            fetch, _calls = fake_fetcher([ENTRY_A], etag='v1')
            collections.discover(root, fetcher=fetch, stamp='2026-01-01')

            def malformed(url, headers=None):
                if url == ROBOTS_URL:
                    return 200, {}, b'User-agent: *\nAllow: /\n'
                return 200, {}, b'window.KH_ENTRIES = [not json];'

            result = collections.discover(root, fetcher=malformed, stamp='2026-01-02')[0]
            self.assertEqual(result['status'], 'error')
            self.assertEqual(len(collections.load_state(root, 'example-collection')['entries']), 1)

    def test_robots_disallow_prevents_fetching_the_data(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [ENTRY_A])
            fetch, calls = fake_fetcher([ENTRY_A], robots='User-agent: *\nDisallow: /js/\n')
            result = collections.discover(root, fetcher=fetch, stamp='2026-01-01')[0]
            self.assertEqual(result['status'], 'error')
            self.assertIn('robots.txt', result['error'])
            self.assertNotIn(DATA_URL, [url for url, _headers in calls])

    def test_missing_robots_file_is_not_a_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [ENTRY_A])
            fetch, calls = fake_fetcher([ENTRY_A], robots_status=404)
            result = collections.discover(root, fetcher=fetch, stamp='2026-01-01')[0]
            self.assertEqual(result['status'], 'success')
            self.assertIn(DATA_URL, [url for url, _headers in calls])

    def test_reuse_not_applicable_is_valid(self):
        entries = registry()
        entries[0]['reuse']['transcript'] = 'not-applicable'
        self.assertEqual(validate_collections(entries), [])

    def test_manual_adapter_is_recorded_and_does_not_fetch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(directory, [], adapter='manual')
            calls = []

            def fetch(url, headers=None):
                calls.append(url)
                return 200, {}, b''

            result = collections.discover(root, fetcher=fetch, stamp='2026-01-01')[0]
            self.assertEqual(result['status'], 'manual')
            self.assertEqual(calls, [])


class TestMembershipAndBuild(unittest.TestCase):
    def test_event_membership_is_derived_without_editing_records(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(
                directory, [ENTRY_A], events=['event-one'],
                records=[record(id='from-event', review_status='approved', event='event-one'),
                         record(id='explicit', review_status='approved',
                                collections=['example-collection']),
                         record(id='outside', review_status='approved')])
            build(root)
            exported = json.loads((root / 'site/resources.json').read_text())
            by_id = {item['id']: item for item in exported}
            self.assertEqual(by_id['from-event']['collections'], ['example-collection'])
            self.assertEqual(by_id['explicit']['collections'], ['example-collection'])
            self.assertNotIn('collections', by_id['outside'])
            payload = json.loads((root / 'site/collections.json').read_text())
            collection = payload['collections'][0]
            self.assertEqual(collection['records'], ['explicit', 'from-event'])
            page = (root / 'site/collections/example-collection.html').read_text()
            self.assertIn('from-event', page)
            event_page = (root / 'site/events/event-one.html').read_text()
            self.assertIn('collections/example-collection.html', event_page)
            record_page = (root / 'site/records/from-event/index.html').read_text()
            self.assertIn('External collection:', record_page)
            index = (root / 'site/collections/index.html').read_text()
            self.assertIn('Example collection', index)

    def test_list_collections_and_collection_filter_in_mcp(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node_with_collection(
                directory, [ENTRY_A], events=['event-one'],
                records=[record(id='from-event', review_status='approved', event='event-one'),
                         record(id='outside', review_status='approved')])
            build(root)
            listed = json.loads(mcp_server.handle(
                root, 'tools/call', {'name': 'list_collections', 'arguments': {}})
                ['content'][0]['text'])
            self.assertEqual(listed['collections'][0]['id'], 'example-collection')
            found = json.loads(mcp_server.handle(
                root, 'tools/call', {'name': 'list_records',
                                     'arguments': {'collection': 'example-collection'}})
                ['content'][0]['text'])
            self.assertEqual([item['id'] for item in found], ['from-event'])
            self.assertEqual(found[0]['collections'], ['example-collection'])
            empty = json.loads(mcp_server.handle(
                root, 'tools/call', {'name': 'search_records',
                                     'arguments': {'query': '', 'collection': 'unknown'}})
                ['content'][0]['text'])
            self.assertEqual(empty, [])


class TestRecordFields(unittest.TestCase):
    def test_collections_field_is_validated(self):
        good = record(collections=['example-collection'])
        errors, _warnings = validate_record(good, collection_ids={'example-collection'})
        self.assertEqual(errors, [])
        bad, _warnings = validate_record(record(collections=['missing']),
                                         collection_ids={'example-collection'})
        self.assertTrue(any('not in config/collections.json' in item for item in bad))
        duplicate, _warnings = validate_record(record(collections=['a', 'a']))
        self.assertTrue(any('same collection twice' in item for item in duplicate))

    def test_upstream_ai_involved_is_validated(self):
        good, _warnings = validate_record(record(upstream={
            'project': 'Example', 'revision': 'r1', 'ids': {'entry': 'x'},
            'ai_involved': 'unknown'}))
        self.assertEqual(good, [])
        bad, _warnings = validate_record(record(upstream={
            'project': 'Example', 'revision': 'r1', 'ids': {'entry': 'x'},
            'ai_involved': 'maybe'}))
        self.assertTrue(any('ai_involved' in item for item in bad))

    def test_conference_summary_is_an_evidence_type(self):
        from core.model import EVIDENCE_TYPES
        self.assertIn('conference-summary', EVIDENCE_TYPES)


if __name__ == '__main__':
    unittest.main()
