import pathlib, tempfile, unittest

from core.build import build
from tests.support import node, record, record_page


class TestSearchPage(unittest.TestCase):
    def build_site(self, records):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, records)
            out = pathlib.Path(d) / 'site'
            build(root, out=out)
            return {name: (out / name).read_text(encoding='utf-8')
                    for name in ('search.html', 'index.html', 'records/index.html')}

    def test_search_page_has_a_form_and_a_fallback(self):
        pages = self.build_site([record(id='alpha', title='Alpha',
                                        review_status='approved')])
        page = pages['search.html']
        self.assertIn('id="search-form"', page)
        self.assertIn('role="search"', page)
        self.assertIn('<label for="q">', page)
        self.assertIn('<noscript>', page)
        self.assertIn('records/index.html', page)
        self.assertIn('resources.json', page)

    def test_search_is_in_the_shared_navigation(self):
        pages = self.build_site([record(id='alpha', title='Alpha',
                                        review_status='approved')])
        for name in ('index.html', 'records/index.html'):
            self.assertIn('search.html"', pages[name])
            self.assertIn('>Search<', pages[name])

    def test_search_does_not_write_markup_from_data(self):
        pages = self.build_site([record(id='alpha', title='Alpha',
                                        review_status='approved')])
        self.assertNotIn('innerHTML', pages['search.html'])
        self.assertNotIn('document.write', pages['search.html'])

    def test_pending_records_are_not_in_the_static_index(self):
        pages = self.build_site([
            record(id='alpha', title='Alpha', review_status='approved'),
            record(id='hidden-one', title='Hidden one', review_status='pending')])
        self.assertIn('resources.json', pages['search.html'])
        self.assertNotIn('Hidden one', pages['records/index.html'])

    def test_back_to_an_empty_query_clears_the_previous_results(self):
        pages = self.build_site([record(id='alpha', title='Alpha',
                                        review_status='approved')])
        self.assertIn(
            "else { list.textContent = ''; status.textContent = 'Enter one or more words.'; }",
            pages['search.html'])

    def test_record_highlight_skips_the_breadcrumb_and_contents_nav(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='alpha', title='Alpha',
                                   review_status='approved')])
            build(root)
            page = record_page(root, 'alpha')
            self.assertIn("parent.closest('script, style, mark, nav')", page)


class TestPublishedSearchFeatures(unittest.TestCase):
    def test_published_page_contains_the_features_we_claim(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='alpha', title='Alpha', review_status='approved')])
            out = pathlib.Path(d) / 'site'
            build(root, out=out)
            page = (out / 'search.html').read_text(encoding='utf-8')
            self.assertIn('<select id="type" name="type">', page)
            self.assertIn('type.value', page)
            self.assertIn('function address()', page)
            self.assertIn('var quoted = /"', page)
            self.assertIn('phrases.push(phrase)', page)
            self.assertIn('var type = document.getElementById(\'type\');', page)
            self.assertIn('function render()', page)
            # The results renderer and the form handler must not share a name: a duplicate
            # function declaration shadows the first one and the page loops forever.
            self.assertEqual(page.count('function render('), 1)
            self.assertIn('function showResults(rows, wanted)', page)
            self.assertIn('var shown = found.slice(0, 100);', page)
            self.assertIn('showResults(shown, wanted)', page)
            self.assertIn('Showing the first ', page)


if __name__ == '__main__':
    unittest.main()
