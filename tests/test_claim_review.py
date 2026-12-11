import json
import tempfile
import unittest
from pathlib import Path

from core import claim_review as CR
from core import updates
from core.validate import validate_record
from tests.support import node, record

EVIDENCE = {
    'url': 'https://example.org/source',
    'type': 'primary-documentation',
    'stance': 'supports',
    'summary': 'The source states the rule.',
    'quote': 'Agencies must publish the plan by March.',
    'revision': 'rev-42',
    'locator': 'Section 2',
    'visibility': 'public',
    'review_status': 'approved',
}


def make_record(**overrides):
    base = record(
        id='r1', type='resource', review_status='pending',
        title='A record', summary='The author concludes the rule applies everywhere.',
        notes='Private working notes that should not brief a reviewer.',
        claims=[{'id': 'c1', 'text': 'The rule applies to agencies.'}],
        evidence=[{**EVIDENCE, 'claim': 'c1'}],
    )
    base.update(overrides)
    return base


class ClaimReviewTests(unittest.TestCase):
    def test_pending_record_is_reviewed_in_place(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, [make_record()])
            result = CR.add_review(root, 'r1', 'c1', 'confirmed', 'person', 'Reviewer A',
                                   note='Read the passage at the recorded revision.',
                                   independent=True)
            self.assertFalse(result['staged'])
            saved = json.loads((Path(tmp) / 'knowledge/r1.json').read_text())
        review = saved['claims'][0]['review']
        self.assertEqual(review['status'], 'confirmed')
        self.assertEqual(review['method'], 'person')
        self.assertTrue(review['independent'])
        self.assertEqual(review['by'], 'Reviewer A')

    def test_second_review_keeps_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, [make_record()])
            CR.add_review(root, 'r1', 'c1', 'qualified', 'person', 'Reviewer A',
                          note='Only some agencies.')
            CR.add_review(root, 'r1', 'c1', 'confirmed', 'person', 'Reviewer B',
                          note='Checked the later revision.', reason='Revision 2 narrowed scope.')
            saved = json.loads((Path(tmp) / 'knowledge/r1.json').read_text())
        claim = saved['claims'][0]
        self.assertEqual(claim['review']['status'], 'confirmed')
        self.assertEqual(claim['review']['by'], 'Reviewer B')
        self.assertEqual(claim['review_history'][0]['status'], 'qualified')
        self.assertEqual(claim['review_history'][0]['reason'], 'Revision 2 narrowed scope.')

    def test_approved_record_is_staged_not_edited(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, [make_record(review_status='approved')])
            CR.add_review(root, 'r1', 'c1', 'confirmed', 'person', 'Reviewer A')
            saved = json.loads((Path(tmp) / 'knowledge/r1.json').read_text())
            staged = updates.load_update(root, 'r1')
        self.assertNotIn('review', saved['claims'][0])
        self.assertEqual(staged['status'], 'pending')
        self.assertEqual(staged['set_fields']['claims'][0]['review']['status'], 'confirmed')

    def test_ai_assisted_review_is_recorded_as_such(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, [make_record()])
            CR.add_review(root, 'r1', 'c1', 'challenged', 'ai-assisted', 'Model X',
                          note='A second model disagreed with the first.',
                          independent=False)
            saved = json.loads((Path(tmp) / 'knowledge/r1.json').read_text())
        review = saved['claims'][0]['review']
        self.assertEqual(review['method'], 'ai-assisted')
        self.assertFalse(review['independent'])


class PacketTests(unittest.TestCase):
    def test_packet_omits_the_author_conclusion_and_prior_note(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, [make_record()])
            CR.add_review(root, 'r1', 'c1', 'qualified', 'person', 'Reviewer A',
                          note='This is the earlier reviewer conclusion.')
            pkt = CR.packet(root, 'r1', 'c1')
        text = CR.markdown(pkt)
        self.assertIn('The rule applies to agencies.', text)
        self.assertIn('Agencies must publish the plan by March.', text)
        self.assertIn('rev-42', text)
        self.assertNotIn('concludes the rule applies everywhere', text)
        self.assertNotIn('Private working notes', text)
        self.assertNotIn('earlier reviewer conclusion', text)

    def test_private_evidence_is_excluded_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            private = {**EVIDENCE, 'claim': 'c1', 'url': 'https://example.org/private',
                       'visibility': 'private'}
            root = node(tmp, [make_record(evidence=[{**EVIDENCE, 'claim': 'c1'}, private])])
            without = CR.packet(root, 'r1', 'c1')
            with_private = CR.packet(root, 'r1', 'c1', include_private=True)
        self.assertEqual(len(without['evidence']), 1)
        self.assertEqual(len(with_private['evidence']), 2)

    def test_packet_is_not_a_finding(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, [make_record()])
            pkt = CR.packet(root, 'r1', 'c1')
        self.assertFalse(pkt['review_recorded'])
        self.assertIn('not a review and not a finding', ' '.join(pkt['limits']))


class ValidationTests(unittest.TestCase):
    def test_qualified_review_needs_a_note(self):
        item = make_record()
        item['claims'][0]['review'] = {'status': 'qualified', 'method': 'person',
                                       'by': 'A', 'at': '2026-12-09'}
        errors, _ = validate_record(item)
        self.assertTrue(any('needs a note' in error for error in errors))

    def test_review_needs_a_method_and_a_reviewer(self):
        item = make_record()
        item['claims'][0]['review'] = {'status': 'confirmed', 'at': '2026-12-09'}
        errors, _ = validate_record(item)
        self.assertTrue(any('method must be' in error for error in errors))
        self.assertTrue(any('.by is required' in error for error in errors))

    def test_ai_assisted_independence_warns(self):
        item = make_record()
        item['claims'][0]['review'] = {'status': 'confirmed', 'method': 'ai-assisted',
                                       'by': 'Model X', 'at': '2026-12-09',
                                       'independent': True}
        _errors, warnings = validate_record(item)
        self.assertTrue(any('not independent by default' in warning for warning in warnings))

    def test_revalidation_state_and_date_are_checked(self):
        item = make_record()
        item['evidence'][0]['revalidation'] = {'state': 'made-up', 'checked_at': 'yesterday'}
        _errors, warnings = validate_record(item)
        self.assertTrue(any('revalidation.state' in warning for warning in warnings))
        self.assertTrue(any('revalidation.checked_at' in warning for warning in warnings))

    def test_upstream_requires_a_revision_and_ids(self):
        item = make_record(upstream={'project': 'upstream'})
        errors, _ = validate_record(item)
        self.assertTrue(any('upstream.revision' in error for error in errors))
        self.assertTrue(any('upstream.ids' in error for error in errors))


if __name__ == '__main__':
    unittest.main()
