import tempfile, unittest

from core.build import build
from tests.support import node, record


class TestLearningViews(unittest.TestCase):
    def test_claims_page_separates_claims_with_and_without_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha record', summary='Alpha summary.',
                       claims=[{'id': 'alpha-claim', 'text': 'Alpha makes a claim.'}],
                       evidence=[{'url': 'https://example.org/alpha', 'type': 'standard',
                                  'stance': 'supports', 'claim': 'alpha-claim',
                                  'summary': 'Supports the alpha claim.',
                                  'visibility': 'public', 'review_status': 'approved'}]),
                record(id='beta', type='resource', review_status='approved',
                       title='Beta record', summary='Beta summary.',
                       claims=[{'id': 'beta-claim', 'text': 'Beta makes a claim.'}]),
            ])
            build(root)
            page = (root / 'site/claims.html').read_text(encoding='utf-8')
            self.assertIn('Claims with public evidence (1)', page)
            self.assertIn('Claims without public evidence (1)', page)
            self.assertIn('Alpha makes a claim.', page)
            self.assertIn('Beta makes a claim.', page)
            self.assertIn('Supports the alpha claim.', page)
            self.assertIn('beta makes a claim', page.lower())
            self.assertIn('records/alpha/#claim-alpha-claim', page)
            self.assertIn('records/beta/#claim-beta-claim', page)
            self.assertIn('no public approved evidence attached', page)

    def test_question_experiment_and_lesson_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [
                record(id='a-question', type='question', review_status='approved',
                       title='What should be tested?', summary='An open question.',
                       question_status='open'),
                record(id='an-experiment', type='experiment', review_status='approved',
                       title='Testing the claim', summary='An experiment summary.',
                       hypothesis='The claim is true.', method='A small test.',
                       expected='A result.', observed='The result.', result='supported',
                       limitations='One run only.'),
                record(id='a-lesson', type='lesson', review_status='approved',
                       title='A reusable lesson', summary='A lesson summary.'),
            ])
            build(root)
            questions = (root / 'site/questions.html').read_text(encoding='utf-8')
            experiments = (root / 'site/experiments.html').read_text(encoding='utf-8')
            lessons = (root / 'site/lessons.html').read_text(encoding='utf-8')
            learning = (root / 'site/learning.html').read_text(encoding='utf-8')
            self.assertIn('Open questions (1)', questions)
            self.assertIn('What should be tested?', questions)
            self.assertIn('Testing the claim', experiments)
            self.assertIn('The claim is true.', experiments)
            self.assertIn('supported', experiments)
            self.assertIn('One run only.', experiments)
            self.assertIn('A reusable lesson', lessons)
            for name in ('claims.html', 'questions.html', 'experiments.html', 'lessons.html'):
                self.assertIn(name, learning)

    def test_pending_claims_do_not_reach_the_public_claim_view(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha record', summary='Alpha summary.',
                       claims=[{'id': 'alpha-claim', 'text': 'Alpha makes a claim.'}]),
                record(id='pending-one', type='resource', review_status='pending',
                       title='Pending record', summary='Pending summary.',
                       claims=[{'id': 'pending-claim', 'text': 'Pending claim text.'}]),
            ])
            build(root)
            page = (root / 'site/claims.html').read_text(encoding='utf-8')
            self.assertIn('Alpha makes a claim.', page)
            self.assertNotIn('Pending claim text.', page)
            self.assertNotIn('pending-one', page)

    def test_new_pages_are_in_the_sitemap(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [
                record(id='alpha', type='resource', review_status='approved',
                       title='Alpha record', summary='Alpha summary.'),
            ])
            build(root)
            sitemap = (root / 'site/sitemap.xml').read_text(encoding='utf-8')
            for name in ('claims.html', 'questions.html', 'experiments.html', 'lessons.html'):
                self.assertIn(name, sitemap)


if __name__ == '__main__':
    unittest.main()
