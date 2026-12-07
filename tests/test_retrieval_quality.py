import json, unittest

from core.model import ROOT, iter_records

QUALITY = ROOT / 'config/retrieval-quality.json'


@unittest.skipUnless(QUALITY.is_file(), 'this node has no retrieval-quality task set')
class TestRetrievalQualityConfig(unittest.TestCase):
    def test_thirteen_tasks_have_approved_anchor_records(self):
        config = json.loads(QUALITY.read_text(encoding='utf-8'))
        approved = {record['id'] for _, record, _error in iter_records(ROOT)
                    if isinstance(record, dict) and record.get('review_status') == 'approved'}
        tasks = config.get('tasks') or []
        self.assertEqual(len(tasks), 13)
        self.assertEqual(len({task['id'] for task in tasks}), 13)
        for task in tasks:
            self.assertTrue(task.get('query'), task['id'])
            self.assertIn(task['anchor'], approved, task['id'])


if __name__ == '__main__':
    unittest.main()
