import json, re, tempfile, unittest

from core.build import build
from core.validate import validate_record, validate_tree
from tests.support import node, record


def skill(**overrides):
    base = record(
        type='skill', title='Accessibility skills', review_status='approved',
        summary='Guidance for accessible forms.', topics=['testing'],
        sources=[{'url': 'https://example.org/skills', 'title': 'example/skills',
                  'position': 'Describes form patterns.', 'revision': 'abc1234'}],
        captured_at='2026-11-01',
        review_history=[{'status': 'approved', 'at': '2026-11-05', 'by': 'A reviewer'}])
    base.update(overrides)
    return base


def source_registry(root):
    (root / 'config/sources.json').write_text(json.dumps([
        {'id': 'skills', 'type': 'github-repo', 'url': 'https://example.org/skills',
         'licence': 'MIT', 'enabled': True},
    ]), encoding='utf-8')


class TestSkillSheets(unittest.TestCase):
    """A skill record renders a guidance sheet: provenance, no install, nothing invented."""

    def test_sheet_index_and_machine_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', title='Alpha skill')])
            source_registry(root)
            site = build(root)
            for name in ('index.html', 'index.json', 'alpha.html', 'alpha.md'):
                self.assertTrue((site / 'skills' / name).is_file(), name)
            sheet = (site / 'skills/alpha.md').read_text(encoding='utf-8')
            self.assertIn('# Guidance: Alpha skill', sheet)
            self.assertIn('not a skill package', sheet)
            self.assertIn('licence MIT', sheet)
            self.assertIn('reviewed at revision abc1234', sheet)
            self.assertIn('Approved 2026-11', sheet)
            self.assertIn('Describes form patterns.', sheet)
            self.assertIn('Record: [alpha]', sheet)
            self.assertIn('https://example.org/', sheet)
            index = json.loads((site / 'skills/index.json').read_text(encoding='utf-8'))
            self.assertEqual(index['kind'], 'guidance-sheet-index')
            self.assertFalse(index['installable'])
            self.assertEqual([s['id'] for s in index['sheets']], ['alpha'])
            entry = index['sheets'][0]
            self.assertEqual(entry['sheet'], 'https://example.org/skills/alpha.md')
            self.assertEqual(entry['upstream'][0]['revision'], 'abc1234')
            self.assertTrue(entry['upstream'][0]['pinned'])
            self.assertEqual(entry['upstream'][0]['licence'], 'MIT')

    def test_unpinned_skill_says_its_provenance_is_unverified(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', sources=[
                {'url': 'https://example.org/skills', 'position': 'Describes patterns.'}])])
            site = build(root)
            sheet = (site / 'skills/alpha.md').read_text(encoding='utf-8')
            self.assertIn('revision not pinned', sheet)
            self.assertIn('provenance is unverified', sheet)
            index = json.loads((site / 'skills/index.json').read_text(encoding='utf-8'))
            self.assertFalse(index['sheets'][0]['upstream'][0]['pinned'])

    def test_only_approved_public_skills_become_sheets(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                skill(id='alpha', title='Published skill'),
                skill(id='draft', title='PENDINGMARKER', review_status='pending'),
                skill(id='hidden', title='PRIVATEMARKER', visibility='private'),
                record(id='other', title='NOTASKILL', review_status='approved'),
            ])
            site = build(root)
            self.assertTrue((site / 'skills/alpha.md').is_file())
            self.assertFalse((site / 'skills/draft.md').exists())
            self.assertFalse((site / 'skills/hidden.md').exists())
            self.assertFalse((site / 'skills/other.md').exists())
            for path in (site / 'skills').rglob('*'):
                if path.is_file():
                    text = path.read_text(encoding='utf-8', errors='replace')
                    self.assertNotIn('PENDINGMARKER', text, path.name)
                    self.assertNotIn('PRIVATEMARKER', text, path.name)
                    self.assertNotIn('NOTASKILL', text, path.name)

    def test_preview_marks_pending_candidates_and_writes_no_machine_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', title='Candidate', review_status='pending',
                                  review_history=[])])
            site = build(root, preview=True)
            sheet = (site / 'skills/alpha.md').read_text(encoding='utf-8')
            self.assertIn('Not published', sheet)
            self.assertIn('Review status: pending', sheet)
            self.assertFalse((site / 'skills/index.json').exists())

    def test_evidence_is_filtered_to_public_and_approved(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', evidence=[
                {'url': 'https://example.org/public', 'type': 'manual-at-test',
                 'stance': 'supports', 'summary': 'PUBLICFINDING', 'visibility': 'public',
                 'review_status': 'approved'},
                {'url': 'https://example.org/private', 'type': 'research',
                 'stance': 'supports', 'summary': 'PRIVATEFINDING', 'visibility': 'private',
                 'review_status': 'approved'},
            ])])
            site = build(root)
            sheet = (site / 'skills/alpha.md').read_text(encoding='utf-8')
            self.assertIn('PUBLICFINDING', sheet)
            self.assertNotIn('PRIVATEFINDING', sheet)

    def test_local_readings_are_rendered_with_their_revision(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', annotations=[
                {'id': 'read-1', 'node': 'peer-node', 'at': '2026-11-20',
                 'body': 'LOCALREADING', 'on_revision': 'abc1234'}])])
            site = build(root)
            sheet = (site / 'skills/alpha.md').read_text(encoding='utf-8')
            self.assertIn('## Local readings', sheet)
            self.assertIn('LOCALREADING', sheet)
            self.assertIn('on revision abc1234', sheet)

    def test_empty_state_lists_no_sheets(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='plain', review_status='approved')])
            site = build(root)
            page = (site / 'skills/index.html').read_text(encoding='utf-8')
            self.assertIn('No skill records yet', page)
            index = json.loads((site / 'skills/index.json').read_text(encoding='utf-8'))
            self.assertEqual(index['sheets'], [])

    def test_markdown_is_escaped(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', title='Skill **with** markup',
                                  summary='Run `x` then [y]')])
            site = build(root)
            sheet = (site / 'skills/alpha.md').read_text(encoding='utf-8')
            self.assertIn(r'Skill \*\*with\*\* markup', sheet)
            self.assertIn(r'Run \`x\` then \[y\]', sheet)

    def test_sheet_page_has_one_h1_and_marks_the_nav_entry(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            site = build(root)
            page = (site / 'skills/alpha.html').read_text(encoding='utf-8')
            self.assertEqual(len(re.findall(r'<h1[ >]', page)), 1)
            self.assertIn('aria-current="page"', page)
            self.assertIn('href="../skills/index.html"', page)

    def test_llms_txt_points_at_the_skill_index(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            site = build(root)
            text = (site / 'llms.txt').read_text(encoding='utf-8')
            self.assertIn('skills/index.json', text)
            self.assertIn('not a package', text)
            self.assertIn('Nothing there is installable', text)


class TestSkillRevisionWarning(unittest.TestCase):
    """An unpinned skill can still be published; the warning asks for the revision."""

    def test_unpinned_skill_warns(self):
        _errors, warnings = validate_record(skill(
            sources=[{'url': 'https://example.org/skills'}]))
        self.assertTrue(any('pin the revision' in w for w in warnings), warnings)

    def test_pinned_skill_does_not_warn(self):
        _errors, warnings = validate_record(skill())
        self.assertFalse(any('pin the revision' in w for w in warnings), warnings)

    def test_a_non_skill_record_is_not_asked_for_a_revision(self):
        _errors, warnings = validate_record(record(
            sources=[{'url': 'https://example.org/article'}]))
        self.assertFalse(any('pin the revision' in w for w in warnings), warnings)

    def test_skill_without_sources_is_not_asked_for_a_revision(self):
        _errors, warnings = validate_record(skill(sources=[]))
        self.assertFalse(any('pin the revision' in w for w in warnings), warnings)

    def test_tree_reports_the_warning_with_the_path(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha', sources=[{'url': 'https://example.org/s'}])])
            errors, warnings = validate_tree(root)
            self.assertEqual(errors, [])
            self.assertTrue(any('knowledge/alpha.json' in w and 'pin the revision' in w
                                for w in warnings), warnings)
