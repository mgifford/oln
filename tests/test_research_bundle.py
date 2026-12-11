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

    def test_bundle_surfaces_review_challenge_sources_and_limits(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.build_site([
                record(id='alpha', type='project', review_status='approved',
                       title='Alpha project', summary='A project with claims.',
                       verification='partially-verified',
                       verification_note='Only the project page was read.',
                       related=['gamma'],
                       sources=[{'url': 'https://example.org/alpha',
                                 'title': 'Alpha', 'revision': 'abc123'}],
                       claims=[{'id': 'alpha-claim', 'text': 'Alpha makes a claim.',
                                'review': {'status': 'confirmed', 'method': 'person',
                                           'by': 'Reviewer', 'at': '2026-12-09',
                                           'independent': True}}],
                       evidence=[{'url': 'https://example.org/support', 'type': 'standard',
                                  'stance': 'supports', 'claim': 'alpha-claim',
                                  'summary': 'Supports it.', 'limitations': 'One region only.',
                                  'visibility': 'public', 'review_status': 'approved'},
                                 {'url': 'https://example.org/challenge', 'type': 'research',
                                  'stance': 'challenges', 'claim': 'alpha-claim',
                                  'summary': 'Challenges it.', 'quote': 'Not everywhere.',
                                  'visibility': 'public', 'review_status': 'approved'},
                                 {'url': 'https://example.org/private', 'type': 'research',
                                  'stance': 'supports', 'claim': 'alpha-claim',
                                  'summary': 'Private support.', 'visibility': 'private',
                                  'review_status': 'approved'}]),
                record(id='gamma', type='lesson', review_status='approved',
                       title='Gamma lesson', summary='A related lesson.'),
                record(id='question', type='question', review_status='approved',
                       title='An open question', summary='Still open.',
                       question_status='open'),
                record(id='secret', type='resource', review_status='pending',
                       title='Secret', summary='Must not appear.'),
            ])
            bundle = self.bundle(root, query='Alpha project', limit=5, depth=0)
            self.assertEqual(bundle['reviewed_claims'],
                             ['oln:test-node:claim:alpha:alpha-claim'])
            self.assertEqual(bundle['counts']['challenging_evidence'], 1)
            self.assertEqual(bundle['challenging_evidence'][0]['url'],
                             'https://example.org/challenge')
            self.assertEqual(bundle['verification']['records'],
                             {'partially-verified': 1})
            self.assertEqual(bundle['sources'][0]['revision'], 'abc123')
            self.assertTrue(any('Only the project page was read.' == item['text']
                                for item in bundle['limitations']))
            self.assertTrue(any(item['id'] == 'gamma'
                                for item in bundle['related_projects']))
            self.assertNotIn('private', json.dumps(bundle))
            self.assertNotIn('secret', json.dumps(bundle))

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
