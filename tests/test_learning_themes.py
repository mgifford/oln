import json, pathlib, tempfile, unittest

from core.build import build
from core.model import ROOT
from tests.support import node, record

CONFIG = ROOT / 'config' / 'learning-themes.json'


@unittest.skipUnless(CONFIG.is_file(), 'this node has no collaboration themes')
class TestLearningCollaboration(unittest.TestCase):
    def build_site(self, config):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = node(temporary.name, [
            record(id='alpha', title='Alpha resource', summary='Alpha summary.',
                   review_status='approved'),
            record(id='question-one', type='question', title='A test question',
                   summary='Question summary.', question_status='open',
                   review_status='approved'),
        ])
        (root / 'config').mkdir(exist_ok=True)
        (root / 'config/learning-themes.json').write_text(json.dumps(config), encoding='utf-8')
        build(root)
        return (root / 'site/learning.html').read_text(encoding='utf-8')

    def test_themes_render_as_semantic_html_and_a_supplementary_svg(self):
        page = self.build_site({
            'perspective_note': 'A test perspective.',
            'themes': [{
                'id': 'testing',
                'label': 'Test theme',
                'description': 'A theme description.',
                'resources': [
                    {'record': 'alpha'},
                    {'label': 'External standard', 'url': 'https://example.org/standard'},
                ],
                'questions': ['question-one'],
            }],
            'emerging': ['New interests', 'New contributors'],
        })
        self.assertIn('Where we could learn together', page)
        self.assertIn('Test theme', page)
        self.assertIn('A theme description.', page)
        self.assertIn('href="records/alpha/index.html"', page)
        self.assertIn('Alpha resource', page)
        self.assertIn('href="https://example.org/standard"', page)
        self.assertIn('href="records/question-one/index.html"', page)
        self.assertIn('A test perspective.', page)
        self.assertIn('New interests', page)
        self.assertIn('aria-hidden="true"', page)
        self.assertIn('<svg', page)
        svg = page.split('<svg', 1)[1].split('</svg>', 1)[0]
        self.assertNotIn('<a ', svg)
        self.assertNotIn('tabindex=', svg)

    def test_labels_come_from_the_config_and_records(self):
        page = self.build_site({
            'themes': [{
                'id': 'testing',
                'label': 'First label',
                'description': 'Description.',
                'resources': [{'record': 'alpha'}],
            }],
        })
        self.assertIn('First label', page)
        second = self.build_site({
            'themes': [{
                'id': 'testing',
                'label': 'Second label',
                'description': 'Description.',
                'resources': [{'record': 'alpha'}],
            }],
        })
        self.assertIn('Second label', second)
        self.assertNotIn('First label', second)


if __name__ == '__main__':
    unittest.main()
