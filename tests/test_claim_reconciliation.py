import json, tempfile, unittest

from core.build import build
from core.cli import main
from core.validate import validate_record
from tests.support import node, record

CLAIMS = [{'id': 'one', 'text': 'The first assertion.'},
          {'id': 'two', 'text': 'The second assertion.'}]


class TestClaimReconciliation(unittest.TestCase):
    def test_reconcile_one_claim_on_a_pending_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='r', claims=[dict(c) for c in CLAIMS])])
            self.assertEqual(main(['--root', str(root), 'reconcile', 'r', 'open',
                                   '--claim', 'one', '--note', 'Nodes differ here']), 0)
            saved = json.loads((root / 'knowledge/r.json').read_text())
            self.assertEqual(saved['claims'][0]['reconciliation']['status'], 'open')
            self.assertNotIn('reconciliation', saved['claims'][1])

    def test_reconcile_one_claim_on_a_published_record_is_staged(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='r', review_status='approved',
                                   claims=[dict(c) for c in CLAIMS])])
            self.assertEqual(main(['--root', str(root), 'reconcile', 'r', 'converged',
                                   '--claim', 'two', '--note', 'Agreed after checking']), 0)
            update = json.loads((root / 'knowledge/updates/r.json').read_text())
            claims = update['set_fields']['claims']
            self.assertEqual(claims[1]['reconciliation']['status'], 'converged')
            self.assertEqual(len(claims), 2)

    def test_unknown_claim_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='r', claims=[dict(c) for c in CLAIMS])])
            self.assertEqual(main(['--root', str(root), 'reconcile', 'r', 'open',
                                   '--claim', 'nope']), 1)

    def test_claim_reconciliation_needs_a_note_once_settled(self):
        claims = [{'id': 'one', 'text': 'A claim.',
                   'reconciliation': {'status': 'converged'}}]
        errors, _ = validate_record(record(claims=claims))
        self.assertTrue(any('claims[1]: a settled reconciliation needs a note' in e
                            for e in errors))

    def test_claim_difference_is_rendered(self):
        claims = [dict(CLAIMS[0], reconciliation={
            'status': 'open', 'note': 'Node A reads this differently'})]
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='r', title='R', review_status='approved',
                                   claims=claims)])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('Difference: open', html)
            self.assertIn('Node A reads this differently', html)


if __name__ == '__main__':
    unittest.main()
