import json, tempfile, unittest

from core.build import build
from core.cli import main
from tests.support import node, record


def node_with_scopes(directory):
    return node(directory, [
        record(id='pub', title='Public record', visibility='public', review_status='approved'),
        record(id='team', title='Team record', visibility='team', review_status='approved'),
        record(id='priv', title='Private record', visibility='private', review_status='approved'),
        record(id='team-pending', title='Team pending', visibility='team',
               review_status='pending'),
    ])


class TestAudienceBuilds(unittest.TestCase):
    def test_public_build_excludes_team_and_private(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            exported = json.loads((root / 'site/resources.json').read_text())
            self.assertEqual([r['id'] for r in exported], ['pub'])
            self.assertNotIn('Team record', html)
            self.assertNotIn('Private record', html)

    def test_team_build_includes_team_only_approved(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            build(root, audience='team')
            out = root / 'local/build/team'
            exported = json.loads((out / 'resources.json').read_text())
            self.assertEqual(sorted(r['id'] for r in exported), ['pub', 'team'])
            self.assertIn('Team view', (out / 'index.html').read_text(encoding='utf-8'))

    def test_private_build_includes_everything(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            build(root, audience='private')
            exported = json.loads((root / 'local/build/private/resources.json').read_text())
            self.assertEqual(sorted(r['id'] for r in exported), ['priv', 'pub', 'team'])
            self.assertIn('Never publish', (root / 'local/build/private/index.html')
                          .read_text(encoding='utf-8'))

    def test_non_public_build_refuses_site_directory(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            with self.assertRaises(ValueError):
                build(root, audience='team', out=root / 'site')

    def test_federation_manifest_is_public_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            build(root)
            self.assertTrue((root / 'site/federation.json').exists())
            build(root, audience='team')
            self.assertFalse((root / 'local/build/team/federation.json').exists())

    def test_preview_includes_pending_public_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            build(root, preview=True)
            exported = json.loads((root / 'preview/resources.json').read_text()) \
                if (root / 'preview/resources.json').exists() else None
            html = (root / 'preview/index.html').read_text(encoding='utf-8')
            self.assertIn('Public record', html)
            self.assertNotIn('Team pending', html)


class TestCommand(unittest.TestCase):
    def test_cli_builds_team_audience(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            self.assertEqual(main(['--root', str(root), 'build', '--audience', 'team']), 0)
            self.assertTrue((root / 'local/build/team/index.html').exists())

    def test_cli_refuses_site_dir_for_team(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            self.assertEqual(main(['--root', str(root), 'build', '--audience', 'team',
                                   '--out', str(root / 'site')]), 2)

    def test_invalid_audience_rejected_by_parser(self):
        with tempfile.TemporaryDirectory() as d:
            root = node_with_scopes(d)
            with self.assertRaises(SystemExit):
                main(['--root', str(root), 'build', '--audience', 'partners'])


if __name__ == '__main__':
    unittest.main()
