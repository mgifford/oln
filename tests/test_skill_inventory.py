import json, tempfile, unittest
from unittest import mock

from core.cli import main
from core.skill_inventory import (inventory_collection, inventory_record, parse_front_matter,
                                  select_records, skill_entry, skill_paths, write_inventories)
from tests.support import node, record

FRONT_MATTER = '''---
name: a11y-test
description: "Use when you need to run real accessibility tests — Playwright and axe."
license: Apache-2.0
compatibility: Claude Code-compatible
metadata:
  author: zivtech
  version: "1.4.0"
---

# Accessibility Testing Skill
'''


def skill(**overrides):
    base = record(
        type='skill', title='Accessibility skills', review_status='approved',
        summary='A collection.', topics=['testing'],
        sources=[{'url': 'https://github.com/example/skills',
                  'title': 'example/skills',
                  'position': 'Publishes skills.', 'revision': 'abc1234'}],
        captured_at='2026-11-01',
        review_history=[{'status': 'approved', 'at': '2026-11-05', 'by': 'A reviewer'}])
    base.update(overrides)
    return base


def tree(*paths):
    return {'tree': [{'type': 'blob', 'path': path} for path in paths]
            + [{'type': 'tree', 'path': 'skills'}]}


def fake_fetcher(tree_body, files):
    def fetch(url, headers=None, **_kwargs):
        if 'git/trees' in url:
            return 200, {}, json.dumps(tree_body).encode()
        for path, text in files.items():
            if url.endswith('/' + path):
                return 200, {}, text.encode()
        return 404, {}, b''
    return fetch


class TestFrontMatter(unittest.TestCase):
    def test_quoted_description_and_metadata(self):
        meta = parse_front_matter(FRONT_MATTER)
        self.assertEqual(meta['name'], 'a11y-test')
        self.assertIn('Playwright and axe', meta['description'])
        self.assertEqual(meta['license'], 'Apache-2.0')
        self.assertEqual(meta['metadata.author'], 'zivtech')
        self.assertEqual(meta['metadata.version'], '1.4.0')
        self.assertEqual(meta['compatibility'], 'Claude Code-compatible')

    def test_block_scalar_description(self):
        text = '---\nname: x\ndescription: >\n  Use when\n  testing.\n---\n'
        self.assertEqual(parse_front_matter(text)['description'], 'Use when testing.')

    def test_no_front_matter_is_empty(self):
        self.assertEqual(parse_front_matter('# Just a heading\n'), {})

    def test_unclosed_front_matter_is_empty(self):
        self.assertEqual(parse_front_matter('---\nname: x\n'), {})

    def test_single_quotes_are_stripped(self):
        self.assertEqual(parse_front_matter("---\nname: 'x'\n---\n")['name'], 'x')


class TestSkillPaths(unittest.TestCase):
    def test_only_blob_skill_files_sorted(self):
        body = json.dumps({'tree': [
            {'type': 'blob', 'path': 'skills/b/SKILL.md'},
            {'type': 'blob', 'path': 'skills/a/SKILL.md'},
            {'type': 'blob', 'path': 'skills/a/README.md'},
            {'type': 'tree', 'path': 'skills/c/SKILL.md'},
        ]}).encode()
        self.assertEqual(skill_paths(body), ['skills/a/SKILL.md', 'skills/b/SKILL.md'])

    def test_bad_json_is_empty(self):
        self.assertEqual(skill_paths(b'not json'), [])


class TestEntry(unittest.TestCase):
    def test_entry_uses_front_matter_and_hashes_content(self):
        entry = skill_entry('skills/a/SKILL.md', FRONT_MATTER.encode())
        self.assertEqual(entry['name'], 'a11y-test')
        self.assertEqual(entry['version'], '1.4.0')
        self.assertEqual(entry['author'], 'zivtech')
        self.assertEqual(len(entry['sha256']), 64)
        self.assertTrue(entry['front_matter'])

    def test_entry_without_front_matter_is_flagged(self):
        entry = skill_entry('ai-workflows/critic/SKILL.md', b'# Critic Workflow\n')
        self.assertFalse(entry['front_matter'])
        self.assertEqual(entry['name'], '')


class TestCollection(unittest.TestCase):
    def test_collection_lists_each_skill(self):
        fetch = fake_fetcher(tree('skills/a/SKILL.md', 'skills/b/SKILL.md'),
                             {'skills/a/SKILL.md': FRONT_MATTER,
                              'skills/b/SKILL.md': '---\nname: b\ndescription: B.\n---\n'})
        collection = inventory_collection('https://github.com/example/skills', 'abc1234', fetch)
        self.assertEqual(collection['skill_count'], 2)
        self.assertEqual([s['name'] for s in collection['skills']], ['a11y-test', 'b'])
        self.assertEqual(collection['revision'], 'abc1234')

    def test_tree_failure_is_an_error(self):
        with self.assertRaises(ValueError):
            inventory_collection('https://github.com/example/skills', 'abc1234',
                                 lambda *a, **k: (500, {}, b''))

    def test_truncated_tree_is_an_error(self):
        fetch = lambda *a, **k: (200, {}, json.dumps(
            {'tree': [], 'truncated': True}).encode())
        with self.assertRaises(ValueError):
            inventory_collection('https://github.com/example/skills', 'abc1234', fetch)

    def test_tree_request_asks_for_a_large_response(self):
        seen = {}

        def fetch(url, headers=None, **kwargs):
            seen.update(kwargs)
            return 200, {}, json.dumps({'tree': []}).encode()

        inventory_collection('https://github.com/example/skills', 'abc1234', fetch)
        self.assertGreaterEqual(seen.get('limit', 0), 1024 * 1024)

    def test_file_failure_is_an_error(self):
        fetch = fake_fetcher(tree('skills/a/SKILL.md'), {})
        with self.assertRaises(ValueError):
            inventory_collection('https://github.com/example/skills', 'abc1234', fetch)


class TestRecordInventory(unittest.TestCase):
    def test_unpinned_collection_is_an_error_not_a_report(self):
        report, errors = inventory_record(skill(sources=[
            {'url': 'https://github.com/example/skills', 'position': 'Publishes.'}]))
        self.assertEqual(report['collections'], [])
        self.assertTrue(any('no revision pinned' in e for e in errors))

    def test_non_github_sources_are_ignored(self):
        report, errors = inventory_record(skill(sources=[
            {'url': 'https://example.org/page', 'position': 'Docs.'}]))
        self.assertEqual((report['collections'], errors), ([], []))

    def test_collection_licence_is_copied_when_known(self):
        fetch = fake_fetcher(tree('skills/a/SKILL.md'),
                             {'skills/a/SKILL.md': FRONT_MATTER})
        report, _errors = inventory_record(
            skill(), licences={'https://github.com/example/skills': 'GPL-3.0'}, fetcher=fetch)
        self.assertEqual(report['collections'][0]['collection_licence'], 'GPL-3.0')


class TestSelection(unittest.TestCase):
    def test_only_approved_public_skills(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha'), skill(id='draft', review_status='pending'),
                            skill(id='hidden', visibility='private'),
                            record(id='other', review_status='approved')])
            records, errors = select_records(root)
            self.assertEqual(errors, [])
            self.assertEqual([r['id'] for _p, r in records], ['alpha'])

    def test_naming_a_pending_record_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='draft', review_status='pending')])
            _records, errors = select_records(root, ['draft'])
            self.assertTrue(any('only approved public' in e for e in errors))


class TestWrite(unittest.TestCase):
    def test_writes_one_report_per_collection(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            fetch = fake_fetcher(tree('skills/a/SKILL.md'),
                                 {'skills/a/SKILL.md': FRONT_MATTER})
            out = tempfile.mkdtemp()
            paths, errors = write_inventories(root, (), out, fetcher=fetch)
            self.assertEqual(errors, [])
            self.assertEqual([p.name for p in paths], ['alpha.json'])
            report = json.loads(paths[0].read_text(encoding='utf-8'))
            self.assertEqual(report['kind'], 'skill-inventory')
            self.assertEqual(report['collections'][0]['skills'][0]['name'], 'a11y-test')

    def test_report_is_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            fetch = fake_fetcher(tree('skills/a/SKILL.md'),
                                 {'skills/a/SKILL.md': FRONT_MATTER})
            first, _ = write_inventories(root, (), tempfile.mkdtemp(), fetcher=fetch)
            second, _ = write_inventories(root, (), tempfile.mkdtemp(), fetcher=fetch)
            self.assertEqual(first[0].read_text(), second[0].read_text())

    def test_cli_reports_what_it_wrote(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [skill(id='alpha')])
            import contextlib, io
            with mock.patch('core.skill_inventory.inventory_collection', return_value={
                    'url': 'https://github.com/example/skills', 'revision': 'abc1234',
                    'skill_count': 1, 'skills': []}):
                buffer = io.StringIO()
                with contextlib.redirect_stdout(buffer):
                    code = main(['--root', str(root), 'skill-inventory',
                                 '--out', str(d)])
            self.assertEqual(code, 0)
            self.assertIn('alpha.json', buffer.getvalue())
            self.assertIn('catalogue, not an adoption', buffer.getvalue())
