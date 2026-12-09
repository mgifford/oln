"""Regression checks for the user-personalization review fixes (2026-12-09)."""
import pathlib, tempfile, unittest

from core.build import THEME_CONTROL, build
from tests.support import node, record


def _contrast(foreground, background):
    """WCAG 2.x contrast ratio for two hex colours."""
    def luminance(value):
        value = value.lstrip("#")
        channels = [int(value[index:index + 2], 16) / 255 for index in (0, 2, 4)]
        linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
                  for c in channels]
        return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]
    first, second = luminance(foreground), luminance(background)
    high, low = max(first, second), min(first, second)
    return (high + 0.05) / (low + 0.05)


class TestPersonalizationFixes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        root = node(cls._tmp.name, [record(id='alpha', title='Alpha',
                                           review_status='approved')])
        build(root)
        cls.site = pathlib.Path(cls._tmp.name) / 'site'
        cls.index = (cls.site / 'index.html').read_text(encoding='utf-8')
        cls.api = (cls.site / 'api/index.html').read_text(encoding='utf-8')

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_print_resets_theme_tokens_and_color_scheme(self):
        """Printing from dark mode must not keep light-on-dark text tokens."""
        self.assertIn('@media print{', self.index)
        self.assertIn('color-scheme:light!important', self.index)
        self.assertIn(':root,:root[data-theme],:root:not([data-theme="light"])',
                      self.index)
        for token in ('--bg:#fff', '--surface:#fff', '--text:#000', '--muted:#333',
                      '--on-accent:#fff'):
            self.assertIn(token, self.index)

    def test_print_palette_meets_aa(self):
        for foreground, background in (
                ('#000000', '#FFFFFF'),  # body text
                ('#333333', '#FFFFFF'),  # muted text
                ('#FFFFFF', '#000000'),  # button text
                ('#302200', '#FFE6A0'),  # mark
                ('#664200', '#FFF4D9')):  # warning
            self.assertGreaterEqual(_contrast(foreground, background), 4.5,
                                    f'{foreground} on {background}')

    def test_reduced_motion_has_no_universal_reset(self):
        self.assertNotIn('transition-duration:.01ms', self.index)
        self.assertNotIn('animation-duration:.01ms', self.index)
        self.assertIn('@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}',
                      self.index)

    def test_forced_colors_marks_the_current_page_without_colour(self):
        self.assertIn('@media (forced-colors:active){.site-nav a[aria-current="page"]',
                      self.index)
        self.assertIn('text-decoration:underline', self.index)

    def test_contrast_preferences_are_handled(self):
        self.assertIn('@media (prefers-contrast:less)', self.index)
        self.assertIn('@media (prefers-contrast:custom)', self.index)
        self.assertIn('--bg:Canvas', self.index)

    def test_home_search_collapses_at_narrow_width(self):
        self.assertIn('@media (max-width:36rem){.home-search{grid-template-columns:1fr',
                      self.index)
        self.assertIn('.home-search button{padding-inline:.8rem}', self.index)

    def test_api_table_is_a_focusable_scroll_region(self):
        self.assertIn('class="table-scroll"', self.api)
        self.assertIn('role="region" aria-label="MCP tools table" tabindex="0"', self.api)
        self.assertIn('.table-scroll{max-width:100%;overflow-x:auto}', self.index)

    @unittest.skipUnless(THEME_CONTROL, 'this node does not ship the design kit')
    def test_theme_control_explains_persistence_and_announces_results(self):
        self.assertIn('Changes are saved on this device.', self.index)
        self.assertIn("message('Theme saved on this device.'", self.index)
        self.assertIn("message('Theme reset to follow your device setting.'", self.index)
        self.assertIn("message('Theme applied for this page but could not be saved.'",
                      self.index)
        self.assertIn('Theme reset for this page, but the saved preference could not be cleared.',
                      self.index)

    @unittest.skipUnless(THEME_CONTROL, 'this node does not ship the design kit')
    def test_system_mode_is_css_driven(self):
        head = self.index.split('</head>', 1)[0]
        self.assertNotIn('root.style.colorScheme', head)
        self.assertIn("if (mode === 'light' || mode === 'dark') root.dataset.theme = mode;",
                      head)
        self.assertIn("removeAttribute('data-theme')", self.index)
        self.assertIn('localStorage.removeItem(KEY)', self.index)

    @unittest.skipUnless(THEME_CONTROL, 'this node does not ship the design kit')
    def test_shared_storage_key_is_kept_for_other_projects(self):
        # The kit documents `oln.theme` as a deliberate shared key across the
        # other projects on this origin; do not silently fork it.
        self.assertIn("KEY = 'oln.theme'", self.index)
        self.assertNotIn("oln.theme.v1", self.index)


if __name__ == '__main__':
    unittest.main()
