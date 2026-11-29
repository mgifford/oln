import json, tempfile, unittest

from core.cli import main
from tests.support import node, record


def knowledge(root):
    return {p.stem: json.loads(p.read_text(encoding='utf-8'))
            for p in (root / 'knowledge').glob('*.json')}


class TestCapture(unittest.TestCase):
    def test_url_only_capture(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://example.org/some-article']), 0)
            saved = knowledge(root)
            self.assertEqual(len(saved), 1)
            created = next(iter(saved.values()))
            self.assertEqual(created['id'], 'some-article')
            self.assertEqual(created['review_status'], 'pending')
            self.assertEqual(created['visibility'], 'public')
            self.assertEqual(created['sources'], [{'url': 'https://example.org/some-article'}])
            self.assertTrue(created['captured_at'])

    def test_duplicate_url_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            url = 'https://example.org/some-article/'
            self.assertEqual(main(['--root', str(root), 'capture', url]), 0)
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://example.org/some-article']), 1)
            self.assertEqual(len(knowledge(root)), 1)

    def test_unsafe_url_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'capture', 'javascript:alert(1)']), 2)
            self.assertEqual(knowledge(root), {})

    def test_id_collision_gets_a_suffix(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='some-article')])
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://elsewhere.example/some-article']), 0)
            self.assertIn('some-article-2', knowledge(root))


class TestReflectiveCommands(unittest.TestCase):
    def test_question_lesson_experiment(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'question',
                                   'When should a control stay focusable?',
                                   '--summary', 'Depends on context.',
                                   '--source', 'https://example.org/a']), 0)
            self.assertEqual(main(['--root', str(root), 'lesson',
                                   'Deploy failed the first time',
                                   '--outcome', 'failed']), 0)
            self.assertEqual(main(['--root', str(root), 'experiment',
                                   'Compare two fixtures']), 0)
            saved = knowledge(root)
            kinds = sorted(r['type'] for r in saved.values())
            self.assertEqual(kinds, ['experiment', 'lesson', 'question'])
            lesson = next(r for r in saved.values() if r['type'] == 'lesson')
            self.assertEqual(lesson['outcome'], 'failed')
            self.assertEqual(lesson['review_status'], 'pending')


class TestReviewWorkflow(unittest.TestCase):
    def test_approve_records_history(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='ready', summary='A claim.')])
            self.assertEqual(main(['--root', str(root), 'approve', 'ready', '--yes',
                                   '--reviewer', 'Test Maintainer', '--note', 'Checked source']), 0)
            saved = knowledge(root)['ready']
            self.assertEqual(saved['review_status'], 'approved')
            self.assertEqual(saved['review_history'][0]['by'], 'Test Maintainer')
            self.assertEqual(saved['review_history'][0]['note'], 'Checked source')

    def test_approve_requires_summary(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='empty', summary='')])
            self.assertEqual(main(['--root', str(root), 'approve', 'empty', '--yes']), 1)
            self.assertEqual(knowledge(root)['empty']['review_status'], 'pending')

    def test_approve_refuses_private(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='secret', visibility='private')])
            self.assertEqual(main(['--root', str(root), 'approve', 'secret', '--yes']), 1)

    def test_review_strict(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='pending')])
            self.assertEqual(main(['--root', str(root), 'review']), 0)
            self.assertEqual(main(['--root', str(root), 'review', '--strict']), 1)

    def test_validate_command_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='ok')])
            self.assertEqual(main(['--root', str(root), 'validate']), 0)
            (root / 'knowledge/bad.json').write_text('{"id": "Bad Id"}', encoding='utf-8')
            self.assertEqual(main(['--root', str(root), 'validate']), 1)


if __name__ == '__main__':
    unittest.main()
