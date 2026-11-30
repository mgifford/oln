import pathlib, tempfile, unittest

from core.bookmark_import import apply, parse, plan
from core.cli import main
from tests.support import node, record

EXPORT = """<!DOCTYPE NETSCAPE-Bookmark-file-1>
<DL><p>
    <DT><A HREF="https://example.org/new" ADD_DATE="0">New &amp; useful</A>
    <DD>Why it matters.
    <DT><A HREF="https://example.org/known" ADD_DATE="0">Known</A>
    <DT><A HREF="https://x.com/someone/status/1" ADD_DATE="0">Blocked</A>
    <DT><A HREF="javascript:alert(1)" ADD_DATE="0">Bad</A>
    <DT><A HREF="https://example.org/new" ADD_DATE="0">Duplicate</A>
</DL><p>
"""


class TestParse(unittest.TestCase):
    def test_titles_descriptions_and_entities(self):
        rows = parse(EXPORT)
        self.assertEqual(rows[0]['url'], 'https://example.org/new')
        self.assertEqual(rows[0]['title'], 'New & useful')
        self.assertEqual(rows[0]['description'], 'Why it matters.')


class TestImport(unittest.TestCase):
    def test_creates_one_draft_and_skips_the_rest(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='known', review_status='approved', sources=[
                {'url': 'https://example.org/known'}])])
            export = pathlib.Path(d) / 'bookmarks.html'
            export.write_text(EXPORT, encoding='utf-8')
            result = apply(root, export)
            self.assertEqual(len(result['created']), 1)
            self.assertEqual(len(result['skipped']), 2)  # recorded + repeated
            self.assertEqual(len(result['blocked']), 1)
            self.assertEqual(len(result['invalid']), 1)
            draft = next((root / 'local/drafts').glob('*.md')).read_text(encoding='utf-8')
            self.assertIn('source: https://example.org/new', draft)
            self.assertIn('Why it matters.', draft)

    def test_second_import_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            export = pathlib.Path(d) / 'bookmarks.html'
            export.write_text(EXPORT, encoding='utf-8')
            apply(root, export)
            result = apply(root, export)
            self.assertEqual(result['created'], [])

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='known', review_status='approved', sources=[
                {'url': 'https://example.org/known'}])])
            export = pathlib.Path(d) / 'bookmarks.html'
            export.write_text(EXPORT, encoding='utf-8')
            plan_ = plan(root, export)
            self.assertEqual(len(plan_['create']), 1)
            self.assertFalse((root / 'local').exists())

    def test_command_reports_the_counts(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='known', review_status='approved', sources=[
                {'url': 'https://example.org/known'}])])
            export = pathlib.Path(d) / 'bookmarks.html'
            export.write_text(EXPORT, encoding='utf-8')
            import contextlib, io
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(['--root', str(root), 'import-bookmarks', str(export)]), 0)
            text = out.getvalue()
            self.assertIn('Created 1 private draft(s)', text)
            self.assertIn('Skipped 2', text)


if __name__ == '__main__':
    unittest.main()
