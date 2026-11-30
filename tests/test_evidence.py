import json, tempfile, unittest

from core.build import build
from core.validate import validate_record
from tests.support import node, record

EVIDENCE = {
    'url': 'https://example.org/spec',
    'type': 'standard',
    'stance': 'supports',
    'summary': 'Defines the behaviour the record describes.',
    'limitations': 'A specification, not a deployment test.',
    'visibility': 'public',
    'review_status': 'approved',
}


class TestRendering(unittest.TestCase):
    def test_verification_and_evidence_are_shown(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='checked', review_status='approved',
                verification='partially-verified',
                verification_note='Checked the specification; no deployment was tested.',
                evidence=[EVIDENCE])])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('Verification: partially verified', html)
            self.assertIn('Checked the specification; no deployment was tested.', html)
            self.assertIn('What supports this', html)
            self.assertIn('<strong>Supports</strong>', html)
            self.assertIn('>Standard</a>', html)
            self.assertIn('Limitation:', html)
            self.assertIn('A specification, not a deployment test.', html)

    def test_unverified_records_say_what_approval_means(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='plain', review_status='approved')])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('Verification: unverified', html)
            self.assertIn('does not mean the claim was tested or verified', html)

    def test_challenges_stance_is_visible(self):
        challenge = dict(EVIDENCE, stance='challenges', type='primary-documentation',
                         summary='The project itself says a core target is not a site outcome.')
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='pair', review_status='approved',
                                   verification='partially-verified',
                                   verification_note='Read the project page.',
                                   evidence=[EVIDENCE, challenge])])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('<strong>Challenges</strong>', html)
            self.assertIn('<strong>Supports</strong>', html)


class TestClaims(unittest.TestCase):
    def test_claims_group_their_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            first = dict(EVIDENCE, claim='one', summary='Supports the first claim.')
            second = dict(EVIDENCE, claim='two', stance='challenges',
                          summary='Challenges the second claim.')
            loose = dict(EVIDENCE, summary='Supports the record overall.')
            rich = record(id='claims', review_status='approved',
                          verification='partially-verified',
                          verification_note='Specifications read.',
                          claims=[{'id': 'one', 'text': 'The first assertion.'},
                                  {'id': 'two', 'text': 'The second assertion.'}],
                          evidence=[first, second, loose])
            root = node(d, [rich])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('The first assertion.', html)
            self.assertIn('The second assertion.', html)
            self.assertIn('Supports the first claim.', html)
            self.assertIn('<strong>Challenges</strong>', html)
            self.assertIn('Other evidence', html)
            self.assertIn('Supports the record overall.', html)

    def test_export_carries_claims_and_claim_links(self):
        with tempfile.TemporaryDirectory() as d:
            rich = record(id='claims', review_status='approved',
                          claims=[{'id': 'one', 'text': 'An assertion.'}],
                          evidence=[dict(EVIDENCE, claim='one')])
            root = node(d, [rich])
            build(root)
            exported = json.loads((root / 'site/resources.json').read_text())[0]
            self.assertEqual(exported['claims'][0]['id'], 'one')
            self.assertEqual(exported['evidence'][0]['claim'], 'one')

    def test_dangling_claim_reference_is_an_error(self):
        errors, _ = validate_record(record(
            claims=[{'id': 'one', 'text': 'An assertion.'}],
            evidence=[dict(EVIDENCE, claim='missing')]))
        self.assertTrue(any('is not one of this record' in e for e in errors))

    def test_duplicate_claim_ids_are_an_error(self):
        errors, _ = validate_record(record(
            claims=[{'id': 'one', 'text': 'A'}, {'id': 'one', 'text': 'B'}]))
        self.assertTrue(any('is a duplicate' in e for e in errors))

    def test_record_without_claims_keeps_the_old_heading(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='plain', review_status='approved',
                                   verification='partially-verified',
                                   verification_note='Read the spec.',
                                   evidence=[EVIDENCE])])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('What supports this', html)
            self.assertNotIn('Other evidence', html)


class TestAssistanceDisclosure(unittest.TestCase):
    def test_ai_assistance_is_rendered(self):
        assisted = record(id='assisted', review_status='approved',
                          assisted_by=[{'tool': 'DeepSeek Harness',
                                        'model': 'deepseek-flash', 'role': 'drafting'}])
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [assisted])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('AI-assisted: DeepSeek Harness (deepseek-flash), drafting', html)


class TestExport(unittest.TestCase):
    def test_verification_and_evidence_survive_export(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='checked', review_status='approved',
                                   verification='partially-verified',
                                   verification_note='Specification read.',
                                   evidence=[EVIDENCE])])
            build(root)
            exported = json.loads((root / 'site/resources.json').read_text())[0]
            self.assertEqual(exported['verification'], 'partially-verified')
            self.assertEqual(exported['verification_note'], 'Specification read.')
            self.assertEqual(exported['evidence'][0]['stance'], 'supports')
            self.assertEqual(exported['evidence'][0]['type'], 'standard')

    def test_unreviewed_evidence_is_not_exported(self):
        hidden = dict(EVIDENCE, review_status='pending')
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='checked', review_status='approved',
                                   evidence=[hidden])])
            build(root)
            exported = json.loads((root / 'site/resources.json').read_text())[0]
            self.assertEqual(exported['evidence'], [])


class TestEnforcement(unittest.TestCase):
    def test_build_refuses_verified_without_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='claims', review_status='approved',
                                   verification='verified',
                                   verification_note='Tested.')])
            with self.assertRaises(ValueError):
                build(root)

    def test_evidence_requires_a_stance(self):
        no_stance = dict(EVIDENCE)
        no_stance.pop('stance')
        errors, _ = validate_record(record(evidence=[no_stance]))
        self.assertTrue(any('stance must be one of' in e for e in errors))


if __name__ == '__main__':
    unittest.main()
