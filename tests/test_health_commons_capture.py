import json
import unittest

from core.build import records as public_records
from core.mcp_server import _call
from core.model import ROOT, iter_records, load
from core.validate import validate_tree

IS_TEMPLATE = load(ROOT / 'config/node.json').get('id') == 'example-node'
EHR = 'ehr' + 'con'


NEW_RECORDS = {
    'dhcf-citizens-own-their-health',
    'dhcf-defining-open-digital-health-commons',
    'dhcf-digital-health-landscape',
    'dhcf-role-of-custodians',
    'apperta-defining-an-open-platform',
    'apperta-coproduction-personal-health-record',
    'apperta-custodian-model',
    'openuk-open-digital-approach-nhs',
    f'dhcf-{EHR}24-video-library',
    f'{EHR}25-public-materials',
    f'{EHR}26-public-materials',
    'health-commons-funding-after-launch',
    'patient-record-portability-evidence-gap',
    'drupal-apperta-contribution-credit-is-not-authority',
    'dhcf-manifesto-missing-information-denominator',
}

SOURCE_ID_TO_URL = {
    'dhcf-citizens-own-their-health':
        'https://dhcf.eu/publications/files/citizens-own-their-health.pdf',
    'dhcf-defining-open-digital-health-commons':
        'https://dhcf.eu/publications/files/defining-the-open-digital-health-commons.pdf',
    'dhcf-digital-health-landscape':
        'https://dhcf.eu/publications/files/the-digital-health-landscape.pdf',
    'dhcf-role-of-custodians':
        'https://dhcf.eu/publications/files/the-role-of-the-custodians.pdf',
    'apperta-defining-an-open-platform':
        'https://apperta.org/assets/Apperta_Defining_an_Open_Platform.pdf',
    'apperta-coproduction-personal-health-record':
        'https://apperta.org/assets/Apperta_A_Blueprint_for_a_Co-produced_Personal_Health_Record_Ecosystem.pdf',
    'apperta-custodian-model':
        'https://apperta.org/assets/Apperta_Custodian_Model.pdf',
}


def load_new():
    found = {}
    for path, record, _error in iter_records(ROOT):
        if isinstance(record, dict) and record.get('id') in NEW_RECORDS:
            found[record['id']] = record
    return found


@unittest.skipIf(IS_TEMPLATE, 'this is the blank template, not the source node')
class TestHealthCommonsCapture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_new()

    def test_all_primary_sources_are_captured_as_pending_records(self):
        self.assertEqual(set(self.records), NEW_RECORDS)
        for record_id, url in SOURCE_ID_TO_URL.items():
            record = self.records[record_id]
            self.assertEqual(record['review_status'], 'pending')
            self.assertEqual(record['visibility'], 'public')
            self.assertEqual(record['series'], 'health-commons')
            self.assertNotIn('review_history', record)
            self.assertNotIn('needs_review', record)
            self.assertIn(url, [s['url'] for s in record['sources']])
            self.assertTrue(record.get('claims'), record_id)
            self.assertTrue(record.get('evidence'), record_id)
            self.assertTrue(all(e['review_status'] == 'pending'
                                for e in record['evidence']), record_id)
            self.assertTrue(all(e.get('visibility') == 'public'
                                for e in record['evidence']), record_id)

    def test_lessons_record_the_qualified_answers_without_claiming_review(self):
        funding = self.records['health-commons-funding-after-launch']
        self.assertIn('No single funding model', json.dumps(funding['evidence']))
        self.assertIn('partner supplier', funding['summary'])
        self.assertIn('Drupal', funding['summary'])
        portability = self.records['patient-record-portability-evidence-gap']
        self.assertIn('request for comments', portability['summary'])
        self.assertIn('seven-day', portability['summary'])
        self.assertIn('observed', portability['summary'])
        denominator = self.records['dhcf-manifesto-missing-information-denominator']
        text = json.dumps(denominator['claims']) + denominator['summary']
        for number in ('1,161', '175', '20.5', '66 million', 'tentative'):
            self.assertIn(number, text)
        rights = self.records['drupal-apperta-contribution-credit-is-not-authority']
        self.assertIn('not a vote or approval', rights['summary'])
        self.assertIn('Design Authority', json.dumps(rights['claims']))

    def test_new_records_are_not_in_public_exports_or_mcp_search(self):
        public_ids = {r['id'] for r in public_records(ROOT)}
        self.assertFalse(public_ids & NEW_RECORDS)
        for query in ('DHCF', 'Apperta', 'custodianship', 'Drupal contribution credit'):
            result = _call(ROOT, 'search_records', {'query': query, 'limit': 100})
            payload = json.loads(result['content'][0]['text'])
            hits = payload if isinstance(payload, list) else payload.get('records', [])
            ids = {hit.get('id') for hit in hits}
            self.assertFalse(ids & NEW_RECORDS, query)

    def test_evidence_claim_links_and_validation_are_clean(self):
        for record_id, record in self.records.items():
            claim_ids = {c['id'] for c in record.get('claims', [])}
            for evidence in record.get('evidence', []):
                self.assertIn(evidence['claim'], claim_ids, record_id)
                self.assertIn('locator', evidence, record_id)
                self.assertEqual(evidence['review_status'], 'pending', record_id)
        errors, warnings = validate_tree(ROOT)
        self.assertEqual(errors, [])
        for record_id in NEW_RECORDS:
            self.assertFalse(any(record_id in warning for warning in warnings), record_id)

    def test_source_map_has_mermaid_and_text_equivalent(self):
        text = (ROOT / 'docs/health-commons/SOURCE-MAP.md').read_text(encoding='utf-8')
        self.assertIn('```mermaid', text)
        self.assertIn('accTitle:', text)
        self.assertIn('accDescr:', text)
        self.assertIn('**Text equivalent.**', text)
        for record_id in ('dhcf-digital-health-landscape', 'dhcf-role-of-custodians',
                          'openuk-open-digital-approach-nhs', 'drupal-apperta-contribution-credit-is-not-authority'):
            self.assertIn(record_id, text)
        self.assertIn('not evidence of attendance, truth or', text)
        self.assertIn(EHR + '25', text.lower())
        self.assertIn(EHR + '26', text.lower())


if __name__ == '__main__':
    unittest.main()
