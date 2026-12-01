import json, pathlib, tempfile, unittest

from core.cli import main
from core.sources import (check, load_state, pending_review, review, revision_for,
                          source_change_gaps, validate_registry)
from tests.support import node, record

REGISTRY = [
    {'id': 'repo-one', 'type': 'github-repo', 'url': 'https://github.com/o/one', 'enabled': True},
    {'id': 'page-one', 'type': 'web', 'url': 'https://example.org/page', 'enabled': True},
]


def node_with_sources(directory, registry=REGISTRY):
    root = node(directory)
    (root / 'config/sources.json').write_text(json.dumps(registry), encoding='utf-8')
    return root


def fetcher(repo_sha='a' * 40, etag='v1', fail=()):
    def fetch(url, headers=None, timeout=25):
        if url in fail:
            raise OSError('network down')
        if '/commits?per_page=1' in url:
            return 200, {}, json.dumps([{
                'sha': repo_sha,
                'commit': {'committer': {'date': '2026-11-01T00:00:00Z'}}}]).encode()
        return 200, {'ETag': '"' + etag + '"'}, b'body'
    return fetch


class TestRegistry(unittest.TestCase):
    def test_rejects_bad_entries(self):
        errors = validate_registry([
            {'id': 'a', 'type': 'nope', 'url': 'https://example.org'},
            {'id': 'a', 'type': 'web', 'url': 'javascript:alert(1)'},
        ])
        self.assertTrue(any('type must be' in e for e in errors))
        self.assertTrue(any('duplicate id' in e for e in errors))
        self.assertTrue(any('absolute http(s)' in e for e in errors))


class TestRevision(unittest.TestCase):
    def test_github_repo_uses_commit_sha(self):
        revision, detail = revision_for(REGISTRY[0], fetcher(repo_sha='b' * 40))
        self.assertEqual(revision, 'b' * 40)
        self.assertIn('commit 2026-11-01', detail)

    def test_github_file_uses_commits_for_path(self):
        file_source = {'id': 'f', 'type': 'github-file',
                       'url': 'https://github.com/o/repo/blob/main/docs/FILE.md'}
        seen = {}

        def fetch(url, headers=None, timeout=25):
            seen['url'] = url
            return 200, {}, json.dumps([{
                'sha': 'd' * 40,
                'commit': {'committer': {'date': '2026-11-02T00:00:00Z'}}}]).encode()

        revision, detail = revision_for(file_source, fetch)
        self.assertEqual(revision, 'd' * 40)
        self.assertIn('path=docs/FILE.md', seen['url'])
        self.assertIn('FILE.md', detail)

    def test_web_prefers_etag(self):
        revision, detail = revision_for(REGISTRY[1], fetcher(etag='abc123'))
        self.assertEqual(revision, 'abc123')
        self.assertEqual(detail, 'ETag')

    def test_web_falls_back_to_content_hash(self):
        def no_etag(url, headers=None, timeout=25):
            return 200, {}, b'some content'
        revision, detail = revision_for(REGISTRY[1], no_etag)
        self.assertEqual(len(revision), 16)
        self.assertEqual(detail, 'content hash')


class TestCheck(unittest.TestCase):
    def test_first_run_is_new_and_written(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            report = check(root, fetcher=fetcher())
            self.assertEqual(len(report['new']), 2)
            state = load_state(root)
            self.assertEqual(state['sources']['repo-one']['detected'], 'a' * 40)

    def test_second_run_is_unchanged_once_reviewed(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            for source_id in ('repo-one', 'page-one'):
                review(root, source_id)
            report = check(root, fetcher=fetcher())
            self.assertEqual(report['changed'], [])
            self.assertEqual(len(report['unchanged']), 2)

    def test_changed_revision_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            report = check(root, fetcher=fetcher(repo_sha='c' * 40, etag='v2'))
            changed = {entry[0] for entry in report['changed']}
            self.assertEqual(changed, {'repo-one', 'page-one'})

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher(), dry_run=True)
            self.assertEqual(load_state(root)['sources'], {})

    def test_transport_error_is_data(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            report = check(root, fetcher=fetcher(fail=('https://example.org/page',)))
            self.assertEqual(len(report['errors']), 1)
            self.assertEqual(report['errors'][0][0], 'page-one')


class TestReview(unittest.TestCase):
    def test_review_clears_pending(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            self.assertEqual(len(pending_review(root)), 2)
            review(root, 'repo-one', reviewer='Tester', note='read it')
            pending = {entry[0] for entry in pending_review(root)}
            self.assertEqual(pending, {'page-one'})
            self.assertEqual(load_state(root)['sources']['repo-one']['reviewed_by'], 'Tester')

    def test_stale_detection_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            state = load_state(root)
            state['sources']['repo-one']['detected_at'] = '2026-01-01'
            (root / 'reports/source-state.json').write_text(json.dumps(state), encoding='utf-8')
            with self.assertRaises(ValueError):
                review(root, 'repo-one')
            entry = review(root, 'repo-one', force=True)
            self.assertEqual(entry['reviewed'], 'a' * 40)

    def test_review_requires_a_detected_revision(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            with self.assertRaises(ValueError):
                review(root, 'repo-one')


class TestRecordLinks(unittest.TestCase):
    def test_review_records_which_record_it_affects(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            from tests.support import record
            (root / 'knowledge/axe.json').write_text(
                json.dumps(record(id='axe', title='axe-core', review_status='approved')),
                encoding='utf-8')
            check(root, fetcher=fetcher())
            review(root, 'repo-one', records=['axe'])
            self.assertEqual(load_state(root)['sources']['repo-one']['affects'], ['axe'])

    def test_report_names_the_affected_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            from core.sources import pending_review, report_text
            check(root, fetcher=fetcher())
            report = check(root, fetcher=fetcher(repo_sha='c' * 40, etag='v2'))
            report['affects']['repo-one'] = ['axe']
            text = report_text(report, {'axe': 'axe-core'})
            self.assertIn('affects axe (axe-core)', text)
            self.assertTrue(pending_review(root))

    def test_unknown_record_is_refused_by_the_command(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            self.assertEqual(main(['--root', str(root), 'review-source', 'repo-one',
                                   '--record', 'nope']), 2)


class TestCommands(unittest.TestCase):
    def test_changes_and_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            self.assertEqual(main(['--root', str(root), 'changes', '--strict']), 1)
            for source_id in ('repo-one', 'page-one'):
                main(['--root', str(root), 'review-source', source_id,
                      '--reviewer', 'Test Maintainer'])
            self.assertEqual(main(['--root', str(root), 'changes', '--strict']), 0)

    def test_sources_command_lists_state(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            check(root, fetcher=fetcher())
            self.assertEqual(main(['--root', str(root), 'sources']), 0)


class TestSourceChangeGaps(unittest.TestCase):
    def test_changed_source_names_affected_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            (root / 'reports').mkdir()
            (root / 'reports/source-state.json').write_text(json.dumps({'sources': {
                'repo-one': {'detected': 'b' * 40, 'reviewed': 'a' * 40,
                             'detected_at': '2026-12-01', 'reviewed_at': '2026-11-01',
                             'detail': 'commit 2026-12-01', 'affects': ['one']},
                'page-one': {'detected': 'v1', 'reviewed': 'v1', 'affects': ['two']},
            }}), encoding='utf-8')
            rows = [
                record(id='one', sources=[{'url': 'https://github.com/o/one'}]),
                record(id='two', sources=[{'url': 'https://example.org/page'}]),
            ]
            gaps = source_change_gaps(root, rows)
            self.assertEqual([item['id'] for item in gaps['changed']], ['repo-one'])
            self.assertEqual(gaps['changed'][0]['records'], ['one'])
            self.assertEqual(gaps['records_without_tracked_source'], [])
            self.assertEqual(gaps['tracked'], 2)

    def test_no_tracked_source_is_a_coverage_gap(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d)
            rows = [record(id='three', sources=[{'url': 'https://example.org/other'}])]
            gaps = source_change_gaps(root, rows)
            self.assertEqual(gaps['changed'], [])
            self.assertEqual(gaps['records_without_tracked_source'], ['three'])

    def test_node_without_registry_has_no_source_gaps(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertIsNone(source_change_gaps(root, [record(id='one')]))

    def test_disabled_sources_are_not_counted(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_sources(d, registry=[
                {'id': 'off', 'type': 'web', 'url': 'https://example.org/off',
                 'enabled': False}])
            self.assertIsNone(source_change_gaps(root, [record(id='one')]))


if __name__ == '__main__':
    unittest.main()
