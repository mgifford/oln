import hashlib, json, pathlib, tempfile, unittest

from core.cli import main
from core.model import ROOT
from core.sync import (apply_update, build_release, compare, is_protected, is_shared,
                       status, write_release)
from tests.support import node, record


def make_release(directory, files, version='9.9.9'):
    root = pathlib.Path(directory)
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
    manifest = {
        'schema_version': 1,
        'version': version,
        'files': {relative: hashlib.sha256(content.encode('utf-8')).hexdigest()
                  for relative, content in files.items()},
    }
    (root / 'release.json').write_text(json.dumps(manifest), encoding='utf-8')
    return root


class TestRelease(unittest.TestCase):
    def test_release_covers_shared_software_only(self):
        release = build_release(ROOT, '1.2.3')
        self.assertIn('core/build.py', release['files'])
        self.assertIn('VERSION', release['files'])
        self.assertNotIn('knowledge/axe.json', release['files'])
        self.assertNotIn('config/node.json', release['files'])

    def test_protected_paths_are_named(self):
        self.assertTrue(is_protected('knowledge/x.json'))
        self.assertTrue(is_protected('config/node.json'))
        self.assertTrue(is_protected('README.md'))
        self.assertTrue(is_protected('docs/adr/0001-x.md'))
        self.assertFalse(is_protected('core/build.py'))
        self.assertFalse(is_protected('docs/PRINCIPLES.md'))


class TestCompareAndApply(unittest.TestCase):
    def test_compare_reports_new_update_and_same(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            (root / 'core').mkdir()
            (root / 'core/build.py').write_text('old', encoding='utf-8')
            release = make_release(pathlib.Path(d) / 'release', {
                'core/build.py': 'new',
                'core/extra.py': 'added',
                'core/same.py': 'same',
            })
            (root / 'core/same.py').write_text('same', encoding='utf-8')
            plan = compare(root, release)
            self.assertEqual(dict(plan['changed']),
                             {'core/build.py': 'update', 'core/extra.py': 'new'})
            self.assertEqual(plan['same'], ['core/same.py'])

    def test_apply_writes_and_backs_up(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            (root / 'core').mkdir()
            (root / 'core/build.py').write_text('old', encoding='utf-8')
            release = make_release(pathlib.Path(d) / 'release', {'core/build.py': 'new'})
            result = apply_update(root, release)
            self.assertEqual((root / 'core/build.py').read_text(encoding='utf-8'), 'new')
            backup = pathlib.Path(result['backup']) / 'core/build.py'
            self.assertEqual(backup.read_text(encoding='utf-8'), 'old')

    def test_protected_paths_are_never_written(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node', [record(id='keep')])
            release = make_release(pathlib.Path(d) / 'release', {
                'knowledge/keep.json': '{"tampered": true}',
                'config/node.json': '{"tampered": true}',
                'core/build.py': 'new',
            })
            plan = compare(root, release)
            self.assertIn('knowledge/keep.json', plan['protected'])
            apply_update(root, release)
            saved = json.loads((root / 'knowledge/keep.json').read_text())
            self.assertEqual(saved['id'], 'keep')
            self.assertEqual((root / 'core/build.py').read_text(encoding='utf-8'), 'new')

    def test_paths_outside_the_shared_software_are_never_written(self):
        with tempfile.TemporaryDirectory() as d:
            base = pathlib.Path(d)
            root = node(base / 'a' / 'node')
            release = make_release(base / 'b' / 'release', {
                '.git/hooks/pre-commit': '#!/bin/sh\n',
                '../escaped.txt': 'outside the node',
                'docs/TECHNICAL.md': 'node-owned documentation',
                'core/build.py': 'new',
            })
            plan = compare(root, release)
            self.assertEqual(plan['outside'], ['../escaped.txt', '.git/hooks/pre-commit',
                                               'docs/TECHNICAL.md'])
            apply_update(root, release)
            self.assertFalse((root / '.git/hooks/pre-commit').exists())
            self.assertFalse((base / 'a' / 'escaped.txt').exists())
            self.assertFalse((root / 'docs/TECHNICAL.md').exists())
            self.assertEqual((root / 'core/build.py').read_text(encoding='utf-8'), 'new')

    def test_shared_paths_are_relative_and_inside_shared_software(self):
        self.assertTrue(is_shared('core/build.py'))
        self.assertTrue(is_shared('VERSION'))
        for path in ('/etc/passwd', '../core/x.py', 'core/../../x.py', 'core\\x.py', 'core',
                     '.git/hooks/pre-commit', 'docs/TECHNICAL.md'):
            self.assertFalse(is_shared(path), path)

    def test_applying_records_the_installed_release(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            release = make_release(pathlib.Path(d) / 'release', {'core/build.py': 'new'},
                                   version='9.9.9')
            apply_update(root, release)
            report = status(root)
            self.assertEqual(report['release'], '9.9.9')
            self.assertEqual(report['diverged'], [])

    def test_a_tampered_release_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            release = make_release(pathlib.Path(d) / 'release', {'core/build.py': 'new'})
            (release / 'core/build.py').write_text('changed after packaging', encoding='utf-8')
            plan = compare(root, release)
            self.assertEqual(plan['invalid'], ['core/build.py'])
            with self.assertRaises(ValueError):
                apply_update(root, release)

    def test_a_missing_release_file_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            release = make_release(pathlib.Path(d) / 'release', {'core/build.py': 'new'})
            (release / 'core/build.py').unlink()
            plan = compare(root, release)
            self.assertEqual(plan['missing'], ['core/build.py'])
            with self.assertRaises(ValueError):
                apply_update(root, release)

    def test_status_reports_divergence(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            (root / 'core').mkdir()
            (root / 'core/build.py').write_text('old', encoding='utf-8')
            (root / 'VERSION').write_text('0.1.0\n', encoding='utf-8')
            write_release(root, '0.1.0')
            self.assertEqual(status(root)['diverged'], [])
            (root / 'core/build.py').write_text('locally edited', encoding='utf-8')
            self.assertEqual(status(root)['diverged'], ['core/build.py'])


class TestCommand(unittest.TestCase):
    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            release = make_release(pathlib.Path(d) / 'release', {'core/build.py': 'new'})
            self.assertEqual(main(['--root', str(root), 'software-update',
                                   '--from', str(release)]), 0)
            self.assertFalse((root / 'core/build.py').exists())

    def test_apply_flag_writes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'node')
            release = make_release(pathlib.Path(d) / 'release',
                                   {'core/build.py': 'new', 'VERSION': '9.9.9\n'})
            self.assertEqual(main(['--root', str(root), 'software-update',
                                   '--from', str(release), '--apply']), 0)
            self.assertEqual((root / 'core/build.py').read_text(encoding='utf-8'), 'new')
            self.assertEqual((root / 'VERSION').read_text(encoding='utf-8'), '9.9.9\n')


if __name__ == '__main__':
    unittest.main()
