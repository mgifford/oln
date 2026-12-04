import io, json, pathlib, tempfile, unittest
from contextlib import redirect_stdout

from core.cli import main
from core.repo_inventory import (activity, build_report, changes, fetch_repositories, kind_for,
                                 normalise, validate_config, write_inventory)
from tests.support import node

CONFIG = {'id': 'example', 'org': 'ExampleOrg',
          'kinds': [{'match': '^bb-', 'kind': 'building-block'},
                    {'match': '^sandbox', 'kind': 'sandbox'}]}


def repo(name, pushed='2026-11-01T00:00:00Z', **overrides):
    base = {'name': name, 'html_url': f'https://github.com/ExampleOrg/{name}',
            'description': f'{name} description', 'default_branch': 'main',
            'license': {'spdx_id': 'Apache-2.0'}, 'archived': False, 'fork': False,
            'is_template': False, 'created_at': '2023-01-01T00:00:00Z', 'pushed_at': pushed,
            'homepage': None, 'topics': ['b', 'a'], 'language': 'Python',
            'open_issues_count': 3, 'stargazers_count': 99}
    base.update(overrides)
    return base


def setup_node(directory, config=(CONFIG,)):
    root = pathlib.Path(directory)
    node(root)
    (root / 'config' / 'inventories.json').write_text(json.dumps(list(config)), encoding='utf-8')
    return root


class RepositoryInventoryTests(unittest.TestCase):
    def test_activity_bands_are_from_push_date_and_flags(self):
        self.assertEqual(activity({'pushed_at': '2026-11-01'}, '2026-12-04'), 'recent')
        self.assertEqual(activity({'pushed_at': '2025-06-01'}, '2026-12-04'), 'quiet')
        self.assertEqual(activity({'pushed_at': '2022-01-01'}, '2026-12-04'), 'dormant')
        self.assertEqual(activity({'pushed_at': '2026-11-01', 'archived': True}, '2026-12-04'),
                         'archived')
        self.assertEqual(activity({'pushed_at': '2026-11-01', 'fork': True}, '2026-12-04'), 'fork')
        self.assertEqual(activity({'pushed_at': ''}, '2026-12-04'), 'unknown')

    def test_kind_is_a_naming_rule_with_a_default(self):
        self.assertEqual(kind_for('bb-identity', CONFIG['kinds']), 'building-block')
        self.assertEqual(kind_for('unrelated', CONFIG['kinds']), 'other')

    def test_normalise_keeps_spdx_and_drops_popularity(self):
        entry = normalise(repo('bb-x', license={'spdx_id': 'MPL-2.0'}), '2026-12-04',
                          CONFIG['kinds'])
        self.assertEqual(entry['licence'], 'MPL-2.0')
        self.assertEqual(entry['topics'], ['a', 'b'])
        self.assertNotIn('stargazers_count', entry)
        self.assertEqual(normalise(repo('y', license=None), '2026-12-04')['licence'], None)

    def test_report_counts_and_fingerprint_ignore_retrieval_date(self):
        items = [repo('bb-a'), repo('sandbox-b', archived=True), repo('c', license=None)]
        first = build_report(CONFIG, items, 'search', '2026-12-04')
        later = build_report(CONFIG, items, 'search', '2026-12-05')
        self.assertEqual(first['counts']['repositories'], 3)
        self.assertEqual(first['counts']['archived'], 1)
        self.assertEqual(first['counts']['by_licence'], {'Apache-2.0': 2, 'none detected': 1})
        self.assertEqual(first['fingerprint'], later['fingerprint'])
        self.assertEqual([r['name'] for r in first['repositories']], ['bb-a', 'c', 'sandbox-b'])

    def test_changes_name_added_removed_archived_and_pushed(self):
        before = build_report(CONFIG, [repo('a'), repo('b')], 'search', '2026-12-01')
        after = build_report(CONFIG, [repo('a', archived=True, pushed='2026-12-02T00:00:00Z'),
                                      repo('c')], 'search', '2026-12-04', previous=before)
        change = after['changes']
        self.assertEqual(change['since'], '2026-12-01')
        self.assertEqual(change['added'], ['c'])
        self.assertEqual(change['removed'], ['b'])
        self.assertEqual(change['newly_archived'], ['a'])
        self.assertEqual(change['pushed'], ['a'])
        self.assertEqual(changes(None, [])['added'], [])

    def test_search_pagination_and_incomplete_results(self):
        pages = {1: [repo(f'r{i}') for i in range(100)], 2: [repo('last')]}

        def fetcher(url, headers=None, **_kwargs):
            page = int(url.rsplit('page=', 1)[1])
            body = {'total_count': 101, 'incomplete_results': False, 'items': pages[page]}
            return 200, {}, json.dumps(body).encode()
        items, _etag, complete, unchanged = fetch_repositories('ExampleOrg', 'search', fetcher)
        self.assertEqual(len(items), 101)
        self.assertTrue(complete)
        self.assertFalse(unchanged)

        def short(url, headers=None, **_kwargs):
            return 200, {}, json.dumps({'total_count': 5, 'items': [repo('one')]}).encode()
        self.assertFalse(fetch_repositories('ExampleOrg', 'search', short)[2])

    def test_org_listing_sends_etag_and_treats_304_as_unchanged(self):
        seen = {}

        class NotModified(Exception):
            code = 304
            headers = {}

        def fetcher(url, headers=None, **_kwargs):
            seen.update(headers or {})
            raise NotModified()
        items, etag, _complete, unchanged = fetch_repositories('ExampleOrg', 'org', fetcher,
                                                               '"abc"')
        self.assertTrue(unchanged)
        self.assertEqual(seen.get('If-None-Match'), '"abc"')
        self.assertEqual((items, etag), ([], '"abc"'))

    def test_http_error_is_reported(self):
        def fetcher(url, headers=None, **_kwargs):
            return 403, {}, b'{}'
        with self.assertRaises(ValueError):
            fetch_repositories('ExampleOrg', 'org', fetcher)

    def test_validate_config(self):
        self.assertEqual(validate_config([CONFIG]), [])
        errors = validate_config([{'id': 'Bad Id', 'kinds': [{'match': '(', 'kind': ''}]}])
        self.assertTrue(any('id must' in e for e in errors))
        self.assertTrue(any('missing org' in e for e in errors))
        self.assertTrue(any('bad kind pattern' in e for e in errors))

    def test_write_is_skipped_when_nothing_changed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = setup_node(directory)
            saved = root / 'saved.json'
            saved.write_text(json.dumps({'items': [repo('bb-a'), repo('b')]}), encoding='utf-8')
            first = write_inventory(root, 'example', input_path=saved, as_of='2026-12-04')
            target = root / 'reports' / 'repositories' / 'example.json'
            self.assertTrue(target.exists())
            self.assertIn('2 repositories', first[0][2])
            second = write_inventory(root, 'example', input_path=saved, as_of='2026-12-05')
            self.assertEqual(second[0][2], 'unchanged (fingerprint)')
            self.assertEqual(json.loads(target.read_text())['retrieved_at'], '2026-12-04')

    def test_cli_reads_a_saved_response(self):
        with tempfile.TemporaryDirectory() as directory:
            root = setup_node(directory)
            saved = root / 'saved.json'
            saved.write_text(json.dumps([repo('bb-a')]), encoding='utf-8')
            out = io.StringIO()
            with redirect_stdout(out):
                code = main(['--root', str(root), 'repo-inventory', '--id', 'example',
                             '--input', str(saved), '--as-of', '2026-12-04', '--dry-run'])
            self.assertEqual(code, 0)
            self.assertIn('would write', out.getvalue())
            self.assertFalse((root / 'reports' / 'repositories' / 'example.json').exists())

    def test_unknown_inventory_is_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            root = setup_node(directory)
            with self.assertRaises(ValueError):
                write_inventory(root, 'missing')


if __name__ == '__main__':
    unittest.main()
