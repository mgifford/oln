import json, pathlib, tempfile, unittest

from core.build import build
from core.federation import export_bundle, import_bundle
from core.model import source_id
from tests.support import node, record


class TestSourceId(unittest.TestCase):
    def test_stable_across_url_variants(self):
        ids = {source_id('https://Example.org/a/#fragment'),
               source_id('https://example.org/a'),
               source_id('https://example.org/a/')}
        self.assertEqual(len(ids), 1)

    def test_different_documents_differ(self):
        self.assertNotEqual(source_id('https://example.org/a'),
                            source_id('https://example.org/b'))

    def test_unsafe_urls_have_no_id(self):
        self.assertIsNone(source_id('javascript:alert(1)'))


class TestCatalogue(unittest.TestCase):
    def test_same_source_is_one_catalogue_entry(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', review_status='approved', sources=[
                    {'url': 'https://example.org/shared#x', 'position': 'First reading.'}]),
                record(id='two', review_status='approved', sources=[
                    {'url': 'https://example.org/shared/', 'position': 'Second reading.'}]),
            ])
            build(root)
            catalogue = json.loads((root / 'site/sources.json').read_text())['sources']
            self.assertEqual(len(catalogue), 1)
            self.assertEqual(sorted(catalogue[0]['cited_by']), ['one', 'two'])
            exported = json.loads((root / 'site/resources.json').read_text())
            self.assertEqual(exported[0]['sources'][0]['id'],
                             exported[1]['sources'][0]['id'])

    def test_sources_page_lists_one_entry_with_both_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', title='One', review_status='approved', sources=[
                    {'url': 'https://example.org/shared', 'title': 'Shared source'}]),
                record(id='two', title='Two', review_status='approved', sources=[
                    {'url': 'https://example.org/shared', 'position': 'Another reading.'}]),
            ])
            build(root)
            page = (root / 'site/sources.html').read_text(encoding='utf-8')
            self.assertEqual(page.count('Shared source</a>'), 1)
            self.assertIn('cited by', page)
            self.assertIn('One', page)
            self.assertIn('Two', page)

    def test_manifest_reports_the_catalogue(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved', sources=[
                {'url': 'https://example.org/a'},
                {'url': 'https://example.org/b'}])])
            build(root)
            manifest = json.loads((root / 'site/federation.json').read_text())
            self.assertEqual(manifest['source_count'], 2)
            self.assertEqual(manifest['sources'], 'sources.json')


class TestFederationSharesSourceIdentity(unittest.TestCase):
    def test_bundle_carries_the_catalogue(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(pathlib.Path(d) / 'a', [record(
                id='one', review_status='approved', sources=[
                    {'url': 'https://example.org/shared'}])])
            bundle = pathlib.Path(d) / 'bundle'
            manifest = export_bundle(root, bundle)
            self.assertTrue((bundle / 'sources.json').exists())
            self.assertEqual(manifest['source_count'], 1)

    def test_import_reports_sources_already_cited_here(self):
        with tempfile.TemporaryDirectory() as d:
            a = node(pathlib.Path(d) / 'a', [record(
                id='peer-record', review_status='approved', sources=[
                    {'url': 'https://example.org/shared'}])])
            b = node(pathlib.Path(d) / 'b', [record(
                id='local-record', review_status='approved', sources=[
                    {'url': 'https://example.org/shared/#frag'}])])
            for name, node_id in (('a', 'node-a'), ('b', 'node-b')):
                path = pathlib.Path(d) / name / 'config/node.json'
                cfg = json.loads(path.read_text())
                cfg['id'] = node_id
                path.write_text(json.dumps(cfg), encoding='utf-8')
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(b, bundle)
            self.assertEqual(len(report['shared_sources']), 1)
            self.assertEqual(report['shared_sources'][0][1], 'local-record')


if __name__ == '__main__':
    unittest.main()
