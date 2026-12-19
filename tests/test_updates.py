import contextlib, io, json, pathlib, tempfile, unittest

from core.build import build
from core.cli import main
from core.importer import apply, plan
from core.updates import apply_update, content_hash, load_update, stage
from tests.support import node, record

DOC = """# Compilation

## Platform list

| Resource | What to look at |
| --- | --- |
| [Alpha platform](https://alpha.example/) | The first platform. |
| [Beta platform](https://beta.example/) | The second platform. |
"""


def node_with_doc(directory, record_overrides=None, doc=DOC):
    overrides = {'id': 'platform-list', 'title': 'Platform list',
                 'review_status': 'approved', 'summary': 'Approved summary.',
                 'sources': [{'url': 'https://alpha.example/', 'position': 'The first platform.'}]}
    overrides.update(record_overrides or {})
    root = node(directory, [record(**overrides)])
    path = pathlib.Path(directory) / 'doc.md'
    path.write_text(doc, encoding='utf-8')
    return root, path


def saved(root, record_id='platform-list'):
    return json.loads((root / 'knowledge' / f'{record_id}.json').read_text(encoding='utf-8'))


class TestStaging(unittest.TestCase):
    def test_import_does_not_change_an_approved_record(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            before = saved(root)
            result = plan(root, doc)
            self.assertEqual(result['records'][0]['action'], 'stage')
            apply(root, result)
            after = saved(root)
            self.assertEqual(after['sources'], before['sources'])
            self.assertEqual(after['review_status'], 'approved')
            update = load_update(root, 'platform-list')
            self.assertEqual(update['status'], 'pending')
            self.assertEqual([s['url'] for s in update['add_sources']],
                             ['https://beta.example/'])
            self.assertEqual(update['base'], content_hash(before))

    def test_staged_source_is_not_published(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            build(root)
            html = (root / 'site/records/platform-list/index.html').read_text(encoding='utf-8')
            exported = (root / 'site/resources.json').read_text(encoding='utf-8')
            self.assertNotIn('beta.example', html)
            self.assertNotIn('beta.example', exported)

    def test_report_says_what_would_be_staged(self):
        from core.importer import report
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            text = report(plan(root, doc))
            self.assertIn('Staged updates for review: 1', text)
            self.assertIn('+1 new', text)

    def test_report_says_when_nothing_is_new(self):
        from core.importer import report
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            self.assertNotIn('Staged updates for review', report(plan(root, doc)))
            self.assertIn('Already up to date: 1 matched record(s)', report(plan(root, doc)))

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            before = (root / 'knowledge/platform-list.json').read_text(encoding='utf-8')
            self.assertEqual(main(['--root', str(root), 'import', str(doc), '--dry-run']), 0)
            self.assertEqual(load_update(root, 'platform-list'), None)
            self.assertEqual((root / 'knowledge/platform-list.json').read_text(encoding='utf-8'),
                             before)

    def test_repeat_import_stages_nothing_new(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            second = plan(root, doc)
            self.assertEqual(second['records'][0]['new_sources'], [])
            self.assertIn(('https://beta.example/', 'already staged for platform-list'),
                          second['skipped'])

    def test_editorial_changes_survive_an_import(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            edited = saved(root)
            edited['title'] = 'Platform list, edited by hand'
            edited['summary'] = 'A hand-written summary.'
            (root / 'knowledge/platform-list.json').write_text(json.dumps(edited), encoding='utf-8')
            apply(root, plan(root, doc))
            after = saved(root)
            self.assertEqual(after['title'], 'Platform list, edited by hand')
            self.assertEqual(after['summary'], 'A hand-written summary.')

    def test_record_id_need_not_match_its_filename(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            (root / 'knowledge/oddly-named-file.json').write_text(json.dumps(record(
                id='different-id', title='Platform list', review_status='approved',
                summary='Approved summary.',
                sources=[{'url': 'https://alpha.example/'}])), encoding='utf-8')
            doc = pathlib.Path(d) / 'doc.md'
            doc.write_text(DOC, encoding='utf-8')
            apply(root, plan(root, doc))
            update = load_update(root, 'different-id')
            self.assertEqual(update['status'], 'pending')
            self.assertEqual(main(['--root', str(root), 'approve', 'different-id',
                                   '--update', '--yes', '--reviewer', 'Test Maintainer']), 0)
            saved = json.loads((root / 'knowledge/oddly-named-file.json').read_text())
            self.assertEqual(len(saved['sources']), 2)

    def test_rejected_records_are_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d, {'review_status': 'rejected'})
            result = plan(root, doc)
            self.assertEqual(result['records'][0]['action'], 'skip')
            apply(root, result)
            self.assertIsNone(load_update(root, 'platform-list'))


class TestApplyingUpdates(unittest.TestCase):
    def test_apply_preserves_history_and_status(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            before = saved(root)
            before['review_history'] = [{'status': 'approved', 'at': '2026-11-29',
                                         'by': 'First reviewer', 'note': 'Original'}]
            (root / 'knowledge/platform-list.json').write_text(json.dumps(before), encoding='utf-8')
            apply(root, plan(root, doc))
            applied = main(['--root', str(root), 'approve', 'platform-list', '--update',
                            '--yes', '--reviewer', 'Second reviewer', '--note', 'Beta added'])
            self.assertEqual(applied, 0)
            after = saved(root)
            self.assertEqual([s['url'] for s in after['sources']],
                             ['https://alpha.example/', 'https://beta.example/'])
            self.assertEqual(after['review_status'], 'approved')
            history = after['review_history']
            self.assertEqual(history[0]['by'], 'First reviewer')
            self.assertEqual(history[-1]['by'], 'Second reviewer')
            self.assertEqual(history[-1]['change'], 'update')
            self.assertEqual(load_update(root, 'platform-list')['status'], 'applied')

    def test_stale_update_is_refused_and_marked(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            edited = saved(root)
            edited['summary'] = 'Changed after staging.'
            (root / 'knowledge/platform-list.json').write_text(json.dumps(edited), encoding='utf-8')
            status = main(['--root', str(root), 'approve', 'platform-list', '--update', '--yes',
                           '--reviewer', 'Test Maintainer'])
            self.assertEqual(status, 1)
            self.assertEqual(load_update(root, 'platform-list')['status'], 'stale')
            self.assertEqual(saved(root)['summary'], 'Changed after staging.')
            self.assertEqual(len(saved(root)['sources']), 1)

    def test_invalid_update_leaves_the_record_usable(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            stage(root, 'platform-list', set_fields={'title': ''})
            status = main(['--root', str(root), 'approve', 'platform-list', '--update', '--yes',
                           '--reviewer', 'Test Maintainer'])
            self.assertEqual(status, 1)
            self.assertEqual(saved(root)['title'], 'Platform list')
            self.assertEqual(saved(root)['review_status'], 'approved')

    def test_updates_marks_a_pending_base_that_no_longer_matches(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            with contextlib.redirect_stdout(io.StringIO()) as out:
                main(['--root', str(root), 'updates'])
            self.assertIn('[pending]', out.getvalue())
            edited = saved(root)
            edited['summary'] = 'Changed after staging.'
            (root / 'knowledge/platform-list.json').write_text(json.dumps(edited), encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()) as out:
                main(['--root', str(root), 'updates'])
            self.assertIn('[stale]', out.getvalue())
    def test_unknown_id_lists_the_staged_updates(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            with contextlib.redirect_stderr(io.StringIO()) as err:
                status = main(['--root', str(root), 'approve', '128', '--update',
                               '--yes', '--reviewer', 'Test Maintainer'])
            self.assertEqual(status, 1)
            self.assertIn('no staged update', err.getvalue())
            self.assertIn('platform-list', err.getvalue())
            self.assertIn('not pull-request numbers', err.getvalue())

    def test_approve_update_with_nothing_staged_checks_the_branch(self):
        with tempfile.TemporaryDirectory() as d:
            root, _doc = node_with_doc(d)
            with contextlib.redirect_stderr(io.StringIO()) as err:
                status = main(['--root', str(root), 'approve', 'platform-list', '--update',
                               '--yes', '--reviewer', 'Test Maintainer'])
            self.assertEqual(status, 1)
            self.assertIn('nothing is staged in this checkout', err.getvalue())

    def test_batch_approve_publishes_several_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='first-record', title='First', review_status='pending',
                       sources=[{'url': 'https://example.org/a', 'position': 'A.'}]),
                record(id='second-record', title='Second', review_status='pending',
                       sources=[{'url': 'https://example.org/b', 'position': 'B.'}]),
            ])
            status = main(['--root', str(root), 'approve', 'first-record', 'second-record',
                           '--needs-review', '--yes', '--reviewer', 'Test Maintainer',
                           '--note', 'Batch: first pass'])
            self.assertEqual(status, 0)
            for record_id in ('first-record', 'second-record'):
                saved_record = saved(root, record_id)
                self.assertEqual(saved_record['review_status'], 'approved')
                self.assertTrue(saved_record['needs_review'])
                self.assertEqual(saved_record['review_history'][-1]['note'],
                                 'Batch: first pass')

    def test_staged_applies_every_pending_update(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            second = record(id='second-list', title='Second list', review_status='approved',
                            summary='Second summary.',
                            sources=[{'url': 'https://gamma.example/', 'position': 'Gamma.'}])
            (root / 'knowledge/second-list.json').write_text(json.dumps(second), encoding='utf-8')
            stage(root, 'second-list',
                  add_sources=[{'url': 'https://delta.example/', 'position': 'Delta.'}])
            status = main(['--root', str(root), 'approve', '--staged', '--yes',
                           '--reviewer', 'Test Maintainer'])
            self.assertEqual(status, 0)
            self.assertEqual(load_update(root, 'platform-list')['status'], 'applied')
            self.assertEqual(load_update(root, 'second-list')['status'], 'applied')

    def test_review_reports_optional_unreviewed_listings(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='first-record', review_status='pending',
                                   sources=[{'url': 'https://example.org/a',
                                             'position': 'A.'}])])
            main(['--root', str(root), 'approve', 'first-record', '--needs-review', '--yes',
                  '--reviewer', 'Test Maintainer'])
            with contextlib.redirect_stdout(io.StringIO()) as out:
                status = main(['--root', str(root), 'review'])
            self.assertEqual(status, 0)
            self.assertIn('Review status: 1 listed without a recorded human review', out.getvalue())
            self.assertIn('Reviewing them is optional', out.getvalue())
            self.assertIn('review --sample 5', out.getvalue())
            self.assertNotIn('first-record', out.getvalue())
            with contextlib.redirect_stdout(io.StringIO()) as out:
                main(['--root', str(root), 'review', '--all'])
            self.assertIn('first-record', out.getvalue())

    def test_review_class_is_recorded_and_listed(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='first-record', review_status='pending',
                                   sources=[{'url': 'https://example.org/a',
                                             'position': 'A.'}])])
            main(['--root', str(root), 'approve', 'first-record', '--needs-review', '--yes',
                  '--reviewer', 'Test Maintainer', '--class', 'batch-publication',
                  '--note', 'OCC batch'])
            self.assertEqual(saved(root, 'first-record')['review_history'][-1]['class'],
                             'batch-publication')
            with contextlib.redirect_stdout(io.StringIO()) as out:
                main(['--root', str(root), 'review-log', '--class', 'batch-publication'])
            self.assertIn('batch-publication', out.getvalue())
            self.assertIn('first-record', out.getvalue())

    def test_rejecting_an_update_leaves_the_record_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            root, doc = node_with_doc(d)
            apply(root, plan(root, doc))
            self.assertEqual(main(['--root', str(root), 'reject', 'platform-list',
                                   '--update', '--yes', '--reviewer', 'Test Maintainer']), 0)
            self.assertEqual(load_update(root, 'platform-list')['status'], 'rejected')
            self.assertEqual(len(saved(root)['sources']), 1)


    def test_staging_after_an_applied_update_archives_the_finished_one(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='platform-list', review_status='approved',
                                   sources=[{'url': 'https://alpha.example/'}])])
            stage(root, 'platform-list', add_sources=[{'url': 'https://beta.example/'}])
            self.assertEqual(main(['--root', str(root), 'approve', 'platform-list', '--update',
                                   '--yes', '--reviewer', 'Test Maintainer']), 0)
            stage(root, 'platform-list', add_sources=[{'url': 'https://gamma.example/'}])

            archived = sorted((root / 'knowledge/updates/applied').glob('*.json'))
            self.assertEqual(len(archived), 1)
            finished = json.loads(archived[0].read_text(encoding='utf-8'))
            self.assertEqual(finished['status'], 'applied')
            self.assertEqual([s['url'] for s in finished['add_sources']],
                             ['https://beta.example/'])
            current = load_update(root, 'platform-list')
            self.assertEqual(current['status'], 'pending')
            self.assertEqual([s['url'] for s in current['add_sources']],
                             ['https://gamma.example/'])

    def test_staging_after_a_rejected_update_archives_it(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='platform-list', review_status='approved',
                                   sources=[{'url': 'https://alpha.example/'}])])
            stage(root, 'platform-list', add_sources=[{'url': 'https://beta.example/'}])
            self.assertEqual(main(['--root', str(root), 'reject', 'platform-list', '--update',
                                   '--yes', '--reviewer', 'Test Maintainer']), 0)
            stage(root, 'platform-list', add_sources=[{'url': 'https://gamma.example/'}])
            archived = sorted((root / 'knowledge/updates/applied').glob('*.json'))
            self.assertEqual([json.loads(p.read_text())['status'] for p in archived],
                             ['rejected'])


class TestSourceTitles(unittest.TestCase):
    def test_labels_become_source_titles(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = pathlib.Path(d) / 'doc.md'
            doc.write_text("""# Doc

## Links

| Resource | What to look at |
| --- | --- |
| [HL7 FHIR](https://hl7.org/fhir/) | Defines resources. |
| [SMART App Launch](https://hl7.org/fhir/smart-app-launch/) | Defines app launch. |
""", encoding='utf-8')
            apply(root, plan(root, doc))
            sources = saved(root, 'links')['sources']
            self.assertEqual({s['url']: s['title'] for s in sources},
                             {'https://hl7.org/fhir/': 'HL7 FHIR',
                              'https://hl7.org/fhir/smart-app-launch/': 'SMART App Launch'})

    def test_title_renders_as_link_text_and_survives_export(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='titled', review_status='approved', sources=[
                {'url': 'https://hl7.org/fhir/', 'title': 'HL7 FHIR', 'position': 'Defines resources.'}])])
            build(root)
            html = (root / 'site/records/titled/index.html').read_text(encoding='utf-8')
            self.assertIn('>HL7 FHIR</a>', html)
            self.assertIn('href="https://hl7.org/fhir/"', html)
            exported = json.loads((root / 'site/resources.json').read_text())
            self.assertEqual(exported[0]['sources'][0]['title'], 'HL7 FHIR')

    def test_url_fallback_without_a_title(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='plain', review_status='approved', sources=[
                {'url': 'https://example.org/plain'}])])
            build(root)
            html = (root / 'site/records/plain/index.html').read_text(encoding='utf-8')
            self.assertIn('>https://example.org/plain</a>', html)

    def test_placeholder_labels_are_not_titles(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = pathlib.Path(d) / 'doc.md'
            doc.write_text("""# Doc

## Links

| Resource | What to look at |
| --- | --- |
| [link](https://example.org/one) | First. |
""", encoding='utf-8')
            apply(root, plan(root, doc))
            self.assertNotIn('title', saved(root, 'links')['sources'][0])

    def test_shared_annotation_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = pathlib.Path(d) / 'doc.md'
            doc.write_text("""# Doc

## Links

| Resource | What to look at |
| --- | --- |
| [One](https://example.org/one) and [Two](https://example.org/two) | One shared note. |
""", encoding='utf-8')
            result = plan(root, doc)
            self.assertEqual(len(result['shared']), 1)
            self.assertEqual(len(result['shared'][0]['urls']), 2)


class TestUpdateValidation(unittest.TestCase):
    def test_malformed_update_file_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved')])
            (root / 'knowledge/updates').mkdir()
            (root / 'knowledge/updates/broken.json').write_text('{"status": "pending"}',
                                                               encoding='utf-8')
            self.assertEqual(main(['--root', str(root), 'validate']), 1)


class TestWorkflowText(unittest.TestCase):
    def test_auto_summary_is_not_rendered_as_next_steps(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            doc = pathlib.Path(d) / 'doc.md'
            doc.write_text("""# Doc

## Links

| Resource | What to look at |
| --- | --- |
| [One](https://example.org/one) | First. |
""", encoding='utf-8')
            apply(root, plan(root, doc))
            created = saved(root, 'links')
            self.assertNotIn('next_steps', created)
            self.assertEqual(created['summary_status'], 'auto')
            main(['--root', str(root), 'approve', 'links', '--yes',
                  '--reviewer', 'Test Maintainer'])
            build(root)
            html = (root / 'site/records/links/index.html').read_text(encoding='utf-8')
            self.assertNotIn('Edit the auto-generated summary', html)


if __name__ == '__main__':
    unittest.main()
