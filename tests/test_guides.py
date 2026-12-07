import json, re, tempfile, unittest

from core.build import build
from core.mdtext import md_escape
from core.validate import validate_tree
from tests.support import node, record


def series_guide(root):
    (root / 'config/guides.json').write_text(json.dumps({'guides': [
        {'series': 'working-with-ai', 'title': 'Working with AI',
         'description': 'Monthly notes.', 'intro': 'How to read this.'}]}),
        encoding='utf-8')


def practice(**overrides):
    base = record(type='practice', title='A practice', series='working-with-ai',
                  review_status='approved', summary='A claim.',
                  notes='First paragraph.\n\nSecond paragraph.',
                  next_steps='Do this next time.', captured_at='2026-11-01',
                  review_history=[{'status': 'approved', 'at': '2026-11-05',
                                   'by': 'A reviewer'}])
    base.update(overrides)
    return base


class TestGuides(unittest.TestCase):
    """The monthly guide is generated from approved records only."""

    def test_guide_pages_and_markdown(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='later', title='Later practice'),
                practice(id='earlier', title='Earlier practice',
                         review_history=[{'status': 'approved', 'at': '2026-10-02'}]),
                practice(id='draft', title='PENDINGMARKER', review_status='pending'),
                practice(id='hidden', title='PRIVATEMARKER', visibility='private'),
                record(id='other', title='Not in series', review_status='approved'),
            ])
            series_guide(root)
            site = build(root)
            guide = site / 'guides'
            for name in ('index.html', 'working-with-ai/index.html',
                         'working-with-ai/2026-11.html', 'working-with-ai/2026-11.md',
                         'working-with-ai/2026-10.html', 'working-with-ai/changelog.md'):
                self.assertTrue((guide / name).is_file(), name)
            html = (guide / 'working-with-ai' / '2026-11.html').read_text(encoding='utf-8')
            self.assertEqual(len(re.findall(r'<h1[ >]', html)), 1)
            self.assertIn('aria-current="page"', html)
            self.assertIn('Later practice', html)
            md = (guide / 'working-with-ai' / '2026-11.md').read_text(encoding='utf-8')
            self.assertIn('## Later practice', md)
            self.assertLess(md.index('## Later practice'), md.index('## Earlier practice'))
            for path in guide.rglob('*'):
                if path.is_file():
                    text = path.read_text(encoding='utf-8', errors='replace')
                    self.assertNotIn('PENDINGMARKER', text, path.name)
                    self.assertNotIn('PRIVATEMARKER', text, path.name)
                    self.assertNotIn('Not in series', text, path.name)

    def test_guide_renders_only_public_approved_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='mixed', title='Mixed evidence', evidence=[
                    {'type': 'manual-at-test', 'url': 'https://example.org/ok',
                     'summary': 'PUBLIC-EVIDENCE-MARKER', 'stance': 'supports',
                     'visibility': 'public', 'review_status': 'approved'},
                    {'type': 'manual-at-test', 'url': 'https://example.org/private',
                     'summary': 'PRIVATE-EVIDENCE-MARKER', 'stance': 'supports',
                     'visibility': 'private', 'review_status': 'approved'},
                    {'type': 'manual-at-test', 'url': 'https://example.org/pending',
                     'summary': 'PENDING-EVIDENCE-MARKER', 'stance': 'supports',
                     'visibility': 'public', 'review_status': 'pending'},
                ]),
            ])
            series_guide(root)
            site = build(root)
            html = (site / 'guides' / 'working-with-ai' / '2026-11.html').read_text(
                encoding='utf-8')
            md = (site / 'guides' / 'working-with-ai' / '2026-11.md').read_text(
                encoding='utf-8')
            for text in (html, md):
                self.assertIn('PUBLIC-EVIDENCE-MARKER', text)
                for marker in ('PRIVATE-EVIDENCE-MARKER', 'PENDING-EVIDENCE-MARKER',
                               'https://example.org/private',
                               'https://example.org/pending'):
                    self.assertNotIn(marker, text)

    def test_edition_is_cumulative(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='later', title='Later practice'),
                practice(id='earlier', title='Earlier practice',
                         review_history=[{'status': 'approved', 'at': '2026-10-02'}]),
            ])
            series_guide(root)
            guide = build(root) / 'guides' / 'working-with-ai'
            october = (guide / '2026-10.html').read_text(encoding='utf-8')
            november = (guide / '2026-11.html').read_text(encoding='utf-8')
            self.assertIn('Earlier practice', october)
            self.assertNotIn('Later practice', october)
            self.assertIn('Earlier practice', november)
            self.assertIn('Later practice', november)
            october_md = (guide / '2026-10.md').read_text(encoding='utf-8')
            november_md = (guide / '2026-11.md').read_text(encoding='utf-8')
            self.assertIn('Earlier practice', october_md)
            self.assertNotIn('Later practice', october_md)
            self.assertIn('Earlier practice', november_md)
            self.assertIn('Later practice', november_md)

    def test_superseded_is_retired_not_rewritten(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='old', title='Old practice'),
                practice(id='new', title='New practice', supersedes=[
                    {'id': 'old', 'at': '2026-11-10', 'note': 'Replaced after the audit.'}]),
            ])
            series_guide(root)
            before = (root / 'knowledge/old.json').read_text(encoding='utf-8')
            site = build(root)
            after = (root / 'knowledge/old.json').read_text(encoding='utf-8')
            self.assertEqual(before, after)
            guide = site / 'guides' / 'working-with-ai'
            latest = (guide / 'index.html').read_text(encoding='utf-8')
            self.assertNotIn('id="old"', latest)
            self.assertIn('Retired', latest)
            self.assertIn('Old practice', latest)
            self.assertIn('New practice', latest)
            changelog = (guide / 'changelog.md').read_text(encoding='utf-8')
            self.assertIn('Old practice superseded by New practice', changelog)
            edition_md = (guide / '2026-11.md').read_text(encoding='utf-8')
            self.assertNotIn('Old practice', edition_md)
            self.assertIn('New practice', edition_md)
            index = (site / 'records/old/index.html').read_text(encoding='utf-8')
            self.assertIn('class="meta superseded"', index)
            self.assertIn('Superseded</strong>', index)

    def test_series_and_supersession_are_validated(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(id='x', title='X', series='Working With AI')])
            errors, _ = validate_tree(root)
            self.assertTrue(any('series must match' in e for e in errors), errors)
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(id='s', title='S', supersedes=[{'id': 's'}])])
            errors, _ = validate_tree(root)
            self.assertTrue(any('must not name the record itself' in e for e in errors), errors)
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(id='s', title='S', supersedes=[
                {'id': 'missing', 'note': 'x'}])])
            errors, _ = validate_tree(root)
            self.assertTrue(any('supersedes unknown record' in e for e in errors), errors)
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(id='s', title='S', supersedes=[
                {'id': 'other', 'note': 'x', 'at': 'not-a-date'}])])
            errors, _ = validate_tree(root)
            self.assertTrue(any('ISO date' in e for e in errors), errors)
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(id='s', title='S', supersedes=[{'id': 'other'}])])
            errors, _ = validate_tree(root)
            self.assertTrue(any('note is required' in e for e in errors), errors)
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='a', title='A', supersedes=[{'id': 'b', 'note': 'x'}]),
                practice(id='b', title='B', supersedes=[{'id': 'a', 'note': 'y'}]),
            ])
            errors, _ = validate_tree(root)
            self.assertTrue(any('supersedes cycle' in e for e in errors), errors)


    def test_citation_is_rendered_per_edition(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(id='p', title='P')])
            (root / 'config/guides.json').write_text(json.dumps({'guides': [
                {'series': 'working-with-ai', 'title': 'Working with AI',
                 'citation': 'Example, edition {edition}.'}]}), encoding='utf-8')
            site = build(root)
            html = (site / 'guides/working-with-ai/index.html').read_text(encoding='utf-8')
            self.assertIn('Cite this edition: Example, edition 2026-11.', html)
            md = (site / 'guides/working-with-ai/2026-11.md').read_text(encoding='utf-8')
            self.assertIn('Citation: Example, edition 2026-11.', md)

    def test_editions_and_changelog_are_linked(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='later', title='Later practice'),
                practice(id='earlier', title='Earlier practice',
                         review_history=[{'status': 'approved', 'at': '2026-10-02'}]),
            ])
            series_guide(root)
            site = build(root)
            html = (site / 'guides/working-with-ai/index.html').read_text(encoding='utf-8')
            for target in ('2026-10.html', '2026-10.md', '2026-11.html',
                           '2026-11.md', 'changelog.md'):
                self.assertIn(target, html)

    def test_multiple_successors_are_all_listed(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='old', title='Old practice'),
                practice(id='new-one', title='New one', supersedes=[
                    {'id': 'old', 'at': '2026-11-05', 'note': 'First replacement.'}]),
                practice(id='new-two', title='New two', supersedes=[
                    {'id': 'old', 'at': '2026-11-06', 'note': 'Second replacement.'}]),
            ])
            series_guide(root)
            site = build(root)
            index = (site / 'records/old/index.html').read_text(encoding='utf-8')
            start = index.index('id="old"')
            article = index[start:index.index('</article>', start)]
            self.assertIn('New one', article)
            self.assertIn('New two', article)
            guide = (site / 'guides/working-with-ai/index.html').read_text(encoding='utf-8')
            self.assertIn('New one', guide)
            self.assertIn('New two', guide)

    def test_cross_series_supersession_is_retired_in_the_old_guide(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                practice(id='old', title='Old practice', series='series-a'),
                practice(id='new', title='New practice', series='series-b', supersedes=[
                    {'id': 'old', 'at': '2026-11-05', 'note': 'Moved series.'}]),
            ])
            (root / 'config/guides.json').write_text(json.dumps({'guides': [
                {'series': 'series-a', 'title': 'Series A'},
                {'series': 'series-b', 'title': 'Series B'}]}), encoding='utf-8')
            site = build(root)
            old_guide = (site / 'guides/series-a/index.html').read_text(encoding='utf-8')
            self.assertNotIn('id="old"', old_guide)
            self.assertIn('Retired', old_guide)
            self.assertIn('href="../../records/new/"', old_guide)
            new_guide = (site / 'guides/series-b/index.html').read_text(encoding='utf-8')
            self.assertIn('id="new"', new_guide)

    def test_markdown_escapes_record_text(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(
                id='p', title='# [A] *B*', summary='A [link] and *stars*',
                notes='- dash\n1. one\n  12. twelve\n3) three')])
            series_guide(root)
            site = build(root)
            md = (site / 'guides/working-with-ai/2026-11.md').read_text(encoding='utf-8')
            self.assertIn('## \\# \\[A\\] \\*B\\*', md)
            self.assertIn('A \\[link\\] and \\*stars\\*', md)
            self.assertIn('\\- dash', md)
            # A backslash before a digit is not an escape: Markdown would show it.
            self.assertIn('\n1\\. one\n  12\\. twelve\n3\\) three', md)
            self.assertNotRegex(md, r'\\\d')

    def test_markdown_escapes_a_numbered_line_at_its_bracket(self):
        # CommonMark list numbers end in "." or ")"; both get the backslash.
        self.assertEqual(md_escape('1) x\n  12) y'), '1\\) x\n  12\\) y')

    def test_markdown_escapes_a_marker_that_ends_the_text(self):
        # "+" or "1." with nothing after it still opens an empty list.
        markers = {'+': '\\+', '-': '\\-', '1.': '1\\.', '12)': '12\\)', '  +': '  \\+',
                   'Notes\n\n+': 'Notes\n\n\\+', 'Steps\n3.': 'Steps\n3\\.'}
        for text, escaped in markers.items():
            with self.subTest(text=text):
                self.assertEqual(md_escape(text), escaped)
        for text in ('C++', 'a+', '1.5', 'v1.', 'x 1.', '2024'):
            with self.subTest(text=text):
                self.assertEqual(md_escape(text), text)

    def test_markdown_escapes_a_heading_underline_and_a_rule(self):
        # Under a text line, a line of only "-" or "=" makes a heading; "---" and
        # "-- -" make a rule even alone. The backslash goes before the punctuation.
        lines = {'---': '\\---', '===': '\\===', '-': '\\-', '=': '\\=',
                 '   ---': '   \\---', '---  ': '\\---  ', '=== \t': '\\=== \t',
                 '-- -': '\\-- -'}
        for line, escaped in lines.items():
            with self.subTest(line=line):
                self.assertEqual(md_escape('Title line\n' + line), 'Title line\n' + escaped)
                self.assertEqual(md_escape(line), escaped)
        self.assertEqual(md_escape('Title\r\n---\r\nmore'), 'Title\r\n\\---\r\nmore')
        for text in ('= =', 'Title\n= =\nx', '--- x', 'a-b', 'x ==='):
            with self.subTest(text=text):
                self.assertEqual(md_escape(text), text)

    def test_imported_dangling_supersession_is_a_warning(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [practice(
                id='s', title='S',
                origin={'node': 'peer', 'record': 'missing', 'imported_at': '2026-11-01'},
                supersedes=[{'id': 'missing', 'note': 'x'}])])
            errors, warnings = validate_tree(root)
            self.assertFalse(any('supersedes unknown' in e for e in errors), errors)
            self.assertTrue(any('supersedes unknown' in w for w in warnings), warnings)

    def test_node_without_guides_config_builds_an_empty_index(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [])
            site = build(root)
            text = (site / 'guides/index.html').read_text(encoding='utf-8')
            self.assertIn('No guides are configured', text)


if __name__ == '__main__':
    unittest.main()
