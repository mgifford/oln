import contextlib, io, json, os, pathlib, tempfile, unittest
from unittest import mock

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
                                   'https://example.org/some-article', '--public']), 0)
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
            self.assertEqual(main(['--root', str(root), 'capture', url, '--public']), 0)
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://example.org/some-article', '--public']), 1)
            self.assertEqual(len(knowledge(root)), 1)

    def test_unsafe_url_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'javascript:alert(1)', '--public']), 2)
            self.assertEqual(knowledge(root), {})

    def test_id_collision_gets_a_suffix(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='some-article')])
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://elsewhere.example/some-article', '--public']), 0)
            self.assertIn('some-article-2', knowledge(root))


class TestReflectiveCommands(unittest.TestCase):
    def test_capture_is_private_by_default(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://example.org/talk']), 0)
            self.assertEqual(knowledge(root), {})
            drafts = list((root / 'local/drafts').glob('*.md'))
            self.assertEqual(len(drafts), 1)
            self.assertIn('https://example.org/talk', drafts[0].read_text())

    def test_capture_does_not_duplicate_an_existing_draft(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'capture', 'https://example.org/talk'])
            self.assertEqual(main(['--root', str(root), 'capture',
                                   'https://example.org/talk']), 1)
            self.assertEqual(len(list((root / 'local/drafts').glob('*.md'))), 1)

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


class TestDraftFromHandoff(unittest.TestCase):
    def test_draft_links_the_handoff_without_copying_it(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            handoff = pathlib.Path(d) / 'handoff.md'
            handoff.write_text('# Secret title\n\n## Context\n\nSensitive detail.\n',
                               encoding='utf-8')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(['--root', str(root), 'draft',
                                       '--from-handoff', str(handoff)]), 0)
            draft = next((root / 'local/drafts').glob('*.md'))
            text = draft.read_text(encoding='utf-8')
            self.assertIn('handoff: ' + str(handoff), text)
            self.assertIn('handoff_sha256: ', text)
            self.assertIn('# Secret title', text)
            self.assertNotIn('Sensitive detail.', text)
            self.assertNotIn('event:', text)

    def test_handoff_promotion_keeps_private_metadata_local(self):
        from core.notes import promote, read_draft
        for target in ('new-title', 'sample'):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as d:
                root = node(d, [record(review_status='approved')])
                handoff = root / 'secret.md'
                handoff.write_text('# Secret heading\nPrivate detail.', encoding='utf-8')
                self.assertEqual(main(['--root', d, 'draft', '--from-handoff', str(handoff),
                                       '--source', 'https://example.org/source',
                                       '--summary', 'Safe summary']), 0)
                draft_id = 'secret-heading'
                path = root / 'local/drafts' / (draft_id + '.md')
                self.assertIn('public_title', ' '.join(promote(root, draft_id)[1]))
                self.assertEqual(list(knowledge(root)), ['sample'])
                fields = 'public_title: New title\npublic_context: Workshop\nseries: training\n'
                if target == 'sample':
                    fields += 'public_id: sample\n'
                path.write_text(path.read_text().replace('## Context', fields + '\n## Context\nSecret'),
                                encoding='utf-8')
                self.assertEqual(promote(root, draft_id), (target, []))
                if target == 'sample':
                    output = (root / 'knowledge/updates/sample.json').read_text()
                    update = json.loads(output)
                    self.assertEqual(update['status'], 'pending')
                    self.assertEqual(knowledge(root)['sample']['title'], 'Sample resource')
                    fields = update['set_fields']
                else:
                    output = (root / 'knowledge/new-title.json').read_text()
                    fields = json.loads(output)
                    self.assertEqual(fields['review_status'], 'pending')
                self.assertEqual(fields['title'], 'New title')
                self.assertEqual(fields['context'], 'Workshop')
                self.assertEqual(fields['series'], 'training')
                self.assertNotIn('secret', output.lower())
                self.assertNotIn('handoff_sha256', output)
                self.assertIn('handoff_sha256', read_draft(root, draft_id)['meta'])

    def test_missing_handoff_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                self.assertEqual(main(['--root', str(root), 'draft',
                                       '--from-handoff', str(pathlib.Path(d) / 'nope.md')]), 2)
            self.assertIn('no handoff file', err.getvalue())


class TestShare(unittest.TestCase):
    def test_share_prints_title_summary_link_and_caveat(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', title='One', summary='A shareable summary.',
                                   review_status='approved', visibility='public')])
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main(['--root', str(root), 'share', 'one']), 0)
            text = out.getvalue()
            self.assertIn('One', text)
            self.assertIn('A shareable summary.', text)
            self.assertIn('https://example.org/records/one/', text)
            self.assertIn('Verification: unverified', text)

    def test_share_refuses_a_pending_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one')])
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                self.assertEqual(main(['--root', str(root), 'share', 'one']), 1)
            self.assertIn('only approved public records', err.getvalue())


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

    def test_approve_needs_review_labels_the_page_until_reviewed(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='early', summary='A claim.')])
            self.assertEqual(main(['--root', str(root), 'approve', 'early', '--yes',
                                   '--needs-review', '--reviewer', 'Test Maintainer']), 0)
            saved = knowledge(root)['early']
            self.assertEqual(saved['review_status'], 'approved')
            self.assertIs(saved['needs_review'], True)
            self.assertIs(saved['review_history'][-1]['needs_review'], True)
            self.assertEqual(main(['--root', str(root), 'build']), 0)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('Not yet reviewed.', html)
            self.assertIn('Review: not yet reviewed', html)
            self.assertNotIn('Reviewed public knowledge', html)
            exported = json.loads((root / 'site/resources.json').read_text(encoding='utf-8'))
            items = exported if isinstance(exported, list) else exported.get('records', exported.get('resources', []))
            self.assertTrue(any(r.get('id') == 'early' and r.get('needs_review') is True
                                for r in items))
            self.assertEqual(main(['--root', str(root), 'approve', 'early', '--yes',
                                   '--reviewer', 'Test Maintainer', '--note', 'Full review']), 0)
            saved = knowledge(root)['early']
            self.assertNotIn('needs_review', saved)
            self.assertIs(saved['review_history'][-1]['needs_review'], False)
            self.assertEqual(main(['--root', str(root), 'build']), 0)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertNotIn('Not yet reviewed.', html)
            self.assertIn('Review: human-reviewed', html)

    def test_needs_review_must_be_boolean(self):
        from core.validate import validate_record
        errors, _ = validate_record(record(id='odd', summary='A claim.', needs_review='yes'))
        self.assertIn('needs_review must be true or false', errors)

    def test_review_decisions_need_a_named_reviewer(self):
        environment = {k: v for k, v in os.environ.items() if k != 'OLN_REVIEWER'}
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.dict(os.environ, environment, clear=True):
            root = node(d, [record(id='ready', summary='A claim.')])
            self.assertEqual(main(['--root', str(root), 'approve', 'ready', '--yes']), 2)
            self.assertEqual(main(['--root', str(root), 'reject', 'ready', '--yes']), 2)
            self.assertEqual(knowledge(root)['ready']['review_status'], 'pending')
            self.assertNotIn('review_history', knowledge(root)['ready'])
            os.environ['OLN_REVIEWER'] = 'Named Reviewer'
            self.assertEqual(main(['--root', str(root), 'approve', 'ready', '--yes']), 0)
            self.assertEqual(knowledge(root)['ready']['review_history'][-1]['by'],
                             'Named Reviewer')

    def test_approve_requires_summary(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='empty', summary='')])
            self.assertEqual(main(['--root', str(root), 'approve', 'empty', '--yes']), 1)
            self.assertEqual(knowledge(root)['empty']['review_status'], 'pending')

    def test_approve_refuses_private(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='secret', visibility='private')])
            self.assertEqual(main(['--root', str(root), 'approve', 'secret', '--yes']), 1)

    def test_reject_is_recorded_and_excluded(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='doubtful', summary='A claim.')])
            self.assertEqual(main(['--root', str(root), 'reject', 'doubtful', '--yes',
                                   '--reviewer', 'Test Maintainer',
                                   '--note', 'Source does not support the claim']), 0)
            saved = knowledge(root)['doubtful']
            self.assertEqual(saved['review_status'], 'rejected')
            self.assertEqual(saved['review_history'][0]['status'], 'rejected')
            self.assertEqual(main(['--root', str(root), 'build']), 0)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertNotIn('doubtful', html)

    def test_reject_can_be_reversed_by_approval(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='again', summary='A claim.')])
            main(['--root', str(root), 'reject', 'again', '--yes', '--reviewer', 'Test Maintainer'])
            self.assertEqual(main(['--root', str(root), 'approve', 'again', '--yes',
                                   '--reviewer', 'Test Maintainer']), 0)
            statuses = [entry['status'] for entry in knowledge(root)['again']['review_history']]
            self.assertEqual(statuses, ['rejected', 'approved'])

    def test_review_strict(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='pending')])
            self.assertEqual(main(['--root', str(root), 'review']), 0)
            self.assertEqual(main(['--root', str(root), 'review', '--strict']), 1)

    def test_review_sample_is_small_and_strict_ignores_optional_review(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='listed-one', review_status='approved', needs_review=True),
                record(id='listed-two', review_status='approved', needs_review=True),
            ])
            with contextlib.redirect_stdout(io.StringIO()) as out:
                status = main(['--root', str(root), 'review', '--sample', '1',
                               '--seed', 'fixed'])
            self.assertEqual(status, 0)
            self.assertIn('Sample of 1 (seed', out.getvalue())
            self.assertEqual(
                sum(name in out.getvalue() for name in ('listed-one', 'listed-two')), 1)
            self.assertEqual(main(['--root', str(root), 'review', '--strict']), 0)

    def test_validate_command_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='ok')])
            self.assertEqual(main(['--root', str(root), 'validate']), 0)
            (root / 'knowledge/bad.json').write_text('{"id": "Bad Id"}', encoding='utf-8')
            self.assertEqual(main(['--root', str(root), 'validate']), 1)


if __name__ == '__main__':
    unittest.main()
