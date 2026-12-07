import pathlib, shutil, tempfile, unittest

from core.build import build
from core.model import ROOT
from tests.support import node, record

AUTHORING = ROOT / 'config/authoring-demonstrator.json'


@unittest.skipUnless(AUTHORING.is_file(), 'this node has no authoring demonstrator')
class TestAuthoringDemonstrator(unittest.TestCase):
    def build_site(self, records):
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory, ignore_errors=True)
        root = node(directory, records)
        shutil.copyfile(AUTHORING, root / 'config/authoring-demonstrator.json')
        build(root)
        return root

    def test_page_is_a_draft_with_a_checklist_and_method(self):
        root = self.build_site([
            record(id='accessibility-md', type='practice', review_status='approved',
                   title='ACCESSIBILITY.md', summary='Accessibility practice.'),
            record(id='drupal-accessibility', type='resource', review_status='approved',
                   title='Drupal accessibility', summary='Drupal accessibility features.',
                   claims=[{'id': 'drupal-claim', 'text': 'Drupal publishes accessibility work.'}],
                   evidence=[{'url': 'https://example.org/drupal', 'type': 'primary-documentation',
                              'stance': 'supports', 'claim': 'drupal-claim',
                              'summary': 'Drupal publishes the work.',
                              'visibility': 'public', 'review_status': 'approved'}]),
            record(id='health-standards-map', type='question', review_status='approved',
                   title='A map of health standards', summary='A standards map.',
                   question_status='open'),
            record(id='axe', type='resource', review_status='approved',
                   title='axe-core', summary='An accessibility test engine.'),
        ])
        page = (root / 'site/authoring.html').read_text(encoding='utf-8')
        self.assertIn('<h1>Accessible clinical authoring</h1>', page)
        self.assertIn('Draft demonstrator. Not a finding', page)
        self.assertIn('Checklist and linked evidence', page)
        self.assertIn('Method', page)
        self.assertIn('Experiment', page)
        self.assertIn('Limitations', page)
        self.assertIn('What would make this a finding', page)
        self.assertIn('Draft assembled by DeepSeek Harness', page)
        self.assertIn('records/drupal-accessibility/', page)
        self.assertIn('Public evidence present', page)
        self.assertIn('No linked claim', page)

    def test_page_is_linked_from_learning_and_sitemap(self):
        root = self.build_site([
            record(id='accessibility-md', type='practice', review_status='approved',
                   title='ACCESSIBILITY.md', summary='Accessibility practice.'),
        ])
        learning = (root / 'site/learning.html').read_text(encoding='utf-8')
        sitemap = (root / 'site/sitemap.xml').read_text(encoding='utf-8')
        self.assertIn('authoring.html', learning)
        self.assertIn('authoring.html', sitemap)

    def test_pending_material_is_not_linked_from_the_page(self):
        root = self.build_site([
            record(id='accessibility-md', type='practice', review_status='approved',
                   title='ACCESSIBILITY.md', summary='Accessibility practice.'),
            record(id='pending-one', type='resource', review_status='pending',
                   title='Pending record', summary='Pending summary.'),
        ])
        page = (root / 'site/authoring.html').read_text(encoding='utf-8')
        self.assertNotIn('pending-one', page)
        self.assertNotIn('Pending record', page)


if __name__ == '__main__':
    unittest.main()
