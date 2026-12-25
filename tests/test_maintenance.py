import json, tempfile, unittest
from pathlib import Path

from core.cli import main
from core.maintenance import collect, render
from core.sources import check, load_state
from tests.support import node, record


def sources_fixture(root):
    (root / 'config/sources.json').write_text(json.dumps([
        {'id': 'changed-source', 'url': 'https://example.org/changed', 'type': 'web',
         'affects': ['changed-target']},
        {'id': 'unchanged-source', 'url': 'https://example.org/same', 'type': 'web',
         'affects': ['unchanged-target']},
        {'id': 'blocked-source', 'url': 'https://example.org/unavailable', 'type': 'web',
         'affects': ['unavailable-target']},
    ]), encoding='utf-8')
    (root / 'reports').mkdir(exist_ok=True)
    (root / 'reports/source-state.json').write_text(json.dumps({'sources': {
        'changed-source': {'detected': 'new-revision', 'reviewed': 'old-revision',
                           'detected_at': '2026-12-20', 'detail': 'content hash'},
        'unchanged-source': {'detected': 'same-revision', 'reviewed': 'same-revision',
                             'detected_at': '2026-12-20', 'detail': 'content hash'},
        'blocked-source': {'detected': 'old-revision', 'reviewed': 'old-revision',
                           'detected_at': '2026-12-01', 'detail': 'content hash',
                           'last_error': 'HTTP 503', 'last_error_at': '2026-12-24'},
    }}), encoding='utf-8')


def review_fixture():
    return [
        record(id='changed-target', type='lesson', title='Changed target',
               review_status='approved', updated_at='2026-12-20',
               next_steps='See https://github.com/example/project/issues/7 for follow-up.'),
        record(id='unchanged-target', type='lesson', title='Unchanged target',
               review_status='approved', updated_at='2026-12-20'),
        record(id='unavailable-target', type='resource', title='Unavailable target',
               review_status='approved', updated_at='2026-12-20'),
        record(id='pending-lesson', type='lesson', title='Pending lesson',
               summary='A candidate lesson.', review_status='pending',
               captured_at='2026-12-24'),
        record(id='disputed-claim', type='lesson', title='Disputed claim record',
               review_status='approved', updated_at='2026-12-20',
               claims=[{'id': 'c1', 'text': 'A disputed statement.',
                        'review': {'status': 'challenged', 'method': 'person',
                                   'by': 'A reviewer', 'at': '2026-12-20'}}]),
        record(id='failed-review', type='lesson', title='Failed review record',
               review_status='approved', updated_at='2026-12-20',
               claims=[{'id': 'c1', 'text': 'A rejected statement.',
                        'review': {'status': 'rejected', 'method': 'person',
                                   'by': 'A reviewer', 'at': '2026-12-20'}}]),
        record(id='stale-record', type='practice', title='Stale reviewed practice',
               review_status='approved', captured_at='2025-01-01',
               updated_at='2025-01-01',
               review_history=[{'status': 'approved', 'at': '2025-01-01',
                                'by': 'A person', 'note': 'Old approval.'}]),
        record(id='new-observation', type='experiment', title='New observed check',
               review_status='approved', captured_at='2026-12-24',
               updated_at='2026-12-24', method='Run a check.', expected='Pass.',
               observed='It failed in the observed run.', result='refuted',
               limitations='One run.'),
        record(id='removed-source-record', type='resource', title='Removed evidence',
               review_status='approved',
               evidence=[{'url': 'https://example.org/gone', 'type': 'standard',
                          'stance': 'supports', 'summary': 'An old source.',
                          'visibility': 'public', 'review_status': 'approved',
                          'revalidation': {'state': 'source-gone'}}]),
    ]


class TestMaintenanceList(unittest.TestCase):
    def fixture(self, d):
        root = node(d, review_fixture())
        sources_fixture(root)
        return root

    def test_list_prioritises_only_actionable_signals_and_report_is_read_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.fixture(d)
            report = collect(root, since='2026-12-18', stale_days=180, now='2026-12-25',
                             limit=100)
            kinds = {item['kind'] for item in report['items']}
            for wanted in ('source-changed', 'source-inaccessible', 'pending-proposal',
                           'claim-disputed', 'claim-review-rejected', 'stale-reviewed',
                           'new-observation', 'source-removed'):
                self.assertIn(wanted, kinds)
            text = render(report)
            self.assertIn('Changed source: changed-source', text)
            self.assertIn('Unavailable is unknown', text)
            self.assertIn('stale, not necessarily false', text)
            self.assertIn('pending', text.lower())
            self.assertIn('https://example.org/records/changed-target/', text)
            self.assertIn('https://github.com/example/project/issues/7', text)
            self.assertIn('https://example.org/records/removed-source-record/', text)
            self.assertIn('source-gone', text.lower())
            self.assertNotIn('unchanged-source', text)
            self.assertNotIn('Unchanged target', text)
            self.assertIn('changed source is a review task', text.lower())
            self.assertEqual(report['total'], len(report['items']))

            before = {path.relative_to(root): path.read_bytes()
                      for path in root.rglob('*') if path.is_file()}
            self.assertEqual(main(['--root', str(root), 'maintain', '--since', '2026-12-18',
                                   '--stale-days', '180', '--limit', '100']), 0)
            after = {path.relative_to(root): path.read_bytes()
                     for path in root.rglob('*') if path.is_file()}
            self.assertEqual(before, after)

    def test_unknown_is_not_changed_and_no_source_or_record_is_updated(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.fixture(d)
            report = collect(root, since='2026-12-18', now='2026-12-25', limit=100)
            items = {(item['kind'], item['title']) for item in report['items']}
            self.assertTrue(any(kind == 'source-inaccessible' and 'blocked-source' in title
                                for kind, title in items))
            self.assertFalse(any(kind == 'source-changed' and 'blocked-source' in title
                                 for kind, title in items))
            self.assertEqual(report['summary']['sources_changed'], 1)
            self.assertEqual(report['summary']['sources_unchanged'], 1)
            self.assertEqual(report['summary']['sources_unavailable'], 1)
            state_before = (root / 'reports/source-state.json').read_bytes()
            collect(root, since='2026-12-18', now='2026-12-25', limit=100)
            self.assertEqual((root / 'reports/source-state.json').read_bytes(), state_before)

    def test_limit_and_json_write_preserve_the_full_report(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.fixture(d)
            self.assertEqual(main(['--root', str(root), 'maintain',
                                   '--since', '2026-12-18', '--limit', '2',
                                   '--write', 'local/review.md',
                                   '--json', 'local/review.json']), 0)
            report = json.loads((root / 'local/review.json').read_text(encoding='utf-8'))
            self.assertEqual(len(report['items']), 2)
            self.assertGreater(report['total'], 2)
            self.assertTrue((root / 'local/review.md').read_text(encoding='utf-8'))


class TestSourceErrorState(unittest.TestCase):
    def test_a_fetch_failure_is_persisted_as_unavailable_without_changing_revision(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved')])
            (root / 'config/sources.json').write_text(json.dumps([
                {'id': 'source-one', 'url': 'https://example.org/page', 'type': 'web'}]),
                encoding='utf-8')

            def good(_url, headers=None, timeout=25):
                return 200, {'ETag': '"v1"'}, b'content'

            check(root, fetcher=good)
            before = load_state(root)['sources']['source-one']
            self.assertEqual(before['detected'], 'v1')

            def broken(_url, headers=None, timeout=25):
                raise OSError('temporary network failure')

            report = check(root, fetcher=broken)
            self.assertEqual(report['errors'][0][0], 'source-one')
            after = load_state(root)['sources']['source-one']
            self.assertEqual(after['detected'], 'v1')
            self.assertEqual(after['last_error'], 'temporary network failure')
            self.assertEqual(after['last_error_at'], after['detected_at'])

            report = collect(root, since='2026-12-18', now='2026-12-25', limit=100)
            self.assertTrue(any(item['kind'] == 'source-inaccessible'
                                and 'source-one' in item['title']
                                for item in report['items']))


if __name__ == '__main__':
    unittest.main()


class TestMaintenanceGuide(unittest.TestCase):
    def test_guide_contains_both_prompts_and_honest_success_signals(self):
        from core.model import ROOT
        text = ' '.join((ROOT / 'docs/MAINTENANCE.md').read_text(encoding='utf-8').split())
        for phrase in ('Maintenance agent prompt', 'Independent evaluation prompt',
                       'Review the current node at the exact revision',
                       'Use the exact candidate commit and clean baseline',
                       'confirmed/qualified/challenged/unknown',
                       'Recommend merge/revise/hold', 'vanity totals',
                       'No new evidence means the previous public statement remains',
                       'No new scheduled jobs', 'run a check', 'human owner decides',
                       'stale or unknown status kept visible'):
            self.assertIn(phrase.lower(), text.lower())
        checklist = (ROOT / 'docs/MAINTENANCE-CHECKLIST.md').read_text(encoding='utf-8')
        for phrase in ('## After a task or session', '## After an event',
                       '## Weekly or as appropriate', '## Monthly or as appropriate',
                       '## Evaluate before merge or after a check',
                       'python3 scripts/oln.py maintain'):
            self.assertIn(phrase, checklist)

    def test_maintenance_command_is_registered_in_help(self):
        import contextlib, io
        from core.cli import build_parser
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            try:
                build_parser().parse_args(['maintain', '--help'])
            except SystemExit:
                pass
        self.assertIn('maintain', out.getvalue())
        self.assertIn('--stale-days', out.getvalue())
