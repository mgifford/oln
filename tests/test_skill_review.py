import json, tempfile, unittest
from pathlib import Path

from core.cli import main
from core.skill_review import (github_revision_url, select_records, tracked_files,
                               worksheet_markdown, write_worksheets)
from tests.support import TEST_NODE, node, record


def skill(**overrides):
    base = record(
        type='skill', title='Accessibility skills', review_status='approved',
        summary='Guidance for accessible forms.', topics=['testing'],
        sources=[{'url': 'https://github.com/example/skills',
                  'title': 'example/skills',
                  'position': 'Describes form patterns.', 'revision': 'abc1234'}],
        captured_at='2026-11-01',
        review_history=[{'status': 'approved', 'at': '2026-11-05', 'by': 'A reviewer'}])
    base.update(overrides)
    return base


class TestRevisionLinks(unittest.TestCase):
    """A link is built only where the URL shape supports one; never guessed."""

    def test_repository_url_becomes_a_tree_at_the_revision(self):
        url, note = github_revision_url('https://github.com/example/skills', 'abc1234')
        self.assertEqual(url, 'https://github.com/example/skills/tree/abc1234')
        self.assertIn('tree', note)

    def test_blob_url_becomes_a_blob_at_the_revision(self):
        url, note = github_revision_url(
            'https://github.com/example/skills/blob/main/.agents/skills/a11y/SKILL.md',
            'abc1234')
        self.assertEqual(
            url,
            'https://github.com/example/skills/blob/abc1234/.agents/skills/a11y/SKILL.md')
        self.assertIn('blob', note)

    def test_tree_url_keeps_its_path(self):
        url, _note = github_revision_url('https://github.com/example/skills/tree/main/docs',
                                         'abc1234')
        self.assertEqual(url, 'https://github.com/example/skills/tree/abc1234/docs')

    def test_other_hosts_get_no_invented_link(self):
        url, note = github_revision_url('https://example.org/article', 'abc1234')
        self.assertIsNone(url)
        self.assertIn('no revision link', note)

    def test_no_revision_means_no_link(self):
        url, note = github_revision_url('https://github.com/example/skills', '')
        self.assertIsNone(url)
        self.assertIn('no revision pinned', note)


class TestWorksheet(unittest.TestCase):
    def test_worksheet_restates_the_record_and_leaves_the_judgement_blank(self):
        text = worksheet_markdown(TEST_NODE, skill(id='alpha'))
        self.assertIn('# Review worksheet: Accessibility skills', text)
        self.assertIn('Not published', text)
        self.assertIn('Guidance for accessible forms.', text)
        self.assertIn('Describes form patterns.', text)
        self.assertIn('https://github.com/example/skills/tree/abc1234', text)
        self.assertIn('## Questions to answer', text)
        self.assertIn('## Record what you find', text)
        self.assertIn('A pin is not evidence', text)
        self.assertIn("stage('.', 'alpha'", text)
        self.assertIn('approve alpha --update', text)
        self.assertIn('A pin says which version was described', text)

    def test_unpinned_record_says_so_and_offers_no_revision_link(self):
        text = worksheet_markdown(TEST_NODE, skill(
            id='alpha', sources=[{'url': 'https://github.com/example/skills',
                                  'position': 'Source reference.'}]))
        self.assertIn('No revision is pinned', text)
        self.assertNotIn('/tree/abc1234', text)

    def test_record_without_a_source_is_called_out(self):
        text = worksheet_markdown(TEST_NODE, skill(id='alpha', sources=[]))
        self.assertIn('No source is recorded', text)

    def test_evidence_is_listed_with_its_visibility(self):
        text = worksheet_markdown(TEST_NODE, skill(id='alpha', evidence=[
            {'url': 'https://example.org/e', 'type': 'manual-at-test', 'stance': 'supports',
             'summary': 'FINDING', 'visibility': 'private', 'review_status': 'approved'}]))
        self.assertIn('FINDING', text)
        self.assertIn('private', text)

    def test_output_is_deterministic(self):
        first = worksheet_markdown(TEST_NODE, skill(id='alpha'))
        second = worksheet_markdown(TEST_NODE, skill(id='alpha'))
        self.assertEqual(first, second)


class TestSelection(unittest.TestCase):
    def test_only_approved_public_skills_by_default(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                skill(id='alpha', title='Published'),
                skill(id='draft', title='Pending one', review_status='pending'),
                skill(id='hidden', title='Private one', visibility='private'),
                record(id='resource', title='Not a skill', review_status='approved'),
            ])
            records, errors = select_records(root)
            self.assertEqual(errors, [])
            self.assertEqual([r['id'] for _p, r in records], ['alpha'])

    def test_naming_a_pending_record_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='draft', review_status='pending')])
            records, errors = select_records(root, ['draft'])
            self.assertEqual(records, [])
            self.assertTrue(any('only approved public skill records' in e for e in errors))

    def test_naming_an_unknown_record_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            _records, errors = select_records(root, ['nope'])
            self.assertTrue(any('no approved public skill record' in e for e in errors))


class TestTrackedFiles(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = node(self.temp.name, [skill(id='alpha')])
        (self.root / 'config/sources.json').write_text(json.dumps([
            {'id': 'skill-file', 'type': 'github-file',
             'url': 'https://github.com/example/skills/blob/main/.agents/skills/a11y/SKILL.md',
             'enabled': True},
            {'id': 'unrelated', 'type': 'github-file',
             'url': 'https://github.com/example/skills/blob/main/OTHER.md',
             'enabled': True},
        ]), encoding='utf-8')
        (self.root / 'reports').mkdir()
        (self.root / 'reports/source-state.json').write_text(json.dumps({'sources': {
            'skill-file': {'affects': ['alpha'], 'reviewed': 'def5678'},
            'unrelated': {'affects': ['beta'], 'reviewed': 'aaa9999'},
        }}), encoding='utf-8')

    def tearDown(self):
        self.temp.cleanup()

    def test_tracked_file_uses_the_reviewed_revision(self):
        found = tracked_files(self.root, 'alpha')
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]['id'], 'skill-file')
        self.assertEqual(found[0]['label'], '.agents/skills/a11y/SKILL.md')
        self.assertEqual(found[0]['revision'], 'def5678')

    def test_a_file_tracked_for_another_record_is_excluded(self):
        self.assertEqual([item['id'] for item in tracked_files(self.root, 'beta')],
                         ['unrelated'])

    def test_worksheet_lists_the_tracked_file_at_its_revision(self):
        text = worksheet_markdown(TEST_NODE, skill(id='alpha'),
                                  tracked=tracked_files(self.root, 'alpha'))
        self.assertIn('## Files this node tracks for this record', text)
        self.assertIn('blob/def5678/.agents/skills/a11y/SKILL.md', text)
        self.assertIn('reviewed revision def5678', text)


class TestWrite(unittest.TestCase):
    def test_writes_one_file_per_record_under_the_chosen_directory(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', title='Alpha'),
                            skill(id='beta', title='Beta')])
            out = Path(d) / 'worksheets'
            paths, errors = write_worksheets(root, (), str(out))
            self.assertEqual(errors, [])
            self.assertEqual([p.name for p in paths], ['alpha.md', 'beta.md'])
            self.assertTrue((out / 'alpha.md').is_file())

    def test_default_directory_is_inside_local(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            paths, _errors = write_worksheets(root)
            self.assertEqual(paths[0].parent, root / 'local/reviews/skills')

    def test_cli_reports_where_it_wrote(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            out = Path(d) / 'worksheets'
            import contextlib, io
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = main(['--root', str(root), 'skill-review', '--out', str(out)])
            self.assertEqual(code, 0)
            self.assertIn('local/', buffer.getvalue())
            self.assertTrue((out / 'alpha.md').is_file())
