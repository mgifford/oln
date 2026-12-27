import json
import tempfile
import unittest
from pathlib import Path

from core.build import build, records as public_records
from core.model import ROOT, iter_records, load


IS_TEMPLATE = load(ROOT / 'config/node.json').get('id') == 'example-node'

NEW_RECORDS = {
    'nni-indigenous-data-sovereignty-governance',
    'sfu-indigenous-data-sovereignty-guide',
    'iwgia-indigenous-world-2026-data-sovereignty',
    'uoft-indigenous-data-sovereignty-guide',
    'nwac-indigenous-data-sovereignty-toolkit',
    'lowitja-indigenous-data-governance-sovereignty',
    'aiatsis-delivering-indigenous-data-sovereignty',
    'niaa-framework-governance-indigenous-data',
    'indigenous-data-sovereignty-right-health-canada',
    'utexas-indigenous-data-sovereignty-guide',
    'nnlm-data-sovereignty-glossary',
    'healthinfonet-data-governance-sovereignty',
    'indigenous-data-learning-health-systems',
    'jansen-indigenous-data-sovereignty-maori-health',
    'ahcj-data-sovereignty-glossary',
    'ichr-indigenous-health-data-governance-toolkit',
    'cchl-indigenous-data-sovereignty-webinar',
    'bcfn-trustworthy-data-relationships',
}

SOURCE_URLS = {
    'nni-indigenous-data-sovereignty-governance':
        'https://nni.arizona.edu/our-work/research-policy-analysis/indigenous-data-sovereignty-governance',
    'sfu-indigenous-data-sovereignty-guide':
        'https://www.lib.sfu.ca/help/publish/research-data-management/indigenous-data-sovereignty',
    'iwgia-indigenous-world-2026-data-sovereignty':
        'https://www.iwgia.org/en/news/iw-2026-indigenous-data-sovereignty',
    'uoft-indigenous-data-sovereignty-guide':
        'https://guides.library.utoronto.ca/indigenousstudies/datasovereignty',
    'nwac-indigenous-data-sovereignty-toolkit':
        'https://nwac-afac.ca/assets-documents/Indigenous-Data-Sovereignty-Toolkit-EN.pdf',
    'lowitja-indigenous-data-governance-sovereignty':
        'https://lowitja.org.au/wp-content/uploads/2023/10/328550_data-governance-and-sovereignty.pdf',
    'aiatsis-delivering-indigenous-data-sovereignty':
        'https://aiatsis.gov.au/publication/116530',
    'niaa-framework-governance-indigenous-data':
        'https://www.niaa.gov.au/resource-centre/framework-governance-indigenous-data',
    'indigenous-data-sovereignty-right-health-canada':
        'https://www.thelancet.com/journals/lanam/article/PIIS2667-193X(25)00346-1/fulltext',
    'utexas-indigenous-data-sovereignty-guide':
        'https://guides.lib.utexas.edu/c.php?g=1443122&p=10725077',
    'nnlm-data-sovereignty-glossary':
        'https://www.nnlm.gov/resources/data/data-glossary/data-sovereignty',
    'healthinfonet-data-governance-sovereignty':
        'https://healthinfonet.ecu.edu.au/learn/cultural-ways/data-sovereignty/',
    'indigenous-data-learning-health-systems':
        'https://www.annfammed.org/content/annalsfm/24/2/88.full.pdf',
    'jansen-indigenous-data-sovereignty-maori-health':
        'https://www.jstor.org/content/oa_chapter_edited/j.ctt1q1crgf.18?seq=1',
    'ahcj-data-sovereignty-glossary':
        'https://healthjournalism.org/glossary-terms/data-sovereignty/',
    'ichr-indigenous-health-data-governance-toolkit':
        'https://cpcrn-rcrsp.ca/wp-content/uploads/2024/01/ICHR_Toolkit_IndigenousHealthDataGovernance.pdf',
    'cchl-indigenous-data-sovereignty-webinar':
        'https://cchl-ccls.ca/event/healthcare-management-forum-from-commitment-to-practice-advancing-indigenous-data-sovereignty-in-health-systems/',
    'bcfn-trustworthy-data-relationships':
        'https://bcfnrigc.ca/blog/trustworthy-data-relationships',
}


def load_new():
    found = {}
    for _path, record, _error in iter_records(ROOT):
        if isinstance(record, dict) and record.get('id') in NEW_RECORDS:
            found[record['id']] = record
    return found


@unittest.skipIf(IS_TEMPLATE, 'this is the blank template, not the source node')
class TestIndigenousDataCapture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_new()
        cls.topics = json.loads((ROOT / 'config/topics.json').read_text(encoding='utf-8'))

    def test_new_topic_exists_and_pins_two_health_links(self):
        topics = {item['id']: item for item in self.topics['topics']}
        self.assertIn('indigenous-data', topics)
        self.assertTrue(topics['indigenous-data'].get('description'))
        health = topics['health']
        self.assertIn('indigenous-data', health.get('related_topics', []))
        self.assertIn('indigenous-health', health.get('related_topics', []))

    def test_every_distinct_source_has_one_pending_public_record(self):
        self.assertEqual(set(self.records), NEW_RECORDS)
        for record_id, url in SOURCE_URLS.items():
            record = self.records[record_id]
            self.assertEqual(record['review_status'], 'pending', record_id)
            self.assertEqual(record['visibility'], 'public', record_id)
            self.assertEqual([s['url'] for s in record['sources']], [url], record_id)
            self.assertTrue(record['sources'][0].get('position'), record_id)
            self.assertTrue(record.get('summary'), record_id)
            self.assertTrue(record.get('assisted_by'), record_id)
            self.assertIn('indigenous-data', record['topics'], record_id)
            self.assertIn('health', record['topics'], record_id)
            self.assertIn('indigenous', record['topics'], record_id)
            self.assertIn('data-governance', record['topics'], record_id)

    def test_research_records_keep_claims_and_evidence_pending(self):
        for record_id in ('indigenous-data-sovereignty-right-health-canada',
                          'indigenous-data-learning-health-systems'):
            record = self.records[record_id]
            claims = {claim['id'] for claim in record.get('claims', [])}
            self.assertTrue(claims, record_id)
            self.assertTrue(record.get('evidence'), record_id)
            for evidence in record['evidence']:
                self.assertIn(evidence['claim'], claims, record_id)
                self.assertEqual(evidence['review_status'], 'pending', record_id)
                self.assertEqual(evidence['visibility'], 'public', record_id)
                self.assertTrue(evidence.get('locator'), record_id)

    def test_the_sage_article_is_not_duplicated(self):
        public_ids = {row['id'] for row in public_records(ROOT)}
        self.assertIn('indigenous-data-sovereignty-in-practice', public_ids)
        self.assertNotIn('indigenous-data-sovereignty-in-practice', NEW_RECORDS)
        for record in self.records.values():
            self.assertNotIn('10.1177/08404704261444735',
                             json.dumps(record.get('sources', [])))

    def test_new_records_are_not_public(self):
        public_ids = {row['id'] for row in public_records(ROOT)}
        self.assertFalse(public_ids & NEW_RECORDS)

    def test_preview_shows_the_section_from_the_health_page(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / 'preview'
            build(ROOT, preview=True, out=out)
            health = (out / 'topics/health.html').read_text(encoding='utf-8')
            self.assertIn('href="indigenous-data.html">Indigenous data</a>', health)
            topic = (out / 'topics/indigenous-data.html').read_text(encoding='utf-8')
            self.assertIn('19 records tagged Indigenous data', topic)
            for record_id in NEW_RECORDS:
                self.assertIn(f'records/{record_id}/', topic)
            threads = (out / 'learning-threads.html').read_text(encoding='utf-8')
            self.assertIn('Indigenous data sovereignty: from rights to infrastructure',
                          threads)
            self.assertIn('records/indigenous-data-sovereignty-synthesis/',
                          threads)

    def test_cross_source_synthesis_stays_pending_and_keeps_claims_pending(self):
        record = json.loads(
            (ROOT / 'knowledge/indigenous-data-sovereignty-synthesis.json').read_text(
                encoding='utf-8'))
        self.assertEqual(record['review_status'], 'pending')
        self.assertEqual(record['visibility'], 'public')
        self.assertIn('synthesis', record['learning'])
        self.assertIn('indigenous-data', record['topics'])
        self.assertGreaterEqual(len(record['sources']), 20)
        claim_ids = {claim['id'] for claim in record['claims']}
        self.assertTrue(claim_ids)
        self.assertTrue(record['evidence'])
        for evidence in record['evidence']:
            self.assertIn(evidence['claim'], claim_ids)
            self.assertEqual(evidence['review_status'], 'pending')
        for source in record['sources']:
            self.assertTrue(source.get('position'), source['url'])


if __name__ == '__main__':
    unittest.main()
