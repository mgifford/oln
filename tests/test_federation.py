import json, pathlib, tempfile, unittest

from core.build import build
from core.cli import main
from core.federation import export_bundle, import_bundle, read_bundle, remove_peer
from core.validate import validate_record
from tests.support import node, record


def make_node(directory, node_id, records):
    root = node(directory, records)
    cfg = json.loads((root / 'config/node.json').read_text())
    cfg['id'] = node_id
    cfg['name'] = f'Node {node_id}'
    (root / 'config/node.json').write_text(json.dumps(cfg), encoding='utf-8')
    return root


def sample_records():
    rich = record(id='alpha', title='Alpha', review_status='approved',
                  verification='partially-verified',
                  verification_note='Specification read.',
                  evidence=[{'url': 'https://example.org/spec', 'type': 'standard',
                             'stance': 'supports', 'summary': 'Defines it.',
                             'limitations': 'Not a deployment test.',
                             'visibility': 'public', 'review_status': 'approved'}],
                  sources=[{'url': 'https://example.org/spec', 'title': 'Spec',
                            'position': 'Defines it.'}])
    return [rich, record(id='beta', title='Beta', review_status='approved')]


class TestExport(unittest.TestCase):
    def test_bundle_has_a_manifest_and_matching_hash(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            out = pathlib.Path(d) / 'bundle'
            manifest = export_bundle(root, out)
            self.assertEqual(manifest['schema_version'], 2)
            self.assertEqual(manifest['record_count'], 2)
            loaded, records, errors = read_bundle(out)
            self.assertEqual(errors, [])
            self.assertEqual(len(records), 2)
            self.assertEqual(loaded['id'], 'node-a')

    def test_build_manifest_matches_export_shape(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            build(root)
            manifest = json.loads((root / 'site/federation.json').read_text())
            self.assertEqual(manifest['schema_version'], 2)
            self.assertIn('resources_sha256', manifest)
            loaded, records, errors = read_bundle(root / 'site')
            self.assertEqual(errors, [])
            self.assertEqual(loaded['id'], 'node-a')
            self.assertEqual({row['id'] for row in records}, {'alpha', 'beta'})

            peer = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            report = import_bundle(peer, root / 'site', dry_run=True)
            self.assertEqual(report['errors'], [])
            self.assertEqual(sorted(report['imported']), ['alpha', 'beta'])
            self.assertEqual(list((peer / 'knowledge').glob('*.json')), [])


class TestImport(unittest.TestCase):
    def test_import_creates_pending_records_with_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(b, bundle)
            self.assertEqual(sorted(report['imported']), ['alpha', 'beta'])
            imported = json.loads((b / 'knowledge/alpha.json').read_text())
            self.assertEqual(imported['review_status'], 'pending')
            self.assertEqual(imported['visibility'], 'public')
            self.assertEqual(imported['origin']['node'], 'node-a')
            self.assertEqual(imported['origin']['record'], 'alpha')
            self.assertTrue(imported['origin']['revision'])
            self.assertEqual(imported['evidence'][0]['type'], 'standard')

    def test_imported_records_are_not_published_until_reviewed(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            build(b)
            html = (b / 'site/index.html').read_text(encoding='utf-8')
            self.assertNotIn('Alpha', html)
            main(['--root', str(b), 'approve', 'alpha', '--yes', '--reviewer', 'Test Maintainer'])
            build(b)
            html = (b / 'site/records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('Alpha', html)
            self.assertIn('Imported from', html)
            self.assertIn('node-a', html)

    def test_claims_travel_with_an_imported_record(self):
        with tempfile.TemporaryDirectory() as d:
            claimed = sample_records()[0]
            claimed['claims'] = [{'id': 'one', 'text': 'An imported assertion.'}]
            claimed['evidence'][0]['claim'] = 'one'
            a = make_node(pathlib.Path(d) / 'a', 'node-a', [claimed])
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            imported = json.loads((b / 'knowledge/alpha.json').read_text())
            self.assertEqual(imported['claims'][0]['text'], 'An imported assertion.')
            self.assertEqual(imported['evidence'][0]['claim'], 'one')

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(b, bundle, dry_run=True)
            self.assertEqual(len(report['imported']), 2)
            self.assertEqual(list((b / 'knowledge').glob('*.json')), [])

    def test_repeat_import_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            report = import_bundle(b, bundle)
            self.assertEqual(report['imported'], [])
            self.assertTrue(all('already imported' in why for _id, why in report['skipped']))

    def test_self_import_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(a, bundle)
            self.assertTrue(any('exported by this node' in e for e in report['errors']))

    def test_tampered_bundle_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            resources = bundle / 'resources.json'
            resources.write_text(resources.read_text().replace('Alpha', 'Tampered'))
            _manifest, _records, errors = read_bundle(bundle)
            self.assertTrue(any('does not match the hash' in e for e in errors))
            report = import_bundle(b, bundle)
            self.assertEqual(report['imported'], [])

    def test_local_id_collision_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b',
                          [record(id='alpha', title='Local alpha', review_status='approved')])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(b, bundle)
            self.assertIn('alpha', [rid for rid, _why in report['skipped']])

    def test_blocked_domain_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            bad = record(id='bad', title='Bad', review_status='approved',
                         sources=[{'url': 'https://x.com/someone/status/1'}])
            a = make_node(pathlib.Path(d) / 'a', 'node-a', [bad])
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            # export happens through the public projection, which keeps the source
            export_bundle(a, bundle)
            report = import_bundle(b, bundle)
            self.assertTrue(report['rejected'])
            self.assertEqual(report['imported'], [])

    def test_a_peer_repository_that_is_not_a_web_url_is_dropped(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            # The manifest is not covered by the records hash, so a peer can set anything.
            manifest = json.loads((bundle / 'federation.json').read_text())
            manifest['repository'] = 'javascript:alert(document.domain)'
            (bundle / 'federation.json').write_text(json.dumps(manifest), encoding='utf-8')
            report = import_bundle(b, bundle)
            self.assertEqual(sorted(report['imported']), ['alpha', 'beta'])
            origin = json.loads((b / 'knowledge/alpha.json').read_text())['origin']
            self.assertNotIn('repository', origin)

    def test_an_unsafe_origin_repository_is_a_validation_error(self):
        imported = record(origin={'node': 'peer', 'record': 'x', 'revision': 'abc',
                                  'imported_at': '2026-01-01',
                                  'repository': 'javascript:alert(1)'})
        errors, _warnings = validate_record(imported)
        self.assertIn('origin.repository must be an absolute http(s) URL', errors)


class TestUnsubscribe(unittest.TestCase):
    def test_remove_peer_deletes_only_its_records(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b',
                          [record(id='local', title='Local', review_status='approved')])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            removed = remove_peer(b, 'node-a')
            self.assertEqual(sorted(removed), ['alpha', 'beta'])
            self.assertEqual([p.stem for p in (b / 'knowledge').glob('*.json')], ['local'])


class TestReadingsAndReconciliation(unittest.TestCase):
    def test_peer_annotations_arrive_as_readings_not_local_annotations(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            main(['--root', str(a), 'annotate', 'alpha', '--body', 'Node A reading',
                  '--by', 'A maintainer'])
            main(['--root', str(a), 'approve', 'alpha', '--update', '--yes',
                  '--note', 'Apply the annotation', '--reviewer', 'Test Maintainer'])
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            imported = json.loads((b / 'knowledge/alpha.json').read_text())
            self.assertEqual(imported['annotations'], [])
            self.assertEqual(len(imported['readings']), 1)
            self.assertEqual(imported['readings'][0]['node'], 'node-a')
            self.assertEqual(imported['readings'][0]['body'], 'Node A reading')

    def test_export_carries_local_annotations_but_not_readings(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            main(['--root', str(b), 'approve', 'alpha', '--yes', '--reviewer', 'Test Maintainer'])
            main(['--root', str(b), 'annotate', 'alpha', '--body', 'Node B reading'])
            main(['--root', str(b), 'approve', 'alpha', '--update', '--yes',
                  '--reviewer', 'Test Maintainer'])
            from_b = pathlib.Path(d) / 'bundle-b'
            export_bundle(b, from_b)
            rows = json.loads((from_b / 'resources.json').read_text())
            alpha = next(row for row in rows if row['id'] == 'alpha')
            self.assertEqual([item['body'] for item in alpha['annotations']],
                             ['Node B reading'])
            self.assertNotIn('readings', alpha)

    def test_reconcile_on_a_pending_record_is_direct(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_node(pathlib.Path(d) / 'a', 'node-a',
                             [record(id='alpha', title='Alpha')])
            self.assertEqual(main(['--root', str(root), 'reconcile', 'alpha', 'open',
                                   '--note', 'Readings differ on emphasis']), 0)
            saved = json.loads((root / 'knowledge/alpha.json').read_text())
            self.assertEqual(saved['reconciliation']['status'], 'open')

    def test_reconcile_on_an_approved_record_is_staged(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_node(pathlib.Path(d) / 'a', 'node-a',
                             [record(id='alpha', title='Alpha', review_status='approved')])
            self.assertEqual(main(['--root', str(root), 'reconcile', 'alpha', 'converged',
                                   '--note', 'Agreed on the same reading']), 0)
            self.assertNotIn('reconciliation',
                             json.loads((root / 'knowledge/alpha.json').read_text()))
            update = json.loads((root / 'knowledge/updates/alpha.json').read_text())
            self.assertEqual(update['set_fields']['reconciliation']['status'], 'converged')

    def test_readings_and_reconciliation_render(self):
        with tempfile.TemporaryDirectory() as d:
            rich = record(id='alpha', title='Alpha', review_status='approved')
            rich['readings'] = [{'id': 'a1', 'node': 'node-a', 'body': 'A different reading',
                                 'at': '2026-11-30', 'imported_at': '2026-11-30'}]
            rich['reconciliation'] = {'status': 'open', 'note': 'Comparing the two'}
            root = make_node(pathlib.Path(d) / 'b', 'node-b', [rich])
            build(root)
            html = (root / 'site/records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('Readings from other nodes', html)
            self.assertIn('A different reading', html)
            self.assertIn('Reconciliation', html)
            self.assertIn('Status: open', html)


class TestDisagreementsPage(unittest.TestCase):
    def test_page_lists_open_differences_and_contextual_links(self):
        with tempfile.TemporaryDirectory() as d:
            open_record = record(id='open-one', title='Open difference',
                                 review_status='approved')
            open_record['reconciliation'] = {'status': 'open', 'note': 'A and B differ'}
            contextual = record(id='context-one', title='Contextual difference',
                                review_status='approved',
                                relationship='contextual-difference')
            plain = record(id='plain-one', title='Plain record', review_status='approved')
            root = make_node(pathlib.Path(d) / 'a', 'node-a',
                             [open_record, contextual, plain])
            build(root)
            page = (root / 'site/disagreements.html').read_text(encoding='utf-8')
            self.assertIn('Open difference', page)
            self.assertIn('A and B differ', page)
            self.assertIn('Contextual difference', page)
            self.assertIn('contextual-difference', page)
            self.assertNotIn('Plain record', page)


class TestAnnotations(unittest.TestCase):
    def test_annotation_on_imported_record_is_local_and_rendered(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(pathlib.Path(d) / 'a', 'node-a', sample_records())
            b = make_node(pathlib.Path(d) / 'b', 'node-b', [])
            bundle = pathlib.Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            self.assertEqual(main(['--root', str(b), 'annotate', 'alpha',
                                   '--body', 'Relevant here because of X.',
                                   '--by', 'Node B maintainer']), 0)
            saved = json.loads((b / 'knowledge/alpha.json').read_text())
            self.assertEqual(saved['annotations'][0]['by'], 'Node B maintainer')
            main(['--root', str(b), 'approve', 'alpha', '--yes', '--reviewer', 'Test Maintainer'])
            build(b)
            html = (b / 'site/records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('Local annotations', html)
            self.assertIn('Relevant here because of X.', html)

    def test_annotation_on_approved_record_is_staged(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_node(pathlib.Path(d) / 'a', 'node-a',
                             [record(id='alpha', title='Alpha', review_status='approved')])
            self.assertEqual(main(['--root', str(root), 'annotate', 'alpha',
                                   '--body', 'A local reading.']), 0)
            self.assertNotIn('annotations', json.loads(
                (root / 'knowledge/alpha.json').read_text()))
            update = json.loads((root / 'knowledge/updates/alpha.json').read_text())
            self.assertEqual(update['set_fields']['annotations'][0]['body'],
                             'A local reading.')


if __name__ == '__main__':
    unittest.main()
