import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {'idea', 'methodology-adapted', 'code-adapted', 'code-reused', 'independent',
              'reciprocal'}


class AttributionTests(unittest.TestCase):
    def setUp(self):
        path = ROOT / 'config/attribution.json'
        if not path.exists():
            self.skipTest('this exported node has no attribution register')
        self.register = json.loads(path.read_text(encoding='utf-8'))
        if not self.register.get('upstreams'):
            self.skipTest('this exported node has no external attribution entries')

    def test_upstreams_are_pinned_and_licensing_is_recorded(self):
        for upstream in self.register['upstreams']:
            self.assertRegex(upstream['revision'], r'^[a-f0-9]{40}$')
            self.assertIn(upstream['license'], ('MIT', 'none-declared'))
            self.assertIn('Dan Goodwin', upstream['copyright'])
            if upstream['license'] == 'MIT':
                self.assertIn(upstream['revision'], upstream['license_url'])
            else:
                self.assertEqual(upstream['license_url'], '')
                self.assertIn('permission', upstream['note'].lower())

    def test_every_entry_is_categorised_and_named(self):
        upstreams = {item['id'] for item in self.register['upstreams']}
        seen = set()
        for entry in self.register['entries']:
            self.assertIn(entry['category'], CATEGORIES)
            self.assertNotIn(entry['id'], seen)
            seen.add(entry['id'])
            if entry['category'] != 'independent':
                self.assertIn(entry.get('upstream'), upstreams)
                self.assertTrue(entry.get('upstream_files') or entry['category'] == 'reciprocal')
            else:
                self.assertNotIn('upstream', entry)
            self.assertTrue(entry.get('nature'))
            for path in entry.get('oln_files') or []:
                self.assertTrue((ROOT / path).exists(), f'{entry["id"]} names missing {path}')

    def test_code_reuse_would_need_a_notice(self):
        reused = [entry for entry in self.register['entries']
                  if entry['category'] in ('code-adapted', 'code-reused')]
        notices = (ROOT / 'THIRD-PARTY-NOTICES.md').read_text(encoding='utf-8')
        for entry in reused:
            self.assertTrue(entry.get('code_reused') or entry['category'] == 'code-adapted')
            self.assertIn('MIT License', notices)
            self.assertIn('Copyright (c) 2026 Dan Goodwin', notices)

    def test_a_project_without_a_licence_has_no_reused_code(self):
        no_licence = {item['id'] for item in self.register['upstreams']
                      if item['license'] == 'none-declared'}
        self.assertIn('mcp-dojo', no_licence)
        for entry in self.register['entries']:
            if entry.get('upstream') in no_licence:
                self.assertNotIn(entry['category'], ('code-adapted', 'code-reused'))
                self.assertFalse(entry.get('code_reused'))

    def test_independent_work_is_not_attributed(self):
        independent = [entry for entry in self.register['entries']
                       if entry['category'] == 'independent']
        self.assertTrue(independent)
        text = json.dumps(independent).lower()
        self.assertIn('not attributed', text)
        self.assertNotIn('"upstream":', text)

    def test_upstream_revision_is_the_one_recorded_in_the_fixture(self):
        revision = self.register['upstreams'][0]['revision']
        readme = (ROOT / 'tests/fixtures/research-archive-example/README.md').read_text(
            encoding='utf-8')
        self.assertIn(revision, readme)

    def test_notice_keeps_the_full_mit_permission(self):
        notices = (ROOT / 'THIRD-PARTY-NOTICES.md').read_text(encoding='utf-8')
        self.assertIn('Permission is hereby granted', notices)
        self.assertIn('THE SOFTWARE IS PROVIDED "AS IS"', notices)


if __name__ == '__main__':
    unittest.main()
