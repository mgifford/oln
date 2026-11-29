import json, tempfile, unittest
from pathlib import Path

from core.cli import main
from core.notes import drift, parse_draft, promote, public_section, render_draft
from tests.support import node, record


def drafts_dir(root):
    return Path(root) / 'local' / 'drafts'


def public_record(root, record_id):
    return json.loads((Path(root) / 'knowledge' / f'{record_id}.json').read_text(encoding='utf-8'))


class TestDraftFormat(unittest.TestCase):
    def test_round_trip_preserves_body_and_metadata(self):
        text = ('# A talk\n\nid: a-talk\ntype: lesson\ncaptured_at: 2026-11-29\n'
                'topics: health, accessibility\nsource: https://example.org/a\n'
                'source: https://example.org/b\npublic_summary: A sentence.\n\n'
                '## Learnings\n\n- Something private and detailed.\n')
        parsed = parse_draft(text)
        self.assertEqual(parsed['title'], 'A talk')
        self.assertEqual(parsed['meta']['topics'], ['health', 'accessibility'])
        self.assertEqual(parsed['meta']['sources'],
                         ['https://example.org/a', 'https://example.org/b'])
        rendered = render_draft(parsed)
        self.assertEqual(parse_draft(rendered)['body'], parsed['body'])


class TestPromotion(unittest.TestCase):
    def test_promote_requires_a_public_summary(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session notes',
                  '--source', 'https://example.org/talk'])
            record_id, errors = promote(root, 'session-notes')
            self.assertIsNone(record_id)
            self.assertTrue(any('public_summary' in e for e in errors))
            self.assertFalse((root / 'knowledge/session-notes.json').exists())

    def test_promotion_condenses_and_never_copies_detail(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session notes',
                  '--source', 'https://example.org/talk', '--topic', 'health',
                  '--summary', 'Health teams need a named owner for remediation.'])
            path = drafts_dir(root) / 'session-notes.md'
            path.write_text(path.read_text(encoding='utf-8').replace(
                '## Learnings\n',
                '## Learnings\n\nPRIVATE-DETAIL-MARKER discussed a patient case.\n'),
                encoding='utf-8')

            record_id, errors = promote(root, 'session-notes')
            self.assertEqual(errors, [])
            self.assertEqual(record_id, 'session-notes')
            saved = public_record(root, 'session-notes')
            self.assertEqual(saved['review_status'], 'pending')
            self.assertEqual(saved['visibility'], 'public')
            self.assertEqual(saved['summary'],
                             'Health teams need a named owner for remediation.')
            self.assertNotIn('PRIVATE-DETAIL-MARKER', json.dumps(saved))
            self.assertNotIn('local/', json.dumps(saved))

    def test_second_promotion_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session', '--source', 'https://example.org/t',
                  '--summary', 'Public sentence.'])
            self.assertEqual(promote(root, 'session')[0], 'session')
            record_id, errors = promote(root, 'session')
            self.assertIsNone(record_id)
            self.assertTrue(any('already promoted' in e for e in errors))

    def test_promote_ignores_unsafe_sources(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Unsafe',
                  '--source', 'javascript:alert(1)', '--summary', 'Sentence.'])
            record_id, errors = promote(root, 'unsafe')
            self.assertIsNone(record_id)
            self.assertTrue(any('http(s)' in e for e in errors))


class TestDrift(unittest.TestCase):
    def test_edited_public_record_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session', '--source', 'https://example.org/t',
                  '--summary', 'Public sentence.'])
            promote(root, 'session')
            path = root / 'knowledge/session.json'
            saved = json.loads(path.read_text(encoding='utf-8'))
            saved['summary'] = 'Edited directly in the public record.'
            path.write_text(json.dumps(saved), encoding='utf-8')
            findings = drift(root)
            self.assertTrue(any('changed after promotion' in reason for _id, reason in findings))

    def test_edited_draft_summary_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session', '--source', 'https://example.org/t',
                  '--summary', 'Public sentence.'])
            promote(root, 'session')
            path = drafts_dir(root) / 'session.md'
            path.write_text(path.read_text(encoding='utf-8').replace(
                'public_summary: Public sentence.', 'public_summary: A newer sentence.'),
                encoding='utf-8')
            findings = drift(root)
            self.assertTrue(any('re-promote' in reason for _id, reason in findings))

    def test_matching_draft_reports_no_drift(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session', '--source', 'https://example.org/t',
                  '--summary', 'Public sentence.'])
            promote(root, 'session')
            self.assertEqual(drift(root), [])


class TestPublicNotes(unittest.TestCase):
    def test_only_the_public_section_is_copied(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session',
                  '--source', 'https://example.org/t', '--summary', 'A claim.'])
            path = drafts_dir(root) / 'session.md'
            path.write_text(path.read_text(encoding='utf-8').replace(
                '## Learnings',
                '## Public notes\n\nTwo public paragraphs.\n\nSecond paragraph.\n\n## Learnings'),
                encoding='utf-8')
            promote(root, 'session')
            saved = public_record(root, 'session')
            self.assertEqual(saved['notes'], 'Two public paragraphs.\n\nSecond paragraph.')

    def test_no_public_section_means_no_notes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session',
                  '--source', 'https://example.org/t', '--summary', 'A claim.'])
            promote(root, 'session')
            self.assertNotIn('notes', public_record(root, 'session'))

    def test_public_notes_field_is_refused_not_lost(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session',
                  '--source', 'https://example.org/t', '--summary', 'A claim.'])
            path = drafts_dir(root) / 'session.md'
            text = path.read_text(encoding='utf-8')
            path.write_text(text.replace('public_summary: A claim.',
                                         'public_summary: A claim.\npublic_notes: Draft text'),
                            encoding='utf-8')
            record_id, errors = promote(root, 'session')
            self.assertIsNone(record_id)
            self.assertTrue(any('Public notes' in e for e in errors))
            self.assertIn('Draft text', path.read_text(encoding='utf-8'))

    def test_promotion_refuses_blocked_domains(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session',
                  '--source', 'https://x.com/someone/status/1', '--summary', 'A claim.'])
            record_id, errors = promote(root, 'session')
            self.assertIsNone(record_id)
            self.assertTrue(any('not linked from this node' in e for e in errors))

    def test_promotion_refuses_contact_details(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session',
                  '--source', 'https://example.org/t',
                  '--summary', 'Contact jane@example.org for the recording.'])
            record_id, errors = promote(root, 'session')
            self.assertIsNone(record_id)
            self.assertTrue(any('contact details' in e for e in errors))
            self.assertFalse((root / 'knowledge/session.json').exists())

    def test_promotion_refuses_contact_details_in_public_notes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session',
                  '--source', 'https://example.org/t', '--summary', 'A claim.'])
            path = drafts_dir(root) / 'session.md'
            path.write_text(path.read_text(encoding='utf-8').replace(
                '## Learnings', '## Public notes\nCall 555 010 9999.\n\n## Learnings'),
                encoding='utf-8')
            record_id, errors = promote(root, 'session')
            self.assertIsNone(record_id)
            self.assertTrue(any('contact details' in e for e in errors))

    def test_section_extraction_ignores_other_headings(self):
        body = '## Context\nprivate\n## Public notes\npublic\n## Evidence\nmore private'
        self.assertEqual(public_section(body), 'public')


class TestDraftsAreNotPublished(unittest.TestCase):
    def test_build_ignores_local_drafts(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='approved', review_status='approved')])
            main(['--root', str(root), 'draft', 'Secret plan',
                  '--source', 'https://example.org/x', '--summary', 'Not yet public.'])
            main(['--root', str(root), 'build'])
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertNotIn('Secret plan', html)
            self.assertNotIn('Not yet public.', html)


if __name__ == '__main__':
    unittest.main()
