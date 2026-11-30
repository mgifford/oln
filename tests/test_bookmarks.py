import pathlib, tempfile, unittest

from core.bookmarks import export, render
from tests.support import node, record


class TestBookmarkExport(unittest.TestCase):
    def test_shared_source_is_one_bookmark_with_both_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', title='One', review_status='approved', sources=[
                    {'url': 'https://example.org/shared', 'title': 'Shared',
                     'position': 'First reading.'}]),
                record(id='two', title='Two', review_status='approved', sources=[
                    {'url': 'https://example.org/shared/', 'title': 'Shared',
                     'position': 'Second reading.'}]),
            ])
            text, count = render(root)
            self.assertEqual(count, 1)
            self.assertEqual(text.count('<DT>'), 1)
            self.assertIn('First reading.', text)
            self.assertIn('Second reading.', text)
            self.assertIn('Cited by: One, Two', text)

    def test_pending_records_are_not_exported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='draft', title='Draft', sources=[
                {'url': 'https://example.org/private'}])])
            text, count = render(root)
        self.assertEqual(count, 0)
        self.assertNotIn('example.org/private', text)

    def test_markup_is_escaped(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', title='One', review_status='approved', sources=[
                {'url': 'https://example.org/a?x=1&y=2', 'title': 'A & B <C>'}])])
            text, _count = render(root)
        self.assertIn('A &amp; B &lt;C&gt;', text)
        self.assertIn('x=1&amp;y=2', text)

    def test_export_writes_a_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved', sources=[
                {'url': 'https://example.org/a'}])])
            out = pathlib.Path(d) / 'bookmarks.html'
            self.assertEqual(export(root, out), 1)
            self.assertIn('NETSCAPE-Bookmark-file-1', out.read_text())


if __name__ == '__main__':
    unittest.main()
