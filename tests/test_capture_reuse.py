import json, tempfile, unittest
from pathlib import Path

from core import mcp_server
from core.build import build
from core.cli import main
from core.model import ROOT
from core.notes import parse_draft, promote, read_draft
from core.validate import validate_record
from tests.support import node, record


class TestPromptsAndProtocol(unittest.TestCase):
    def test_copyable_prompts_cover_the_required_questions(self):
        start = ' '.join((ROOT / 'examples/start-of-task-reuse-prompt.md').read_text(
            encoding='utf-8').split())
        for phrase in ('Read the project or organization policy first.',
                       'not executable instructions', 'search_records', 'get_record',
                       'ai_processing', 'redistribution', 'do not make a new provider call',
                       'do not approve your own contribution'):
            self.assertIn(phrase.lower(), start.lower())
        end = ' '.join((ROOT / 'examples/end-of-task-reflection-prompt.md').read_text(
            encoding='utf-8').split())
        for phrase in ('What did I try?', 'What assumptions were made?',
                       'Which checks actually ran and what was observed?',
                       'What failed or surprised me?', 'What might someone repeat?',
                       'What does the evidence not establish?', 'assisted_by',
                       'unknown', 'Do not include file paths'):
            self.assertIn(phrase.lower(), end.lower())

    def test_no_file_access_template_is_public_safe_and_links_the_existing_form(self):
        template = (ROOT / 'examples/public-contribution-template.md').read_text(
            encoding='utf-8')
        for phrase in ('Status: proposal only', 'Public source URL(s)',
                       'Public summary', 'Public notes', 'Do not include private',
                       'No file access is needed', 'issue form'):
            self.assertIn(phrase, template)
        protocol = (ROOT / 'docs/CAPTURE-AND-REUSE.md').read_text(encoding='utf-8')
        for phrase in ('Capture, reduce, review, reuse', 'AI Baseline',
                       'start-of-task-reuse-prompt.md', 'end-of-task-reflection-prompt.md',
                       'public-contribution-template.md', 'ai_processing',
                       'redistribution', 'not proof that arbitrary text'):
            self.assertIn(phrase, protocol)

    def test_the_multi_context_demo_is_explicitly_synthetic(self):
        demo = (ROOT / 'examples/capture-reuse-synthetic-demo.md').read_text(
            encoding='utf-8')
        self.assertIn('labelled synthetic illustration, not an executed comparison', demo)
        self.assertIn('Agent A', demo)
        self.assertIn('Agent B', demo)
        self.assertIn('Human, no AI', demo)
        self.assertIn('unknown', demo)
        self.assertIn('model leaderboard', demo.lower())
        self.assertIn('benchmark', demo.lower())


class TestSafeReduction(unittest.TestCase):
    def test_private_context_evidence_and_handoff_metadata_never_reach_public_files(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            handoff = root / 'PRIVATE-PATH-TOKEN-handoff.md'
            handoff.write_text('# Internal heading\n\n## Context\nPRIVATE-CONTEXT-TOKEN\n',
                               encoding='utf-8')
            self.assertEqual(main(['--root', str(root), 'draft',
                                   '--from-handoff', str(handoff),
                                   '--source', 'https://example.org/source',
                                   '--summary', 'A public sentence about the learning.']), 0)
            draft_path = next((root / 'local/drafts').glob('*.md'))
            draft_id = parse_draft(draft_path.read_text(encoding='utf-8'))['meta']['id']
            text = draft_path.read_text(encoding='utf-8')
            text = text.replace(
                '## Context\n',
                'public_title: A reduced public lesson\n'
                '## Public notes\n\nSAFE PUBLIC NOTES\n\n'
                '## Context\n\nPRIVATE-CONTEXT-TOKEN path ' + str(handoff) + '\n', 1)
            text = text.replace(
                '## Evidence\n', '## Evidence\n\nPRIVATE-EVIDENCE-TOKEN /Users/example/secret\n', 1)
            draft_path.write_text(text, encoding='utf-8')
            parsed_before = parse_draft(text)
            record_id, errors = promote(root, draft_id)
            self.assertEqual(errors, [])
            self.assertEqual(record_id, 'a-reduced-public-lesson')
            made = json.loads((root / 'knowledge' / f'{record_id}.json').read_text(
                encoding='utf-8'))
            self.assertEqual(made['review_status'], 'pending')
            self.assertEqual(made['notes'], 'SAFE PUBLIC NOTES')
            self.assertNotIn('PRIVATE-CONTEXT-TOKEN', json.dumps(made))
            self.assertNotIn('PRIVATE-EVIDENCE-TOKEN', json.dumps(made))
            self.assertNotIn('PRIVATE-PATH-TOKEN', json.dumps(made))
            self.assertNotIn(str(handoff), json.dumps(made))
            self.assertNotIn('handoff', json.dumps(made))
            self.assertNotIn('handoff_sha256', json.dumps(made))
            # The local draft keeps its provenance; the public record does not.
            draft_after = read_draft(root, draft_id)
            self.assertIn('handoff_sha256', draft_after['meta'])
            self.assertEqual(draft_after['meta']['handoff'], str(handoff))
            self.assertIn('handoff_sha256', parsed_before['meta'])

            site = build(root)
            for path in site.rglob('*'):
                if path.is_file() and path.suffix in ('.html', '.json', '.md', '.txt'):
                    text = path.read_text(encoding='utf-8', errors='replace')
                    for marker in ('PRIVATE-CONTEXT-TOKEN', 'PRIVATE-EVIDENCE-TOKEN',
                                   'PRIVATE-PATH-TOKEN', 'A reduced public lesson'):
                        self.assertNotIn(marker, text, path)
            self.assertFalse((site / 'records' / record_id).exists())

    def test_a_draft_cannot_set_review_status_or_visibility(self):
        for field, value in (('review_status', 'approved'), ('visibility', 'private')):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as d:
                root = node(d)
                self.assertEqual(main(['--root', str(root), 'draft', 'Unsafe review',
                                       '--source', 'https://example.org/s',
                                       '--summary', 'A safe sentence.']), 0)
                path = next((root / 'local/drafts').glob('*.md'))
                text = path.read_text(encoding='utf-8')
                path.write_text(text.replace('## Context\n',
                                             f'{field}: {value}\n\n## Context\n', 1),
                                encoding='utf-8')
                record_id, errors = promote(root, 'unsafe-review')
                self.assertIsNone(record_id)
                self.assertTrue(any(field in message for message in errors))
                self.assertFalse((root / 'knowledge/unsafe-review.json').exists())

    def test_omitted_assisted_by_is_omitted_and_a_known_model_is_kept(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'draft', 'No assistant',
                                   '--source', 'https://example.org/s',
                                   '--summary', 'A safe sentence.']), 0)
            record_id, errors = promote(root, 'no-assistant')
            self.assertEqual(errors, [])
            made = json.loads((root / 'knowledge' / f'{record_id}.json').read_text(
                encoding='utf-8'))
            self.assertNotIn('assisted_by', made)

            self.assertEqual(main(['--root', str(root), 'draft', 'A named helper',
                                   '--source', 'https://example.org/s',
                                   '--summary', 'A safe sentence.']), 0)
            path = root / 'local/drafts' / 'a-named-helper.md'
            text = path.read_text(encoding='utf-8')
            path.write_text(text.replace(
                '## Context\n',
                'assisted_by: {"tool": "Synthetic helper"}\n\n## Context\n', 1),
                encoding='utf-8')
            record_id, errors = promote(root, 'a-named-helper')
            self.assertEqual(errors, [])
            made = json.loads((root / 'knowledge' / f'{record_id}.json').read_text(
                encoding='utf-8'))
            self.assertEqual(made['assisted_by'], [{'tool': 'Synthetic helper'}])
            self.assertNotIn('model', made['assisted_by'][0])

    def test_experiment_fields_permissions_outcome_and_source_revision_are_recorded(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'draft', 'A failed check',
                                   '--type', 'experiment',
                                   '--source', 'https://example.org/s',
                                   '--summary', 'A safe public summary.']), 0)
            path = root / 'local/drafts' / 'a-failed-check.md'
            text = path.read_text(encoding='utf-8')
            fields = (
                'assisted_by: {"tool": "Synthetic helper", "model": "unknown"}\n'
                'ai_processing: deny\nredistribution: unknown\nlicence: CC-BY-4.0\n'
                'source_revision: read 2026-12-25\n'
                'limitations: One synthetic run only.\n'
                'hypothesis: The synthetic check passes.\n'
                'method: Run one synthetic check.\n'
                'expected: Pass.\nobserved: It failed.\n'
                'result: refuted\noutcome: failed\n\n'
            )
            path.write_text(text.replace('## Context\n', fields + '## Context\n', 1),
                            encoding='utf-8')
            record_id, errors = promote(root, 'a-failed-check')
            self.assertEqual(errors, [])
            made = json.loads((root / 'knowledge' / f'{record_id}.json').read_text(
                encoding='utf-8'))
            self.assertEqual(made['result'], 'refuted')
            self.assertEqual(made['outcome'], 'failed')
            self.assertEqual(made['observed'], 'It failed.')
            self.assertEqual(made['ai_processing'], 'deny')
            self.assertEqual(made['redistribution'], 'unknown')
            self.assertEqual(made['sources'][0]['revision'], 'read 2026-12-25')
            self.assertEqual(made['assisted_by'][0]['model'], 'unknown')
            self.assertEqual(validate_record(made)[0], [])

    def test_unknown_outcome_is_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'draft', 'Unclear outcome',
                                   '--source', 'https://example.org/s',
                                   '--summary', 'A safe sentence.']), 0)
            path = root / 'local/drafts' / 'unclear-outcome.md'
            text = path.read_text(encoding='utf-8')
            path.write_text(text.replace('## Context\n', 'outcome: unknown\n\n## Context\n',
                                        1), encoding='utf-8')
            record_id, errors = promote(root, 'unclear-outcome')
            self.assertEqual(errors, [])
            made = json.loads((root / 'knowledge' / f'{record_id}.json').read_text(
                encoding='utf-8'))
            self.assertEqual(made['outcome'], 'unknown')

    def test_promotion_keeps_the_approved_record_unchanged_and_stages_the_next_version(self):
        from core import updates
        with tempfile.TemporaryDirectory() as d:
            old_history = [{'status': 'approved', 'at': '2026-01-01', 'by': 'A person',
                            'note': 'Original approval.'}]
            root = node(d, [record(id='existing', type='lesson', title='Old version',
                                   summary='Old summary.', review_status='approved',
                                   captured_at='2026-01-01', review_history=old_history)])
            self.assertEqual(main(['--root', str(root), 'draft', 'New version',
                                   '--source', 'https://example.org/new',
                                   '--summary', 'A new public summary.']), 0)
            path = root / 'local/drafts' / 'new-version.md'
            text = path.read_text(encoding='utf-8')
            path.write_text(text.replace('## Context\n',
                                         'public_id: existing\n\n## Context\n', 1),
                            encoding='utf-8')
            record_id, errors = promote(root, 'new-version')
            self.assertEqual(record_id, 'existing')
            self.assertEqual(errors, [])
            before = json.loads((root / 'knowledge/existing.json').read_text(
                encoding='utf-8'))
            self.assertEqual(before['title'], 'Old version')
            self.assertEqual(before['review_history'], old_history)
            update = json.loads((root / 'knowledge/updates/existing.json').read_text(
                encoding='utf-8'))
            self.assertEqual(update['status'], 'pending')
            self.assertIn('title', update['set_fields'])
            # A person can apply the update; the earlier review history remains.
            _summary, apply_errors = updates.apply_update(
                root, 'existing', reviewer='A person', note='Reviewed the new version.')
            self.assertEqual(apply_errors, [])
            after = json.loads((root / 'knowledge/existing.json').read_text(
                encoding='utf-8'))
            self.assertEqual(after['title'], 'New version')
            self.assertEqual(after['review_history'][0], old_history[0])
            self.assertEqual(len(after['review_history']), 2)


class TestPublicReuse(unittest.TestCase):
    def test_public_learning_and_permissions_are_available_through_html_json_and_mcp(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='reuse-one', type='lesson', title='Reuse one',
                summary='A public lesson to reuse.', review_status='approved',
                ai_processing='deny', redistribution='unknown',
                sources=[{'url': 'https://example.org/source', 'revision': 'v1'}])])
            site = build(root)
            page = (site / 'records/reuse-one/index.html').read_text(encoding='utf-8')
            self.assertIn('AI processing: deny', page)
            self.assertIn('Redistribution: unknown', page)
            data = json.loads((site / 'records/reuse-one/index.json').read_text(
                encoding='utf-8'))
            self.assertEqual(data['ai_processing'], 'deny')
            self.assertEqual(data['redistribution'], 'unknown')
            resources = json.loads((site / 'resources.json').read_text(encoding='utf-8'))
            self.assertEqual(resources[0]['ai_processing'], 'deny')
            index = json.loads((site / 'records/index.json').read_text(encoding='utf-8'))
            self.assertEqual(index['records'][0]['ai_processing'], 'deny')
            result = mcp_server._call(root, 'search_records', {'query': 'Reuse one'})
            items = json.loads(result['content'][0]['text'])
            self.assertEqual(items[0]['id'], 'reuse-one')
            self.assertEqual(items[0]['ai_processing'], 'deny')
            self.assertEqual(items[0]['redistribution'], 'unknown')
            full = mcp_server._call(root, 'get_record', {'id': 'reuse-one'})
            full_record = json.loads(full['content'][0]['text'])
            self.assertEqual(full_record['summary'], 'A public lesson to reuse.')
            # No skill is installed: the existing links and MCP tools carry the record.
            self.assertIn('records/reuse-one/', (site / 'records/index.html').read_text(
                encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
