import json, pathlib, subprocess, sys, tempfile, unittest

from core.model import ROOT, load
from core.template import export_template

IS_TEMPLATE = load(ROOT / 'config/node.json').get('id') == 'example-node'


class TestExport(unittest.TestCase):
    def test_structure_and_blank_identity(self):
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d) / 'template'
            export_template(ROOT, out)
            self.assertTrue((out / 'core/build.py').exists())
            self.assertTrue((out / 'schemas/record.schema.json').exists())
            self.assertTrue((out / 'tests/test_build.py').exists())
            self.assertTrue((out / 'governance/GOVERNANCE.md').exists())
            config = json.loads((out / 'config/node.json').read_text())
            self.assertEqual(config['id'], 'example-node')
            self.assertEqual(config['repository'], '')
            self.assertEqual(json.loads((out / 'config/sources.json').read_text()), [])

    def test_prior_lessons_survive_export(self):
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d) / 'template'
            export_template(ROOT, out)
            for node in (ROOT, out):
                with self.subTest(node=node):
                    text = ' '.join((node / 'AGENTS.md').read_text(encoding='utf-8').split())
                    for requirement in ('Before starting work', 'HANDOVER.md', 'docs/audit/',
                                        'docs/adr/', 'current decisions', 'cite the lesson',
                                        'decision or check', 'none applies'):
                        self.assertIn(requirement, text)
                    self.assertTrue((node / 'docs/adr').is_dir())

    def test_personal_content_is_not_copied(self):
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d) / 'template'
            export_template(ROOT, out)
            self.assertEqual(list((out / 'knowledge').glob('*.json')), [])
            self.assertFalse((out / 'reports').exists())
            self.assertFalse((out / 'docs/audit').exists())
            self.assertFalse((out / 'local').exists())
            self.assertEqual(list((out / 'media').glob('*.png')), [])
            # Build the strings rather than writing them, so this file does not contain them.
            forbidden = ['mgif' + 'ford', 'EHR' + 'con', 'ehr' + 'con26']
            for path in out.rglob('*'):
                if path.is_file() and path.suffix in ('.py', '.md', '.json', '.yml'):
                    text = path.read_text(encoding='utf-8', errors='replace')
                    for marker in forbidden:
                        self.assertNotIn(marker, text, path)

    def test_refuses_to_export_inside_the_node(self):
        with self.assertRaises(ValueError):
            export_template(ROOT, ROOT / 'template-export')

    def test_refuses_a_non_empty_target_without_force(self):
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d) / 'template'
            out.mkdir()
            (out / 'existing.txt').write_text('x')
            with self.assertRaises(ValueError):
                export_template(ROOT, out)
            export_template(ROOT, out, force=True)
            self.assertTrue((out / 'core/build.py').exists())


@unittest.skipIf(IS_TEMPLATE, 'this node is itself a template; nested export would recurse')
class TestExportedTemplateRuns(unittest.TestCase):
    def test_exported_node_passes_its_own_tests_and_builds(self):
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d) / 'template'
            export_template(ROOT, out)
            tests = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests'],
                                   cwd=out, capture_output=True, text=True, timeout=300)
            self.assertEqual(tests.returncode, 0, tests.stderr[-2000:])
            self.assertIn('OK', tests.stderr)
            validate = subprocess.run([sys.executable, 'scripts/oln.py', 'validate'],
                                       cwd=out, capture_output=True, text=True, timeout=120)
            self.assertEqual(validate.returncode, 0, validate.stderr)
            build = subprocess.run([sys.executable, 'scripts/oln.py', 'build'],
                                    cwd=out, capture_output=True, text=True, timeout=120)
            self.assertEqual(build.returncode, 0, build.stderr)
            self.assertTrue((out / 'site/index.html').exists())


if __name__ == '__main__':
    unittest.main()
