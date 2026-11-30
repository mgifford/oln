import json, pathlib, tempfile, unittest

from core.cli import main
from core.importer import apply, parse_document, plan, report
from tests.support import node, record

COMPILATION = """# Test compilation

An introduction that is not imported as a section.

## Platform list

| Resource | What to look at |
| --- | --- |
| [Alpha](https://alpha.example/) | The first platform. |
| [Beta](https://beta.example/) | The second platform. |

## Comparison questions

1. **Scope.** Which workflows are covered?
2. **Maintenance.** Who governs the project?
"""


def write_doc(tmpdir, text=COMPILATION, name='doc.md'):
    path = pathlib.Path(tmpdir) / name
    path.write_text(text, encoding='utf-8')
    return path


def records(root):
    return {p.stem: json.loads(p.read_text(encoding='utf-8'))
            for p in (pathlib.Path(root) / 'knowledge').glob('*.json')}


class TestParsing(unittest.TestCase):
    def test_tables_paragraphs_and_numbered_items(self):
        doc = parse_document(COMPILATION)
        self.assertEqual(doc['title'], 'Test compilation')
        self.assertEqual([s['title'] for s in doc['sections']],
                         ['Platform list', 'Comparison questions'])
        self.assertEqual(len(doc['sections'][0]['rows']), 2)
        self.assertEqual(len(doc['sections'][1]['items']), 2)


class TestImport(unittest.TestCase):
    def test_fresh_import_creates_pending_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            self.assertEqual(main(['--root', str(root), 'import', str(doc),
                                   '--prefix', 'test', '--topic', 'testing']), 0)
            saved = records(root)
            self.assertEqual(sorted(saved), ['test-comparison-questions', 'test-platform-list'])
            platform = saved['test-platform-list']
            self.assertEqual(platform['review_status'], 'pending')
            self.assertEqual(platform['visibility'], 'public')
            self.assertEqual(platform['topics'], ['testing'])
            self.assertEqual([s['url'] for s in platform['sources']],
                             ['https://alpha.example/', 'https://beta.example/'])
            self.assertEqual(platform['sources'][0]['position'], 'The first platform.')
            questions = saved['test-comparison-questions']
            self.assertEqual(questions['type'], 'practice')
            self.assertIn('Scope.', questions['notes'])

    def test_reimport_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test'])
            first = records(root)
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test'])
            second = records(root)
            self.assertEqual(sorted(first), sorted(second))
            for record_id in first:
                self.assertEqual(len(first[record_id]['sources']),
                                 len(second[record_id]['sources']))

    def test_new_url_is_added_to_the_matched_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test'])
            doc.write_text(COMPILATION.replace(
                '| [Beta](https://beta.example/) | The second platform. |',
                '| [Beta](https://beta.example/) | The second platform. |\n'
                '| [Gamma](https://gamma.example/) | A later addition. |'), encoding='utf-8')
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test'])
            saved = records(root)
            self.assertEqual(len(saved), 2)
            urls = [s['url'] for s in saved['test-platform-list']['sources']]
            self.assertIn('https://gamma.example/', urls)

    def test_source_removed_from_document_is_reported_not_deleted(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test'])
            doc.write_text(COMPILATION.replace(
                '| [Beta](https://beta.example/) | The second platform. |', ''),
                encoding='utf-8')
            result = plan(root, doc, prefix='test')
            self.assertTrue(result['missing_from_file'])
            applied = apply(root, result)
            self.assertEqual(applied['added'], 0)
            urls = [s['url'] for s in records(root)['test-platform-list']['sources']]
            self.assertIn('https://beta.example/', urls)


class TestDeduplication(unittest.TestCase):
    def test_url_recorded_elsewhere_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='existing', title='Something else',
                                   sources=[{'url': 'https://alpha.example/'}])])
            doc = write_doc(d, COMPILATION.replace(
                '| [Beta](https://beta.example/) | The second platform. |',
                '| [Beta](https://beta.example/) | Second. |\n'
                '| [Gamma](https://gamma.example/) | Third. |'))
            result = plan(root, doc, prefix='test')
            skipped = [url for url, _why in result['skipped']]
            self.assertIn('https://alpha.example/', skipped)
            apply(root, result)
            saved = records(root)
            self.assertNotIn('https://alpha.example/',
                             [s['url'] for s in saved['test-platform-list']['sources']])

    def test_exclusions_persist_and_are_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test',
                  '--exclude', 'https://beta.example/', '--reason', 'vendor page'])
            saved = records(root)
            self.assertNotIn('https://beta.example/',
                             [s['url'] for s in saved['test-platform-list']['sources']])
            exclusions = json.loads((pathlib.Path(root) /
                                     'config/import-exclusions.json').read_text())
            self.assertEqual(exclusions['excluded'][0]['reason'], 'vendor page')

            # a later import without the flag must still exclude it
            result = plan(root, doc, prefix='test')
            skipped = dict(result['skipped'])
            self.assertIn('https://beta.example/', skipped)
            self.assertIn('excluded', skipped['https://beta.example/'])

    def test_blocked_domain_is_never_imported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d, COMPILATION.replace(
                '| [Beta](https://beta.example/) | The second platform. |',
                '| [Beta](https://beta.example/) | Second. |\n'
                '| [Post](https://x.com/someone/status/1) | A post. |'))
            result = plan(root, doc, prefix='test')
            skipped = dict(result['skipped'])
            self.assertIn('https://x.com/someone/status/1', skipped)
            self.assertIn('blocked domain', skipped['https://x.com/someone/status/1'])
            apply(root, result)
            saved = records(root)
            self.assertNotIn('https://x.com/someone/status/1',
                             [s['url'] for s in saved['test-platform-list']['sources']])

    def test_topics_file_overrides_per_section(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            result = plan(root, doc, prefix='test', topics=['fallback'],
                          topics_map={'Platform list': ['testing', 'open-source']})
            by_id = {entry['id']: entry for entry in result['records']}
            self.assertEqual(by_id['test-platform-list']['topics'], ['testing', 'open-source'])
            self.assertEqual(by_id['test-comparison-questions']['topics'], ['fallback'])

    def test_ids_and_summaries_can_be_supplied(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            result = plan(root, doc, prefix='test',
                          ids_map={'Platform list': 'chosen-id'},
                          summaries_map={'Platform list': 'A written summary.'})
            by_id = {entry['id']: entry for entry in result['records']}
            self.assertEqual(by_id['chosen-id']['summary'], 'A written summary.')

    def test_import_does_not_apply_the_current_event_by_default(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'import', str(write_doc(d))]), 0)
            saved = records(root)
            self.assertNotIn('event', saved['platform-list'])
            self.assertEqual(saved['platform-list']['review_status'], 'pending')

    def test_import_can_tag_an_event_explicitly(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'import', str(write_doc(d)),
                                   '--event', 'event-two']), 0)
            self.assertEqual(records(root)['platform-list']['event'], 'event-two')

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            main(['--root', str(root), 'import', str(doc), '--prefix', 'test', '--dry-run'])
            self.assertEqual(records(root), {})
            self.assertFalse((pathlib.Path(root) / 'config/import-exclusions.json').exists())

    def test_report_names_excluded_urls(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = write_doc(d)
            result = plan(root, doc, prefix='test', excludes=['https://beta.example/'],
                          reason='vendor page')
            text = report(result)
            self.assertIn('excluded: https://beta.example/', text)
            self.assertIn('vendor page', text)


if __name__ == '__main__':
    unittest.main()
