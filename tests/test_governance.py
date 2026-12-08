import pathlib, tempfile, unittest

from core.build import build
from core.mdtext import markdown_to_html
from core.model import ROOT
from tests.support import node, record


class TestMarkdown(unittest.TestCase):
    def test_document_subset(self):
        html = markdown_to_html(
            '# Title\n\nIntro **bold** and `code`.\n\n## Part\n\n- one\n  continued\n- two\n')
        self.assertNotIn('<h1>', html)
        self.assertIn('<p>Intro <strong>bold</strong> and <code>code</code>.</p>', html)
        self.assertIn('<h2>Part</h2>', html)
        self.assertIn('<ul><li>one continued</li><li>two</li></ul>', html)

    def test_html_is_escaped(self):
        html = markdown_to_html('<script>alert(1)</script>')
        self.assertNotIn('<script>', html)
        self.assertIn('&lt;script&gt;', html)


class TestGovernancePage(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = node(self.temporary.name,
                    [record(id='alpha', title='Alpha', review_status='approved')])
        (root / 'governance').mkdir()
        (root / 'governance' / 'GOVERNANCE.md').write_text(
            (ROOT / 'governance' / 'GOVERNANCE.md').read_text(encoding='utf-8'),
            encoding='utf-8')
        self.site = build(root)

    def test_page_renders_the_governance_file(self):
        page = (self.site / 'governance.html').read_text(encoding='utf-8')
        self.assertIn('<h1>Governance</h1>', page)
        self.assertIn('<h2>Ownership</h2>', page)
        self.assertIn('<code>config/ownership.json</code>', page)
        self.assertIn("one person's public record", page)
        self.assertIn('governance/GOVERNANCE.md</a> in the repository (external)', page)

    def test_navigation_links_are_internal_and_the_repository_is_an_icon(self):
        index = (self.site / 'index.html').read_text(encoding='utf-8')
        navigation = index.split('<nav class="site-nav"', 1)[1].split('</nav>', 1)[0]
        self.assertNotIn('Governance', navigation)
        self.assertIn('Governance and review', index)
        self.assertNotIn('blob/main/governance/GOVERNANCE.md">Governance</a>', index)
        self.assertIn('class="repo-link"', index)
        self.assertIn('aria-label="Repository on GitHub (external site, opens in a new tab)"',
                      index)
        self.assertIn('href="https://example.org/node"',
                      index[index.index('class="repo-link"'):])
        page = (self.site / 'governance.html').read_text(encoding='utf-8')
        self.assertIn('<a href="governance.html" aria-current="page">Governance and review</a>',
                      page)

    def test_governance_is_in_the_sitemap(self):
        sitemap = (self.site / 'sitemap.xml').read_text(encoding='utf-8')
        self.assertIn('https://example.org/governance.html', sitemap)


if __name__ == '__main__':
    unittest.main()
