import pathlib, tempfile, unittest

from core.build import THEME_CONTROL, build
from tests.support import node, record


@unittest.skipUnless(THEME_CONTROL, 'this node does not ship the design kit')
class TestThemeControl(unittest.TestCase):
    """The System/Light/Dark group is present, labelled and applied before paint."""

    def build_site(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='alpha', title='Alpha', review_status='approved')])
            out = pathlib.Path(d) / 'site'
            build(root, out=out)
            return {page.name: page.read_text(encoding='utf-8')
                    for page in out.rglob('*.html')}

    def test_every_page_offers_the_control_once(self):
        pages = self.build_site()
        self.assertTrue(pages)
        for name, text in pages.items():
            self.assertEqual(text.count('class="theme-control"'), 1, name)

    def test_the_control_is_a_labelled_group_of_three_buttons(self):
        index = self.build_site()['index.html']
        self.assertIn('id="theme-selector"', index)
        self.assertIn('role="group"', index)
        self.assertIn('aria-labelledby="theme-label"', index)
        self.assertIn('id="theme-label">Theme</span>', index)
        self.assertIn('aria-describedby="theme-help"', index)
        self.assertIn('id="theme-help"', index)
        self.assertIn('id="theme-status" role="status"', index)
        self.assertIn('id="theme-warning"', index)
        for value in ('system', 'light', 'dark'):
            self.assertIn(f'data-theme-value="{value}"', index)
        self.assertIn('aria-pressed="false"', index)
        self.assertNotIn('theme-trigger', index)
        self.assertNotIn('theme-panel', index)

    def test_the_preference_has_its_own_key_and_is_applied_before_paint(self):
        index = self.build_site()['index.html']
        head = index.split('</head>', 1)[0]
        self.assertIn("localStorage.getItem('oln.theme')", head)
        self.assertIn('dataset.themeMode', head)
        self.assertIn("if (mode === 'light' || mode === 'dark') root.dataset.theme = mode;", head)
        self.assertLess(head.index('oln.theme'), head.index('<style>'))
        self.assertIn('name="color-scheme" content="light dark"', index)
        self.assertIn("KEY = 'oln.theme'", index)
        self.assertIn('localStorage.setItem(KEY', index)
        self.assertIn("removeAttribute('data-theme')", index)
        self.assertIn('localStorage.removeItem(KEY)', index)
        self.assertIn("button.addEventListener('click'", index)
        self.assertIn("setAttribute('aria-pressed'", index)
        self.assertIn('selector.hidden = false', index)
        self.assertIn("querySelector('#theme-status')", index)
        self.assertIn("querySelector('#theme-warning')", index)


if __name__ == '__main__':
    unittest.main()
