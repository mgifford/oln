import json, tempfile, unittest, urllib.error

from core.offline import filename, pack, select
from tests.support import node, record


def evidence(url):
    return {'url': url, 'type': 'primary-documentation', 'stance': 'supports', 'claim': 'c',
            'summary': 'S.', 'limitations': 'L.', 'visibility': 'public',
            'review_status': 'pending'}


RECORDS = [
    record(id='pending-one', title='Pending <one>',
           sources=[{'url': 'https://example.org/a'}, {'url': 'https://example.org/report.pdf'}],
           evidence=[evidence('https://example.org/a'), evidence('https://blocked.example.org/')]),
    record(id='approved-one', review_status='approved',
           sources=[{'url': 'https://example.org/approved-only'}]),
]


def server(calls, big=()):
    def fetcher(url):
        calls.append(url)
        if 'blocked' in url:
            raise urllib.error.HTTPError(url, 403, 'Forbidden', {}, None)
        if url in big:
            return 'application/pdf', b'x' * (2 ** 20 + 2)
        if url.endswith('.pdf'):
            return 'application/pdf', b'%PDF-1.7 tiny'
        return 'text/html; charset=utf-8', b'<p>Page</p>'
    return fetcher


class OfflinePackTests(unittest.TestCase):
    def test_default_selection_is_pending_records_and_staged_updates(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, RECORDS)
            (root / 'knowledge/updates').mkdir()
            (root / 'knowledge/updates/approved-one.json').write_text(json.dumps({
                'record_id': 'approved-one', 'status': 'pending', 'origin': 'add a source',
                'add_sources': [{'url': 'https://example.org/new'}],
                'set_fields': {'evidence': [evidence('https://example.org/new-evidence')]}}))
            items, missing = select(root)
            self.assertEqual(missing, [])
            by_id = {i['id']: i for i in items}
            self.assertEqual(by_id['pending-one']['urls'],
                             ['https://example.org/a', 'https://example.org/report.pdf',
                              'https://blocked.example.org/'])
            self.assertIn('staged update', by_id['approved-one']['reason'])
            self.assertEqual(by_id['approved-one']['urls'],
                             ['https://example.org/approved-only', 'https://example.org/new',
                              'https://example.org/new-evidence'])
            _items, missing = select(root, ['approved-one', 'nope'])
            self.assertEqual(missing, ['nope'])

    def test_pack_saves_copies_records_failures_and_resumes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, RECORDS)
            calls = []
            out, items, _missing, counts = pack(root, fetcher=server(calls), as_of='2026-12-04')
            self.assertEqual(out, root / 'local/offline')
            self.assertEqual([i['id'] for i in items], ['pending-one'])
            self.assertEqual((counts['saved'], counts['not saved']), (2, 1))
            self.assertEqual(len(calls), 3)  # the repeated URL is fetched once
            manifest = json.loads((out / 'manifest.json').read_text())
            pdf = manifest['https://example.org/report.pdf']
            self.assertTrue(pdf['file'].endswith('-example-org-report-pdf.pdf'))
            self.assertTrue((out / 'files' / pdf['file']).read_bytes().startswith(b'%PDF'))
            self.assertEqual(manifest['https://blocked.example.org/']['reason'], 'HTTP 403')
            page = (out / 'index.html').read_text()
            self.assertIn('Pending &lt;one&gt;', page)
            self.assertIn('Not saved (HTTP 403)', page)
            self.assertIn('href="../../preview/index.html#pending-one"', page)
            self.assertNotIn('<script', page)
            # A rerun fetches only what is missing; --refresh fetches everything again.
            calls.clear()
            pack(root, fetcher=server(calls))
            self.assertEqual(calls, ['https://blocked.example.org/'])
            calls.clear()
            pack(root, fetcher=server(calls), refresh=True)
            self.assertEqual(len(calls), 3)

    def test_large_files_are_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, RECORDS)
            big = 'https://example.org/report.pdf'
            _out, _items, _missing, counts = pack(root, fetcher=server([], big=(big,)), max_mb=1)
            manifest = json.loads((root / 'local/offline/manifest.json').read_text())
            self.assertEqual(manifest[big]['reason'], 'larger than 1 MB')
            self.assertEqual(counts['saved'], 1)

    def test_filenames_are_stable_and_typed(self):
        self.assertEqual(filename('https://example.org/a', 'text/html'),
                         filename('https://example.org/a', 'text/html'))
        self.assertTrue(filename('https://example.org/data', 'application/json').endswith('.json'))
        self.assertTrue(filename('https://example.org/sheet.xlsx', '').endswith('.xlsx'))
        self.assertTrue(filename('https://example.org/', '').endswith('-example-org.html'))


if __name__ == '__main__':
    unittest.main()
