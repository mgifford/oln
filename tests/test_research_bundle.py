import json, pathlib, shutil, tempfile, unittest

from core import mcp_server
from core.build import build
from tests.support import node, record


class TestResearchBundle(unittest.TestCase):
    def build_site(self, records):
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory, ignore_errors=True)
        root = node(directory, records)
        build(root)
        return root

    def bundle(self, root, **arguments):
        result = mcp_server.handle(root, 'tools/call', {
            'name': 'get_research_bundle', 'arguments': arguments})
        return json.loads(result['content'][0]['text'])

    def test_record_seed_adds_a_record_neighbour(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.build_site([
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha', summary='Alpha summary.', related=['beta'],
                       sources=[{'url': 'https://example.org/shared'}]),
                record(id='beta', type='resource', review_status='approved',
                       title='Beta', summary='Beta summary.',
                       sources=[{'url': 'https://example.org/shared'}]),
            ])
            bundle = self.bundle(root, record='alpha', limit=5, depth=1)
            self.assertEqual([item['id'] for item in bundle['records']], ['alpha', 'beta'])
            self.assertEqual(bundle['snapshot'], json.loads(
                (root / 'site/federation.json').read_text())['snapshot_id'])

    def test_query_returns_claims_and_honours_the_limit(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.build_site([
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha terminology', summary='A terminology record.',
                       claims=[{'id': 'alpha-claim', 'text': 'Alpha makes a claim.'}],
                       evidence=[{'url': 'https://example.org/claim', 'type': 'standard',
                                  'stance': 'supports', 'claim': 'alpha-claim',
                                  'summary': 'Supports the claim.',
                                  'visibility': 'public', 'review_status': 'approved'}]),
                record(id='beta', type='resource', review_status='approved',
                       title='Beta terminology', summary='Another terminology record.'),
            ])
            bundle = self.bundle(root, query='terminology', limit=2, depth=0)
            self.assertEqual([item['id'] for item in bundle['records']], ['alpha', 'beta'])
            self.assertEqual([claim['id'] for claim in bundle['claims']],
                             ['oln:test-node:claim:alpha:alpha-claim'])
            self.assertEqual(bundle['claims'][0]['evidence_counts']['supports'], 1)
            self.assertFalse(bundle['truncated']['records'])

    def test_snapshot_mismatch_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.build_site([
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha', summary='Alpha summary.'),
            ])
            claims_path = pathlib.Path(root) / 'site/claims.json'
            claims = json.loads(claims_path.read_text())
            claims['snapshot_id'] = 'different-snapshot'
            claims_path.write_text(json.dumps(claims, indent=2), encoding='utf-8')
            with self.assertRaises(mcp_server.RpcError) as caught:
                self.bundle(root, record='alpha')
            self.assertEqual(caught.exception.code, mcp_server.INTERNAL_ERROR)
            self.assertIn('does not match', caught.exception.message)

    def test_limits_are_clamped(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.build_site([
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha', summary='Alpha summary.'),
            ])
            bundle = self.bundle(root, record='alpha', limit=1000, depth=1000)
            self.assertEqual(bundle['limits'], {'records': 10, 'depth': 2, 'claims': 50})
            self.assertEqual(bundle['record'], 'alpha')


if __name__ == '__main__':
    unittest.main()
