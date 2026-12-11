import json
import tempfile
import unittest
from pathlib import Path

from core import mcp_server
from core.build import build
from core.revalidation import collect
from tests.support import node, record

PRIVATE_QUOTE = 'A private passage that must never be exported.'
PRIVATE_NOTE = 'A private reviewer conclusion.'
PUBLIC_QUOTE = 'A public passage that may be exported.'


def records():
    return [
        record(
            id='public', type='resource', review_status='approved', visibility='public',
            title='Public record', summary='A public record with mixed evidence.',
            claims=[
                {'id': 'c1', 'text': 'A public claim.',
                 'review': {'status': 'confirmed', 'method': 'person', 'by': 'Reviewer',
                            'at': '2026-12-09', 'note': 'A public review note.',
                            'visibility': 'public', 'independent': True}},
                {'id': 'c2', 'text': 'A claim with a private review.',
                 'review': {'status': 'qualified', 'method': 'person', 'by': 'Reviewer',
                            'at': '2026-12-09', 'note': PRIVATE_NOTE}},
            ],
            evidence=[
                {'url': 'https://example.org/public', 'type': 'primary-documentation',
                 'stance': 'supports', 'claim': 'c1', 'summary': 'Public evidence.',
                 'quote': PUBLIC_QUOTE, 'visibility': 'public', 'review_status': 'approved'},
                {'url': 'https://example.org/private', 'type': 'primary-documentation',
                 'stance': 'supports', 'claim': 'c2', 'summary': 'Private evidence.',
                 'quote': PRIVATE_QUOTE, 'visibility': 'private', 'review_status': 'approved'},
                {'url': 'https://example.org/pending', 'type': 'primary-documentation',
                 'stance': 'supports', 'claim': 'c2', 'summary': 'Pending evidence.',
                 'quote': 'A pending passage.', 'visibility': 'public',
                 'review_status': 'pending'},
            ]),
        record(id='secret', type='resource', review_status='approved', visibility='private',
               title='Private record', summary='A private record.',
               claims=[{'id': 'secret-claim', 'text': 'A secret claim.',
                        'review': {'status': 'confirmed', 'method': 'person', 'by': 'Reviewer',
                                   'at': '2026-12-09', 'note': PRIVATE_NOTE}}],
               evidence=[{'url': 'https://example.org/secret', 'type': 'research',
                          'stance': 'supports', 'claim': 'secret-claim',
                          'summary': 'Secret.', 'quote': PRIVATE_QUOTE,
                          'visibility': 'public', 'review_status': 'approved'}]),
        record(id='draft', type='resource', review_status='pending', visibility='public',
               title='Pending record', summary='A pending record.',
               evidence=[{'url': 'https://example.org/draft', 'type': 'research',
                          'stance': 'supports', 'summary': 'Draft.',
                          'quote': PRIVATE_QUOTE, 'visibility': 'public',
                          'review_status': 'approved'}]),
    ]


class PrivacyNewSurfacesTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = node(self.directory.name, records())
        build(self.root)

    def read(self, relative):
        return (Path(self.directory.name) / 'site' / relative).read_text(encoding='utf-8')

    def test_public_exports_carry_approved_public_evidence_only(self):
        resources = self.read('resources.json')
        self.assertIn(PUBLIC_QUOTE, resources)
        self.assertNotIn(PRIVATE_QUOTE, resources)
        self.assertNotIn('https://example.org/secret', resources)
        self.assertNotIn('https://example.org/private', resources)
        self.assertNotIn('https://example.org/pending', resources)
        self.assertNotIn('A pending passage.', resources)
        self.assertNotIn(PRIVATE_NOTE, resources)

    def test_claim_index_does_not_leak_private_review_notes(self):
        claims = self.read('claims.json')
        self.assertIn('A public review note.', claims)
        self.assertNotIn(PRIVATE_NOTE, claims)
        self.assertNotIn('secret-claim', claims)
        self.assertNotIn(PRIVATE_QUOTE, claims)

    def test_private_record_page_is_not_built(self):
        self.assertFalse((Path(self.directory.name) / 'site/records/secret/index.html').exists())
        self.assertFalse((Path(self.directory.name) / 'site/records/draft/index.html').exists())

    def test_bundles_do_not_leak_private_evidence(self):
        for compact in (False, True):
            result = mcp_server.handle(self.root, 'tools/call', {
                'name': 'get_research_bundle',
                'arguments': {'record': 'public', 'limit': 5, 'depth': 0,
                              'compact': compact}})
            text = result['content'][0]['text']
            self.assertNotIn(PRIVATE_QUOTE, text)
            self.assertNotIn(PRIVATE_NOTE, text)
            self.assertNotIn('https://example.org/private', text)
            self.assertNotIn('https://example.org/secret', text)
            self.assertNotIn('https://example.org/pending', text)
            self.assertIn(PUBLIC_QUOTE, text)

    def test_revalidation_excludes_private_and_unapproved_evidence(self):
        items, skipped = collect(self.root, only_due=False)
        urls = [item['evidence']['url'] for item in items]
        self.assertEqual(urls, ['https://example.org/public'])
        self.assertGreaterEqual(skipped['private'], 3)


if __name__ == '__main__':
    unittest.main()
