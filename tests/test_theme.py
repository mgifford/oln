import pathlib, tempfile, unittest

from core.build import THEME_CONTROL, build
from tests.support import node, record


@unittest.skipUnless(THEME_CONTROL, 'this node does not ship the design kit')
class TestThemeControl(unittest.TestCase):
    """The System/Light/Dark control is present, labelled and applied before paint."""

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

    def test_the_control_is_a_labelled_disclosure(self):
        index = self.build_site()['index.html']
        self.assertIn('id="theme-trigger"', index)
        self.assertIn('aria-expanded="false"', index)
        self.assertIn('aria-controls="theme-panel"', index)
        self.assertIn('<legend>Light or dark mode</legend>', index)
        self.assertIn('>Theme: System<', index)
        for value in ('system', 'light', 'dark'):
            self.assertIn(f'value="{value}"', index)

    def test_the_preference_has_its_own_key_and_is_applied_before_paint(self):
        index = self.build_site()['index.html']
        head = index.split('</head>', 1)[0]
        self.assertIn("localStorage.getItem('oln.theme')", head)
        self.assertIn('dataset.themeMode', head)
        self.assertIn('root.dataset.theme = resolved', head)
        self.assertIn('root.style.colorScheme = resolved', head)
        self.assertLess(head.index('oln.theme'), head.index('<style>'))
        self.assertIn('name="color-scheme" content="light dark"', index)
        self.assertIn("localStorage.getItem('oln.theme')", index)
        self.assertIn("localStorage.setItem('oln.theme'", index)
        self.assertIn('root.dataset.theme = resolved', index)
        self.assertIn("trigger.setAttribute('aria-label'", index)

    def test_the_script_reveals_the_control_only_when_it_works(self):
        index = self.build_site()['index.html']
        self.assertIn('control.hidden = false', index)
        self.assertIn("trigger.addEventListener('click'", index)
        self.assertIn("e.key === 'Escape'", index)


if __name__ == '__main__':
    unittest.main()
