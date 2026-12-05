import json, pathlib, tempfile, unittest

from core.claims import build_claims, by_id, claim_id, claim_url, search
from tests.support import node, record


def index(records, base_url='https://example.org/', snapshot='abc.def'):
    return build_claims('test-node', records, base_url, snapshot)


def sample():
    return record(
        id='vaccine-record', title='Vaccine record', review_status='approved',
        verification='partially-verified',
        claims=[
            {'id': 'c1', 'text': 'A shared record reduces duplicate vaccination.'},
            {'id': 'c2', 'text': 'Clinicians trust the record more than a paper card.'},
        ],
        evidence=[
            {'url': 'https://example.org/study', 'type': 'research', 'stance': 'supports',
             'summary': 'The trial found fewer duplicate doses.', 'claim': 'c1',
             'limitations': 'One district.', 'review_status': 'approved',
             'visibility': 'public'},
            {'url': 'https://example.org/critique', 'type': 'research', 'stance': 'challenges',
             'summary': 'Clinicians did not trust the record in the second site.', 'claim': 'c2',
             'review_status': 'pending', 'visibility': 'public'},
            {'url': 'https://example.org/context', 'type': 'practice-guidance',
             'stance': 'informs', 'summary': 'Record-level context, not a claim.',
             'review_status': 'approved', 'visibility': 'public'},
        ])


class TestIdentity(unittest.TestCase):
    def test_claim_identity_is_node_record_and_local_id(self):
        self.assertEqual(claim_id('test-node', 'vaccine-record', 'c1'),
                         'oln:test-node:claim:vaccine-record:c1')

    def test_claim_url_is_the_record_url_plus_an_anchor(self):
        self.assertEqual(
            claim_url('https://example.org', 'vaccine-record', 'c1'),
            'https://example.org/records/vaccine-record/#claim-c1')
        self.assertEqual(claim_url('', 'r', 'c'), 'records/r/#claim-c')

    def test_every_claim_gets_an_entry(self):
        built = index([sample()])
        self.assertEqual(built['claim_count'], 2)
        self.assertEqual([entry['claim'] for entry in built['claims']], ['c1', 'c2'])
        self.assertEqual(built['snapshot_id'], 'abc.def')


class TestEvidence(unittest.TestCase):
    def test_evidence_is_grouped_by_claim_and_stance(self):
        built = index([sample()])
        first = built['claims'][0]
        self.assertEqual(first['evidence_counts'], {'supports': 1, 'challenges': 0,
                                                    'informs': 0})
        second = built['claims'][1]
        self.assertEqual(second['evidence_counts'], {'supports': 0, 'challenges': 1,
                                                     'informs': 0})
        self.assertTrue(second['has_public_evidence'])

    def test_record_level_evidence_is_not_spread_over_claims(self):
        built = index([sample()])
        for entry in built['claims']:
            urls = {item['url'] for item in entry['evidence']}
            self.assertNotIn('https://example.org/context', urls)
        self.assertEqual(len(built['record_level_evidence']['vaccine-record']), 1)

    def test_a_claim_never_inherits_the_record_verification(self):
        built = index([sample()])
        self.assertEqual(built['claims'][0]['record_verification'], 'partially-verified')
        self.assertIsNone(built['claims'][0]['verification'])

    def test_evidence_review_status_is_kept_per_item(self):
        built = index([sample()])
        self.assertEqual(built['claims'][1]['evidence'][0]['review_status'], 'pending')


class TestSearch(unittest.TestCase):
    def test_search_ranks_claim_text_above_evidence_text(self):
        built = index([sample()])
        hits = search(built, 'duplicate vaccination')
        self.assertEqual(hits[0]['claim'], 'c1')

    def test_search_finds_evidence_wording(self):
        built = index([sample()])
        hits = search(built, 'second site')
        self.assertEqual([hit['claim'] for hit in hits], ['c2'])

    def test_search_is_deterministic_and_stops_at_the_limit(self):
        built = index([sample()])
        first = [hit['id'] for hit in search(built, 'record')]
        second = [hit['id'] for hit in search(built, 'record')]
        self.assertEqual(first, second)
        self.assertEqual(len(search(built, 'record', limit=1)), 1)

    def test_stopwords_and_empty_queries_return_nothing(self):
        built = index([sample()])
        self.assertEqual(search(built, 'the of and'), [])
        self.assertEqual(search(built, ''), [])


class TestLookup(unittest.TestCase):
    def test_lookup_by_full_id(self):
        built = index([sample()])
        self.assertEqual(by_id(built, 'oln:test-node:claim:vaccine-record:c1')['claim'], 'c1')

    def test_lookup_by_record_and_local_id(self):
        built = index([sample()])
        self.assertEqual(by_id(built, 'vaccine-record:c2')['claim'], 'c2')

    def test_unknown_and_ambiguous_ids_return_none(self):
        built = index([sample()])
        self.assertIsNone(by_id(built, 'no-such-claim'))
        other = record(id='other', title='Other', review_status='approved',
                       claims=[{'id': 'c1', 'text': 'Another claim.'}], evidence=[])
        self.assertIsNone(by_id(index([sample(), other]), 'c1'))


class TestBuildOutput(unittest.TestCase):
    def test_record_page_carries_a_claim_anchor_and_claims_json_is_written(self):
        from core.build import build
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='anchored', title='Anchored', review_status='approved',
                claims=[{'id': 'c1', 'text': 'A claim with an anchor.'}],
                evidence=[{'url': 'https://example.org/e', 'type': 'research',
                           'stance': 'supports', 'summary': 'Supports it.', 'claim': 'c1',
                           'review_status': 'approved', 'visibility': 'public'}])])
            out = pathlib.Path(d) / 'site'
            build(root, out=out)
            page = (out / 'records/anchored/index.html').read_text(encoding='utf-8')
            self.assertIn('id="claim-c1"', page)
            written = json.loads((out / 'claims.json').read_text(encoding='utf-8'))
            self.assertEqual(written['claim_count'], 1)
            self.assertTrue(written['snapshot_id'])
            self.assertTrue(written['claims'][0]['url'].endswith('/records/anchored/#claim-c1'))


if __name__ == '__main__':
    unittest.main()
