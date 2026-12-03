import json, pathlib, tempfile, unittest

from core.cli import main
from core.surfaces import coverage, record_roles, render, summary
from tests.support import node, record


def project(**overrides):
    base = record(type='project', title='A project', review_status='approved',
                  summary='A project summary.',
                  sources=[{'url': 'https://github.com/example/project',
                            'role': 'repository',
                            'position': 'The project repository.'}])
    base.update(overrides)
    return base


class TestRoles(unittest.TestCase):
    def test_roles_are_grouped_by_source(self):
        roles = record_roles(project(sources=[
            {'url': 'https://github.com/example/project', 'role': 'repository'},
            {'url': 'https://example.org/api', 'role': 'api'},
        ]))
        self.assertEqual(len(roles['repository']), 1)
        self.assertEqual(len(roles['api']), 1)
        self.assertEqual(roles['mcp'], [])

    def test_unknown_role_is_ignored(self):
        roles = record_roles(project(sources=[
            {'url': 'https://example.org/x', 'role': 'not-a-role'}]))
        self.assertFalse(any(roles.values()))

    def test_untyped_source_is_a_citation_not_a_surface(self):
        roles = record_roles(project(sources=[{'url': 'https://example.org/paper'}]))
        self.assertFalse(any(roles.values()))


class TestCoverage(unittest.TestCase):
    def test_project_without_repository_is_a_gap(self):
        entries = coverage([project(sources=[
            {'url': 'https://example.org/paper', 'position': 'A paper.'}])])
        self.assertEqual(entries[0]['missing'], ['repository'])

    def test_project_with_repository_has_no_gap(self):
        entries = coverage([project()])
        self.assertEqual(entries[0]['missing'], [])
        self.assertEqual(entries[0]['roles'], ['repository'])

    def test_skill_without_skills_role_is_a_gap(self):
        entries = coverage([project(type='skill', title='A collection',
                                    sources=[{'url': 'https://github.com/example/skills',
                                              'role': 'repository'}])])
        self.assertEqual(entries[0]['missing'], ['skills'])

    def test_resource_is_not_asked_for_a_surface(self):
        entries = coverage([project(type='resource', sources=[])])
        self.assertEqual(entries[0]['missing'], [])

    def test_summary_counts_roles_and_gaps(self):
        counts = summary(coverage([
            project(id='a'),
            project(id='b', sources=[]),
            project(id='c', sources=[{'url': 'https://example.org/x', 'role': 'api'}]),
        ]))
        self.assertEqual(counts['records'], 3)
        self.assertEqual(counts['with_surface'], 2)
        self.assertEqual(counts['without_surface'], 1)
        self.assertEqual(counts['role_totals']['repository'], 1)
        self.assertEqual(counts['role_totals']['api'], 1)
        self.assertEqual(counts['gaps'], 2)


class TestRender(unittest.TestCase):
    def test_table_marks_roles_and_gaps(self):
        text = render(coverage([project(id='a'), project(id='b', sources=[])]))
        self.assertIn('record', text)
        self.assertIn('repo', text)
        self.assertIn('yes', text)
        self.assertIn('missing: repository', text)

    def test_empty_state(self):
        self.assertIn('no record names a role', render([]))


class TestCli(unittest.TestCase):
    def test_reports_and_writes_json(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [project(id='a')])
            out = d + '/surfaces.json'
            import contextlib, io
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                code = main(['--root', str(root), 'surfaces', '--json', out])
            self.assertEqual(code, 0)
            self.assertIn('repo', buffer.getvalue())
            data = json.loads(pathlib.Path(out).read_text(encoding='utf-8'))
            self.assertEqual(data['kind'], 'surface-coverage')
            self.assertEqual(data['records'][0]['roles'], ['repository'])
