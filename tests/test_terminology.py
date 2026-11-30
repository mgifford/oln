import pathlib, tempfile, unittest

from core.importer import plan, report
from core.terminology import term_hits
from core.validate import validate_record
from tests.support import node, record


class TestTerminology(unittest.TestCase):
    def test_eskimo_is_flagged_with_the_preferred_terms(self):
        hits = dict(term_hits('Eskimo languages'))
        self.assertIn('eskimo', hits)
        self.assertIn('Inuktut', hits['eskimo'])
        self.assertIn('Inuktitut', hits['eskimo'])

    def test_tribal_is_flagged_with_its_legal_use(self):
        hits = dict(term_hits('Tribal sovereignty'))
        self.assertIn('tribal', hits)
        self.assertIn('legal', hits['tribal'])

    def test_terms_are_case_insensitive_and_word_bounded(self):
        self.assertEqual(term_hits('INDIAN Health Service')[0][0], 'indian')
        self.assertEqual(term_hits('Indiana'), [])

    def test_clean_text_has_no_hits(self):
        self.assertEqual(term_hits('Indigenous youth in Nunavut'), [])


class TestValidation(unittest.TestCase):
    def test_summary_containing_a_term_gets_a_warning(self):
        errors, warnings = validate_record(record(summary='Eskimo health data'))
        self.assertEqual(errors, [])
        self.assertTrue(any("summary contains 'eskimo'" in w for w in warnings))

    def test_clean_summary_gets_no_terminology_warning(self):
        _errors, warnings = validate_record(record(summary='Indigenous health data'))
        self.assertFalse(any('contains' in w and 'eskimo' in w for w in warnings))


class TestImportReport(unittest.TestCase):
    def test_document_terminology_is_reported(self):
        document = pathlib.Path(tempfile.mkdtemp()) / 'import.md'
        document.write_text(
            '# Sources\n\n## Health services\n\n'
            '- [Indian Health Service](https://www.ihs.gov/) — Federal health system.',
            encoding='utf-8')
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            result = plan(root, document, topics=['indigenous-health'])
            self.assertIn('indian', result['terminology'])
            text = report(result)
            self.assertIn('Terminology to review', text)
            self.assertIn('never Eskimo', text)


if __name__ == '__main__':
    unittest.main()
