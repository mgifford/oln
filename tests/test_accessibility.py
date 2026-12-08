import pathlib, shutil, tempfile, unittest

from core.build import build
from core.model import ROOT
from tests.support import node, record

POLICY = ROOT / 'docs' / 'ACCESSIBILITY.md'


@unittest.skipUnless(POLICY.is_file(), 'this node has no accessibility policy')
class TestAccessibilityPolicy(unittest.TestCase):
    def test_public_page_states_the_target_and_limits(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [record(id='alpha', review_status='approved',
                                           title='Alpha', summary='Alpha summary.')])
            (root / 'docs').mkdir()
            shutil.copyfile(POLICY, root / 'docs/ACCESSIBILITY.md')
            build(root)
            page = (root / 'site/accessibility.html').read_text(encoding='utf-8')
            self.assertIn('<h1>Accessibility</h1>', page)
            self.assertIn('WCAG 2.2 Level', page)
            self.assertIn('Level AAA', page)
            self.assertIn('ATAG 2.0', page)
            self.assertIn('Web Sustainability Guidelines', page)
            self.assertIn('not a conformance claim', page)
            self.assertIn('4.1.1 Parsing', page)

    def test_footer_links_the_policy_and_it_is_in_the_sitemap(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [record(id='alpha', review_status='approved')])
            build(root)
            index = (root / 'site/index.html').read_text(encoding='utf-8')
            footer = index.split('<footer class="site-footer">', 1)[1]
            self.assertIn('accessibility.html', footer)
            sitemap = (root / 'site/sitemap.xml').read_text(encoding='utf-8')
            self.assertIn('https://example.org/accessibility.html', sitemap)


if __name__ == '__main__':
    unittest.main()
