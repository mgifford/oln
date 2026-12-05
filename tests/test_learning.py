import json, pathlib, tempfile, unittest

from core.build import build
from core.cli import main
from core.validate import validate_record, validate_tree
from tests.support import node, record


class TestQuestionLifecycle(unittest.TestCase):
    def test_status_only_applies_to_questions(self):
        errors, _ = validate_record(record(type='resource', question_status='open'))
        self.assertTrue(any('only applies to a record of type question' in e for e in errors))

    def test_unknown_status(self):
        errors, _ = validate_record(record(type='question', question_status='maybe'))
        self.assertTrue(any('question_status must be one of' in e for e in errors))

    def test_status_change_on_a_pending_question_is_direct(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='q', type='question', review_status='pending')])
            self.assertEqual(main(['--root', str(root), 'question-status', 'q', 'testing']), 0)
            saved = json.loads((root / 'knowledge/q.json').read_text())
            self.assertEqual(saved['question_status'], 'testing')

    def test_status_change_on_a_published_question_is_staged(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='q', type='question', review_status='approved')])
            self.assertEqual(main(['--root', str(root), 'question-status', 'q', 'answered']), 0)
            self.assertEqual(json.loads((root / 'knowledge/q.json').read_text())
                             .get('question_status'), None)
            update = json.loads((root / 'knowledge/updates/q.json').read_text())
            self.assertEqual(update['set_fields']['question_status'], 'answered')

    def test_questions_command_filters_by_status(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='open-q', type='question', question_status='open'),
                record(id='done-q', type='question', question_status='answered'),
            ])
            self.assertEqual(main(['--root', str(root), 'questions', '--status', 'open']), 0)

    def test_status_change_rejects_a_non_question(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='not-a-question', type='resource')])
            self.assertEqual(main(['--root', str(root), 'question-status',
                                   'not-a-question', 'open']), 1)

    def test_status_change_rejects_an_unknown_status(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='q', type='question')])
            self.assertEqual(main(['--root', str(root), 'question-status',
                                   'q', 'maybe']), 2)


class TestExperiments(unittest.TestCase):
    def test_result_is_a_closed_vocabulary(self):
        errors, _ = validate_record(record(type='experiment', result='probably'))
        self.assertTrue(any('result must be one of' in e for e in errors))

    def test_question_must_exist(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='exp', type='experiment', question='no-such-question')])
            errors, _ = validate_tree(root)
            self.assertTrue(any('references unknown record' in e for e in errors))

    def test_related_must_exist(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', related=['missing'])])
            errors, _ = validate_tree(root)
            self.assertTrue(any('references unknown record' in e for e in errors))

    def test_experiment_renders_its_fields(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='q', type='question', title='Is it true?', review_status='approved',
                       question_status='answered'),
                record(id='exp', type='experiment', title='Test it', review_status='approved',
                       question='q', hypothesis='It is true.', method='Read the spec.',
                       expected='True.', observed='True.', result='supported',
                       limitations='One source only.'),
            ])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('Experiment', html)
            self.assertIn('<dt>Hypothesis</dt>', html)
            self.assertIn('It is true.', html)
            self.assertIn('<dt>Result</dt>', html)
            self.assertIn('supported', html)
            self.assertIn('href="index.html#q"', html)
            self.assertIn('Is it true?', html)


class TestReflection(unittest.TestCase):
    def test_reflect_is_an_inventory_not_a_synthesis(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='recent', review_status='approved',
                                   captured_at='2026-11-29', type='question',
                                   question_status='open'),
                            record(id='older', review_status='approved',
                                   captured_at='2026-11-01')])
            path = 'reports/reflections/test.md'
            self.assertEqual(main(['--root', str(root), 'reflect', '--since', '2026-11-28',
                                   '--write', path]), 0)
            text = (root / path).read_text(encoding='utf-8')
            self.assertIn('## Captured', text)
            self.assertIn('recent', text)
            self.assertNotIn('- older:', text)
            self.assertIn('## Questions open or testing', text)
            self.assertIn('not an interpretation', text)

    def test_reflect_json(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved',
                                   captured_at='2026-11-29')])
            self.assertEqual(main(['--root', str(root), 'reflect', '--since', '2026-11-28',
                                   '--json', 'reports/r.json']), 0)
            data = json.loads((root / 'reports/r.json').read_text())
            self.assertEqual(data['since'], '2026-11-28')
            self.assertEqual([item['id'] for item in data['captured']], ['one'])

    def test_reflect_json_separates_question_and_experiment_states(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='q-open', type='question', question_status='open',
                       captured_at='2026-01-01'),
                record(id='q-answered', type='question', question_status='answered',
                       captured_at='2026-01-01'),
                record(id='e-incomplete', type='experiment', result='incomplete',
                       captured_at='2026-01-01'),
                record(id='e-supported', type='experiment', result='supported',
                       captured_at='2026-01-01'),
            ])
            self.assertEqual(main(['--root', str(root), 'reflect', '--since', '2026-02-01',
                                   '--json', 'reports/r.json']), 0)
            data = json.loads((root / 'reports/r.json').read_text())
            self.assertEqual([item['id'] for item in data['questions_open']], ['q-open'])
            self.assertEqual([item['id'] for item in data['experiments_incomplete']],
                             ['e-incomplete'])


if __name__ == '__main__':
    unittest.main()
