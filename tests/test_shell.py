import pathlib, re, tempfile, unittest

from core.build import build
from tests.support import node, record


class TestShell(unittest.TestCase):
    """The shared shell: skip link, masthead, main column and footer on every page."""

    def build_site(self, records=None):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, records if records is not None else [
                record(id='alpha', title='Alpha', review_status='approved',
                       topics=['testing'], next_steps='Keep going.')])
            out = pathlib.Path(d) / 'site'
            build(root, out=out)
            return {page.relative_to(out).as_posix(): page.read_text(encoding='utf-8')
                    for page in out.rglob('*.html')}

    def test_every_page_has_the_shell_and_one_heading(self):
        pages = self.build_site()
        self.assertIn('index.html', pages)
        for name, text in pages.items():
            self.assertIn('<header class="site-header"', text, name)
            self.assertIn('<main id="main" tabindex="-1">', text, name)
            self.assertIn('<footer class="site-footer"', text, name)
            self.assertIn('class="brand"', text, name)
            self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, name)
            self.assertLess(text.index('class="skip"'), text.index('<header'), name)

    def test_homepage_shows_counts_and_topic_links(self):
        index = self.build_site()['index.html']
        self.assertIn('class="stats"', index)
        self.assertIn('<strong>1</strong> record', index)
        self.assertIn('class="topic-grid"', index)
        self.assertIn('href="topics/testing.html"', index)
        self.assertIn('class="discovery-strip"', index)
        self.assertIn('href="events/index.html"', index)
        self.assertIn('>Events<', index)

    def test_search_page_names_itself(self):
        search = self.build_site()['search.html']
        self.assertIn('<h1>Search</h1>', search)

    def test_homepage_cards_are_compact_and_link_to_the_record(self):
        index = self.build_site()['index.html']
        start = index.index('<article id="alpha"')
        article = index[start:index.index('</article>', start)]
        self.assertIn('<h3><a href="records/alpha/">Alpha</a></h3>', article)
        self.assertIn('A sample summary.', article)
        self.assertIn('Read the record', article)
        self.assertNotIn('Sources and positions', article)

    def test_record_page_has_breadcrumb_and_contents_column(self):
        page = self.build_site()['records/alpha/index.html']
        self.assertLess(page.index('class="breadcrumb"'), page.index('<h1'))
        self.assertIn('<div class="record-layout">', page)
        self.assertLess(page.index('On this page'), page.index('<article'))


if __name__ == '__main__':
    unittest.main()
