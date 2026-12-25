import json, tempfile, unittest

from core.validate import validate_record, validate_tree
from tests.support import node, record


class TestValidateRecord(unittest.TestCase):
    def test_valid_record_has_no_errors(self):
        errors, warnings = validate_record(record())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_bad_id(self):
        errors, _ = validate_record(record(id='Bad ID'))
        self.assertTrue(any('id must match' in e for e in errors))

    def test_unknown_visibility(self):
        errors, _ = validate_record(record(visibility='secret'))
        self.assertTrue(any('visibility must be one of' in e for e in errors))

    def test_approved_requires_summary(self):
        errors, _ = validate_record(record(review_status='approved', summary='  '))
        self.assertTrue(any('approved record needs a non-empty summary' in e for e in errors))

    def test_pending_may_lack_summary(self):
        errors, _ = validate_record(record(review_status='pending', summary=''))
        self.assertFalse(any('summary' in e for e in errors))

    def test_unsafe_source_url_is_a_warning(self):
        _, warnings = validate_record(record(sources=[{'url': 'javascript:alert(1)'}]))
        self.assertTrue(any('absolute http(s) URL' in w for w in warnings))

    def test_typed_source_role_is_accepted(self):
        _errors, warnings = validate_record(record(sources=[
            {'url': 'https://github.com/example/project', 'role': 'repository',
             'position': 'The project repository.'}]))
        self.assertFalse(any('role' in w for w in warnings), warnings)

    def test_unknown_source_role_warns(self):
        _errors, warnings = validate_record(record(sources=[
            {'url': 'https://example.org/x', 'role': 'not-a-role'}]))
        self.assertTrue(any('role must be one of' in w for w in warnings), warnings)

    def test_role_is_not_reported_as_an_unknown_field(self):
        _errors, warnings = validate_record(record(sources=[
            {'url': 'https://example.org/x', 'role': 'api'}]))
        self.assertFalse(any('unknown field' in w for w in warnings), warnings)

    def test_unknown_field_is_a_warning_not_an_error(self):
        errors, warnings = validate_record(record(typo_field='x'))
        self.assertEqual(errors, [])
        self.assertTrue(any('unknown field' in w for w in warnings))

    def test_evidence_without_sharing_metadata_warns(self):
        _, warnings = validate_record(record(evidence=[{'url': 'https://example.org/e'}]))
        self.assertTrue(any('evidence[1].visibility is required' in w for w in warnings))

    def test_contact_details_warn(self):
        _, warnings = validate_record(record(summary='Email jane@example.org for access.'))
        self.assertTrue(any('email address or phone' in w for w in warnings))
        _, warnings = validate_record(record(notes='Call +1 (555) 010-9999 anytime.'))
        self.assertTrue(any('email address or phone' in w for w in warnings))

    def test_dates_and_versions_are_not_contact_details(self):
        _, warnings = validate_record(record(
            summary='Checked 2026-11-29 against version 4.10.2.',
            notes='Release 2026-11-29 build 12345678'))
        self.assertEqual([w for w in warnings if 'email address or phone' in w], [])

    def test_verification_requires_evidence_and_a_note(self):
        errors, _ = validate_record(record(verification='verified'))
        self.assertTrue(any('at least one evidence item' in e for e in errors))
        self.assertTrue(any('verification_note' in e for e in errors))

    def test_unknown_verification_value(self):
        errors, _ = validate_record(record(verification='probably'))
        self.assertTrue(any('verification must be one of' in e for e in errors))

    def test_absent_verification_means_unverified(self):
        errors, _ = validate_record(record())
        self.assertFalse(any('verification' in e for e in errors))

    def test_evidence_type_and_stance_are_closed_vocabularies(self):
        errors, _ = validate_record(record(evidence=[
            {'url': 'https://example.org/e', 'type': 'vibes', 'stance': 'supports',
             'visibility': 'public', 'review_status': 'approved', 'summary': 's'}]))
        self.assertTrue(any('evidence[1].type must be one of' in e for e in errors))
        errors, _ = validate_record(record(evidence=[
            {'url': 'https://example.org/e', 'type': 'standard', 'stance': 'maybe',
             'visibility': 'public', 'review_status': 'approved', 'summary': 's'}]))
        self.assertTrue(any('evidence[1].stance must be one of' in e for e in errors))

    def test_blocked_domains_are_errors(self):
        for url in ('https://x.com/someone/status/1', 'https://mobile.twitter.com/a',
                    'https://grok.com/x', 'https://grokipedia.com/page'):
            errors, _ = validate_record(record(sources=[{'url': url}]))
            self.assertTrue(any('does not link to' in e for e in errors), url)
        errors, _ = validate_record(record(sources=[{'url': 'https://example.org/x'}],
                                           summary='x.com is mentioned in text only'))
        self.assertFalse(any('does not link to' in e for e in errors))

    def test_reconciliation_needs_a_note_once_it_is_settled(self):
        errors, _ = validate_record(record(reconciliation={'status': 'converged'}))
        self.assertTrue(any('needs a note' in e for e in errors))
        errors, _ = validate_record(record(reconciliation={'status': 'nearly'}))
        self.assertTrue(any('reconciliation.status must be one of' in e for e in errors))

    def test_annotations_need_identity_and_a_node(self):
        errors, _ = validate_record(record(annotations=[{'body': 'A reading'}]))
        self.assertTrue(any('annotations[1].id is required' in e for e in errors))
        self.assertTrue(any('annotations[1].node is required' in e for e in errors))

    def test_assisted_by_needs_a_tool(self):
        errors, _ = validate_record(record(assisted_by=[{'model': 'x'}]))
        self.assertTrue(any('assisted_by[1].tool is required' in e for e in errors))
        errors, _ = validate_record(record(assisted_by='x'))
        self.assertTrue(any('assisted_by must be a list' in e for e in errors))

    def test_bad_date(self):
        errors, _ = validate_record(record(captured_at='yesterday'))
        self.assertTrue(any('ISO date' in e for e in errors))


class TestSchemaAlignment(unittest.TestCase):
    def test_schema_required_matches_validator(self):
        import json
        from core.model import ROOT
        schema = json.loads((ROOT / 'schemas/record.schema.json').read_text(encoding='utf-8'))
        self.assertEqual(set(schema['required']),
                         {'id', 'type', 'title', 'summary', 'visibility', 'review_status'})

    def test_every_schema_property_is_known(self):
        import json
        from core.model import ROOT, KNOWN_FIELDS
        schema = json.loads((ROOT / 'schemas/record.schema.json').read_text(encoding='utf-8'))
        self.assertEqual(set(schema['properties']) - KNOWN_FIELDS, set())

    def test_every_known_field_is_documented(self):
        import json
        from core.model import ROOT, KNOWN_FIELDS
        schema = json.loads((ROOT / 'schemas/record.schema.json').read_text(encoding='utf-8'))
        self.assertEqual(sorted(KNOWN_FIELDS - set(schema['properties'])), [])

    def test_record_using_every_documented_field_validates(self):
        full = record(
            id='full', type='lesson', title='Title', summary='Summary', notes='Notes',
            topics=['a'], related=['sample'], relationship='agreement', next_steps='Next',
            context='Context', outcome='worked', language='en', licence='MIT',
            learning=['domain', 'research'],
            captured_at='2026-01-01', updated_at='2026-01-02', community='Community',
            maintainer='Maintainer', ai_processing='deny', redistribution='unknown',
            sources=[{'url': 'https://example.org/a', 'position': 'p', 'revision': 'abc'}],
            evidence=[{'url': 'https://example.org/e', 'type': 'standard',
                       'stance': 'supports', 'summary': 's', 'limitations': 'l',
                       'visibility': 'public', 'review_status': 'approved', 'revision': '1'}],
            verification='partially-verified',
            verification_note='Checked the specification; no independent test.',
            review_history=[{'status': 'approved', 'at': '2026-01-01', 'by': 'x', 'note': 'n'}],
        )
        errors, warnings = validate_record(full)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])


class TestValidateTree(unittest.TestCase):
    def test_duplicate_ids_are_errors(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='same'), record(id='same')])
            # two files, same id inside
            (root / 'knowledge/other.json').write_text(
                json.dumps(record(id='same')), encoding='utf-8')
            errors, _ = validate_tree(root)
            self.assertTrue(any('duplicate id' in e for e in errors))

    def test_invalid_json_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='ok')])
            (root / 'knowledge/broken.json').write_text('{not json', encoding='utf-8')
            errors, _ = validate_tree(root)
            self.assertTrue(any('not valid JSON' in e for e in errors))


if __name__ == '__main__':
    unittest.main()
