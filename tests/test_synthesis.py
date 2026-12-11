import tempfile
import unittest

from core.synthesis import check_text
from tests.support import node, record

QUOTE = 'Agencies must publish the plan by March.'


def rows():
    return [
        record(
            id='r1', type='resource', review_status='approved',
            title='Plan rule', summary='The rule requires a published plan.',
            claims=[
                {'id': 'c1', 'text': 'Agencies must publish the plan by March.',
                 'review': {'status': 'confirmed', 'method': 'person', 'by': 'Reviewer',
                            'at': '2026-12-09', 'independent': True}},
                {'id': 'c2', 'text': 'The rule applies to every agency.',
                 'review': {'status': 'qualified', 'method': 'person', 'by': 'Reviewer',
                            'at': '2026-12-09', 'note': 'Some agencies are exempt.'}},
            ],
            evidence=[
                {'url': 'https://example.org/source', 'type': 'primary-documentation',
                 'stance': 'supports', 'claim': 'c1', 'summary': 'The plan rule.',
                 'quote': QUOTE, 'visibility': 'public', 'review_status': 'approved'},
                {'url': 'https://example.org/challenge', 'type': 'research',
                 'stance': 'challenges', 'claim': 'c2',
                 'summary': 'Two agencies are exempt.', 'visibility': 'public',
                 'review_status': 'approved',
                 'revalidation': {'state': 'passage-removed', 'checked_at': '2026-12-09'}},
            ]),
        record(id='r-private', visibility='private', type='resource',
               review_status='approved', title='Private', summary='Private summary.',
               evidence=[{'url': 'https://example.org/private', 'type': 'research',
                          'stance': 'supports', 'summary': 'Private.',
                          'quote': 'A secret sentence that must never be quoted.',
                          'visibility': 'private', 'review_status': 'approved'}]),
    ]


def problems(text):
    with tempfile.TemporaryDirectory() as tmp:
        root = node(tmp, rows())
        return check_text(root, text)


class SynthesisTests(unittest.TestCase):
    def test_supported_claim_and_quote_pass(self):
        found = problems(f'Agencies must publish the plan by March [r1#c1].')
        self.assertEqual([p for p in found if p['severity'] == 'error'], [])

    def test_number_must_be_in_the_cited_scope(self):
        found = problems('The plan covers 17 agencies [r1#c1].')
        self.assertTrue(any('number 17' in p['message'] for p in found))

    def test_quotation_must_be_in_the_cited_scope(self):
        found = problems('The source says "Agencies must publish the plan by April" [r1#c1].')
        self.assertTrue(any('not in the cited scope' in p['message'] for p in found))

    def test_missing_claim_is_an_error(self):
        found = problems('A claim that does not exist [r1#nope].')
        self.assertTrue(any('has no claim nope' in p['message'] for p in found))

    def test_missing_record_is_an_error(self):
        found = problems('A record that does not exist [no-such-record].')
        self.assertTrue(any('names no record' in p['message'] for p in found))

    def test_private_record_cannot_be_cited(self):
        found = problems('A private claim [r-private].')
        self.assertTrue(any('not a public record' in p['message'] for p in found))

    def test_private_evidence_quotation_is_an_error(self):
        found = problems('A report repeats "A secret sentence that must never be quoted."')
        self.assertTrue(any('private evidence' in p['message'] for p in found))

    def test_verification_language_is_checked_against_the_claim(self):
        found = problems('This is verified [r1#c2].')
        self.assertTrue(any('uses verification language' in p['message'] for p in found))

    def test_challenging_evidence_must_not_be_silent(self):
        found = problems('The rule applies to every agency [r1#c2].')
        self.assertTrue(any('challenging evidence' in p['message'] for p in found))

    def test_stale_evidence_is_flagged(self):
        found = problems('The rule applies to every agency [r1#c2].')
        self.assertTrue(any('may be stale' in p['message'] for p in found))

    def test_pending_evidence_cannot_support_a_quotation(self):
        items = rows()
        items[0]['evidence'].append({
            'url': 'https://example.org/pending', 'type': 'research',
            'stance': 'supports', 'claim': 'c1', 'summary': 'Unreviewed.',
            'quote': 'An unreviewed passage that should not support a public report.',
            'visibility': 'public', 'review_status': 'pending'})
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, items)
            found = check_text(root, 'The source says "An unreviewed passage that '
                                     'should not support a public report." [r1#c1].')
        self.assertTrue(any('not in the cited scope' in p['message'] for p in found))

    def test_uncited_paragraph_warns(self):
        found = problems('An introductory paragraph with no citation.')
        self.assertTrue(any('no citation' in p['message'] for p in found))


if __name__ == '__main__':
    unittest.main()
