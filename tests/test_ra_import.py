import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from core.ra_import import import_selection, load_archive, write_import
from core.validate import validate_record
from tests.support import node

FIXTURE = Path(__file__).resolve().parent / 'fixtures/research-archive-example'
UPSTREAM = '540083ad27bf6714876650100b4e146f596f823e'


def digest(directory):
    value = hashlib.sha256()
    for path in sorted(Path(directory).rglob('*')):
        if path.is_file():
            value.update(path.read_bytes())
    return value.hexdigest()


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)
        self.root = node(self.directory, [])

    def run_import(self, **selection):
        selection.setdefault('now', '2026-12-09')
        report, candidates = import_selection(
            self.root, FIXTURE, sources=selection.pop('sources', []),
            points=selection.pop('points', []), facts=selection.pop('facts', []),
            questions=selection.pop('questions', []),
            conflicts=selection.pop('conflicts', []), **selection)
        return report, candidates, write_import(self.root, report, candidates)

    def read(self, record_id):
        return json.loads((Path(self.directory) / 'knowledge' / f'{record_id}.json')
                          .read_text(encoding='utf-8'))

    def test_imported_records_are_pending_and_attributed(self):
        report, _candidates, written = self.run_import(
            sources=['plain-writing-act'], points=['p001', 'p002'], facts=['f001'],
            questions=['q001'], conflicts=['c001'])
        self.assertEqual(written, ['c001', 'plain-writing-act', 'q001'])
        record = self.read('plain-writing-act')
        self.assertEqual(record['review_status'], 'pending')
        self.assertEqual(record['upstream']['revision'], UPSTREAM)
        self.assertEqual(record['upstream']['license'], 'MIT')
        self.assertEqual(record['upstream']['ids']['points'], ['p001', 'p002'])
        self.assertEqual(record['upstream']['status']['verification'], 'verified')
        self.assertEqual([claim['id'] for claim in record['claims']],
                         ['p001', 'p002', 'fact-f001'])
        for claim in record['claims']:
            self.assertEqual(claim['review']['status'], 'unreviewed')
            self.assertIn('not an OLN review', claim['review']['note'])
        errors, _warnings = validate_record(record)
        self.assertEqual(errors, [])

    def test_quotation_and_source_revision_are_preserved(self):
        self.run_import(sources=['plain-writing-act'], points=['p001'])
        record = self.read('plain-writing-act')
        evidence = record['evidence'][0]
        self.assertEqual(evidence['quote'], 'Approved October 13, 2010.')
        self.assertEqual(evidence['content_hash'],
                         'ec1f5172f3e5be56718c13a9352c99b7f064a4b7974165b36ac3401e9d1051ff')
        self.assertEqual(evidence['accessed'], '2026-11-30')
        self.assertEqual(evidence['review_status'], 'pending')
        self.assertEqual(evidence['retrieval_status'], 'not-checked')
        self.assertNotIn('sources/law--plain-writing-act', json.dumps(record))

    def test_only_selected_points_are_imported(self):
        self.run_import(sources=['plain-writing-act'], points=['p001'])
        record = self.read('plain-writing-act')
        self.assertEqual([claim['id'] for claim in record['claims']], ['p001'])

    def test_point_without_its_source_is_skipped(self):
        report, _candidates, written = self.run_import(points=['p001'])
        self.assertEqual(written, [])
        self.assertTrue(any('needs its source' in message for message in report['skipped']))

    def test_second_import_is_a_duplicate(self):
        self.run_import(sources=['plain-writing-act'], points=['p001'])
        before = digest(Path(self.directory) / 'knowledge')
        report, _candidates, written = self.run_import(
            sources=['plain-writing-act'], points=['p001'])
        after = digest(Path(self.directory) / 'knowledge')
        self.assertEqual(written, [])
        self.assertEqual(report['duplicates'], ['plain-writing-act'])
        self.assertEqual(before, after)

    def test_changed_upstream_is_reported_not_overwritten(self):
        self.run_import(sources=['plain-writing-act'], points=['p001'])
        path = Path(self.directory) / 'knowledge/plain-writing-act.json'
        original = path.read_text(encoding='utf-8')
        report, _candidates, written = self.run_import(
            sources=['plain-writing-act'], points=['p001', 'p002'])
        self.assertEqual(written, [])
        self.assertEqual(report['changed'], ['plain-writing-act'])
        self.assertEqual(path.read_text(encoding='utf-8'), original)

    def test_upstream_directory_is_unchanged(self):
        before = digest(FIXTURE)
        self.run_import(sources=['plain-writing-act'], points=['p001'])
        self.assertEqual(digest(FIXTURE), before)

    def test_import_is_deterministic_except_the_capture_date(self):
        first, _c1, _w1 = self.run_import(
            sources=['plain-writing-act'], points=['p001'], now='2026-12-09')
        first_record = self.read('plain-writing-act')
        self.root = node(tempfile.mkdtemp(), [])
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.directory = str(self.root)
        second, _c2, _w2 = self.run_import(
            sources=['plain-writing-act'], points=['p001'], now='2026-12-10')
        second_record = self.read('plain-writing-act')
        self.assertEqual(first_record['upstream']['content_hash'],
                         second_record['upstream']['content_hash'])
        first_record.pop('captured_at')
        second_record.pop('captured_at')
        self.assertEqual(first_record, second_record)

    def test_conflict_keeps_its_upstream_terminology(self):
        self.run_import(conflicts=['c001'], sources=['plain-writing-act'])
        record = self.read('c001')
        self.assertEqual(record['type'], 'disagreement')
        self.assertEqual(record['relationship'], 'normative-disagreement')
        self.assertEqual(record['upstream']['status']['status'], 'not-a-conflict')
        self.assertIn('Same meaning', record['notes'])

    def test_question_keeps_its_status_and_open_question(self):
        self.run_import(questions=['q001'])
        record = self.read('q001')
        self.assertEqual(record['type'], 'question')
        self.assertEqual(record['question_status'], 'open')
        self.assertIn('annual plain writing compliance report', record['question'])


if __name__ == '__main__':
    unittest.main()
