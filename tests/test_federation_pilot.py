import hashlib, json, tempfile, unittest
from pathlib import Path

from core import mcp_server
from core.build import build
from core.cli import main
from core.federation import export_bundle, import_bundle, read_bundle
from core.model import ROOT
from tests.support import node, record
from tests.test_federation import make_node, sample_records


def rewrite_bundle_resources(bundle, rows, manifest_patch=None):
    """Rewrite resources.json and its manifest hash for a forged-bundle test."""
    bundle = Path(bundle)
    payload = json.dumps(rows, indent=2, ensure_ascii=False, sort_keys=True).encode('utf-8')
    (bundle / 'resources.json').write_bytes(payload + b'\n')
    manifest = json.loads((bundle / 'federation.json').read_text(encoding='utf-8'))
    manifest['resources_sha256'] = hashlib.sha256(payload).hexdigest()
    manifest['record_count'] = len(rows)
    manifest.update(manifest_patch or {})
    (bundle / 'federation.json').write_text(json.dumps(manifest), encoding='utf-8')
    return manifest


class TestFederatedMetadata(unittest.TestCase):
    def test_public_context_permissions_and_origin_review_state_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            alpha, beta = sample_records()
            alpha['sources'][0]['revision'] = 'v1'
            alpha.update({
                'needs_review': True, 'learning': ['domain', 'ai'],
                'ai_processing': 'deny', 'redistribution': 'unknown',
                'licence': 'CC-BY-4.0', 'context': 'Synthetic context.',
                'assisted_by': [{'tool': 'Synthetic agent', 'role': 'drafted the record'}],
                'relations': [{'type': 'aligns-with', 'status': 'proposed',
                               'target': 'beta', 'note': 'Synthetic relation.'}],
                'research_round': {'name': 'Synthetic round', 'scope': 'A synthetic scope.',
                                   'status': 'open'},
            })
            a = make_node(Path(d) / 'a', 'node-a', [alpha, beta])
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(b, bundle)
            self.assertEqual(sorted(report['imported']), ['alpha', 'beta'])
            imported = json.loads((b / 'knowledge/alpha.json').read_text(encoding='utf-8'))
            self.assertEqual(imported['origin']['node'], 'node-a')
            self.assertEqual(imported['origin']['record'], 'alpha')
            self.assertEqual(imported['origin']['review_status'], 'approved')
            self.assertTrue(imported['origin']['needs_review'])
            self.assertEqual(imported['origin']['verification'], 'partially-verified')
            for field in ('learning', 'ai_processing', 'redistribution', 'licence',
                          'assisted_by', 'relations', 'research_round', 'verification'):
                self.assertEqual(imported[field], alpha[field], field)
            self.assertEqual(imported['sources'][0]['revision'], alpha['sources'][0]
                             .get('revision'))
            self.assertEqual(imported['evidence'][0]['type'], 'standard')

            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--yes',
                                   '--reviewer', 'B Reviewer']), 0)
            site = build(b)
            page = (site / 'records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('Imported from', page)
            self.assertIn('at revision ' + imported['origin']['revision'], page)
            self.assertIn('listed without a full human review', page)
            self.assertIn('Origin record:', page)
            self.assertIn('AI processing: deny', page)
            self.assertIn('Redistribution: unknown', page)
            markdown = (site / 'records/alpha/index.md').read_text(encoding='utf-8')
            self.assertIn('Imported from node-a', markdown)
            self.assertIn('Origin review: approved, listed without a full human review', markdown)
            self.assertIn('Learning views: domain, ai', markdown)
            index = json.loads((site / 'records/index.json').read_text(encoding='utf-8'))
            entry = next(item for item in index['records'] if item['id'] == 'alpha')
            self.assertEqual(entry['origin']['node'], 'node-a')
            self.assertEqual(entry['learning_kinds'], ['domain', 'ai'])
            resources = json.loads((site / 'resources.json').read_text(encoding='utf-8'))
            exported = next(item for item in resources if item['id'] == 'alpha')
            self.assertEqual(exported['ai_processing'], 'deny')
            self.assertEqual(exported['origin']['revision'], imported['origin']['revision'])
            result = mcp_server._call(b, 'search_records', {'query': 'Alpha'})
            item = json.loads(result['content'][0]['text'])[0]
            self.assertEqual(item['origin']['node'], 'node-a')
            self.assertEqual(item['ai_processing'], 'deny')
            self.assertIn('record.origin && record.origin.node',
                          (site / 'search.html').read_text(encoding='utf-8'))

    def test_private_team_pending_and_rejected_records_never_export(self):
        with tempfile.TemporaryDirectory() as d:
            root = make_node(Path(d) / 'a', 'node-a', [
                record(id='public', title='Public', review_status='approved'),
                record(id='listed', title='Listed', review_status='approved',
                       needs_review=True),
                record(id='team', title='Team', review_status='approved', visibility='team'),
                record(id='private', title='Private', review_status='approved',
                       visibility='private'),
                record(id='pending', title='Pending', review_status='pending'),
                record(id='rejected', title='Rejected', review_status='rejected'),
            ])
            bundle = Path(d) / 'bundle'
            manifest = export_bundle(root, bundle)
            rows = json.loads((bundle / 'resources.json').read_text(encoding='utf-8'))
            self.assertEqual(sorted(row['id'] for row in rows), ['listed', 'public'])
            self.assertEqual(manifest['record_count'], 2)
            self.assertEqual(manifest['sharing']['scopes'], ['public'])
            self.assertNotIn('Team', (bundle / 'resources.json').read_text(encoding='utf-8'))

    def test_a_forged_bundle_cannot_import_a_non_public_record(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(Path(d) / 'a', 'node-a', sample_records())
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            rows = json.loads((bundle / 'resources.json').read_text(encoding='utf-8'))
            hidden = dict(rows[0])
            hidden['id'] = 'hidden'
            hidden['visibility'] = 'team'
            rows.append(hidden)
            rewrite_bundle_resources(bundle, rows)
            report = import_bundle(b, bundle)
            self.assertNotIn('hidden', report['imported'])
            self.assertTrue(any(rid == 'hidden' and 'not a public record' in why
                                for rid, why in report['rejected']))

    def test_manifest_version_and_missing_files_are_clear_errors(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(Path(d) / 'a', 'node-a', sample_records())
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            manifest = json.loads((bundle / 'federation.json').read_text(encoding='utf-8'))
            manifest['schema_version'] = 99
            (bundle / 'federation.json').write_text(json.dumps(manifest), encoding='utf-8')
            _m, _records, errors = read_bundle(bundle)
            self.assertTrue(any('unsupported manifest version' in error for error in errors))
            empty = Path(d) / 'empty'
            empty.mkdir()
            _m, _records, errors = read_bundle(empty)
            self.assertTrue(any('does not contain' in error for error in errors))


class TestFederatedWorkflow(unittest.TestCase):
    def test_changed_peer_revision_is_reported_and_proposed_without_overwriting(self):
        with tempfile.TemporaryDirectory() as d:
            alpha = sample_records()[0]
            a = make_node(Path(d) / 'a', 'node-a', [alpha])
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--yes',
                                   '--reviewer', 'B Reviewer']), 0)
            before = json.loads((b / 'knowledge/alpha.json').read_text(encoding='utf-8'))
            local_revision = before['origin']['revision']
            changed = dict(alpha)
            changed['title'] = 'Alpha changed at the origin'
            changed['updated_at'] = '2026-12-25'
            (a / 'knowledge/alpha.json').write_text(json.dumps(changed), encoding='utf-8')
            bundle2 = Path(d) / 'bundle2'
            export_bundle(a, bundle2)
            report = import_bundle(b, bundle2)
            self.assertEqual(report['imported'], [])
            self.assertEqual(len(report['changed']), 1)
            change = report['changed'][0]
            self.assertEqual(change['id'], 'alpha')
            self.assertEqual(change['node'], 'node-a')
            self.assertEqual(change['local_revision'], local_revision)
            self.assertNotEqual(change['peer_revision'], local_revision)
            after = json.loads((b / 'knowledge/alpha.json').read_text(encoding='utf-8'))
            self.assertEqual(after['title'], 'Alpha')
            self.assertEqual(after['origin']['revision'], local_revision)
            self.assertNotIn('available_revision', after['origin'])
            update = json.loads((b / 'knowledge/updates/alpha.json').read_text(
                encoding='utf-8'))
            self.assertEqual(update['status'], 'pending')
            self.assertEqual(update['set_fields']['origin']['available_revision'],
                             change['peer_revision'])
            self.assertNotIn('Alpha changed at the origin',
                             (b / 'knowledge/alpha.json').read_text(encoding='utf-8'))
            self.assertIn('Changed peer revisions: 1', __import__(
                'core.federation', fromlist=['report_text']).report_text(report))
            from core import updates
            _summary, apply_errors = updates.apply_update(
                b, 'alpha', reviewer='B Reviewer', note='Recorded the available revision.')
            self.assertEqual(apply_errors, [])
            site = build(b)
            page = (site / 'records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('Remote revision', page)
            self.assertIn('needs review', page)
            self.assertIn('Alpha', page)
            self.assertNotIn('Alpha changed at the origin', page)

    def test_conflicting_annotations_stay_local_readings_and_an_open_difference(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(Path(d) / 'a', 'node-a', sample_records())
            self.assertEqual(main(['--root', str(a), 'annotate', 'alpha',
                                   '--body', 'A reads this as a deployment claim.',
                                   '--by', 'A reviewer']), 0)
            self.assertEqual(main(['--root', str(a), 'approve', 'alpha', '--update',
                                   '--yes', '--reviewer', 'A reviewer']), 0)
            a_before = (a / 'knowledge/alpha.json').read_bytes()
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--yes',
                                   '--reviewer', 'B reviewer']), 0)
            self.assertEqual(main(['--root', str(b), 'annotate', 'alpha',
                                   '--body', 'B reads the same source as a proposal.',
                                   '--by', 'B reviewer']), 0)
            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--update',
                                   '--yes', '--reviewer', 'B reviewer']), 0)
            self.assertEqual(main(['--root', str(b), 'reconcile', 'alpha', 'open',
                                   '--note', 'The readings differ; open for a joint check.']), 0)
            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--update',
                                   '--yes', '--reviewer', 'B reviewer']), 0)
            build(b)
            page = (b / 'site/records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('Local annotations', page)
            self.assertIn('B reads the same source as a proposal.', page)
            self.assertIn('Readings from other nodes', page)
            self.assertIn('A reads this as a deployment claim.', page)
            self.assertIn('Status: open', page)
            self.assertEqual((a / 'knowledge/alpha.json').read_bytes(), a_before)

    def test_a_missing_or_unavailable_bundle_never_deletes_or_approves_a_record(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(Path(d) / 'a', 'node-a', sample_records())
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            before = (b / 'knowledge/alpha.json').read_bytes()
            # An empty bundle from the same peer does not delete or approve records.
            a2 = make_node(Path(d) / 'a2', 'node-a', [])
            empty = Path(d) / 'empty-bundle'
            export_bundle(a2, empty)
            report = import_bundle(b, empty)
            self.assertEqual(report['imported'], [])
            self.assertEqual((b / 'knowledge/alpha.json').read_bytes(), before)
            missing = import_bundle(b, Path(d) / 'does-not-exist')
            self.assertTrue(missing['errors'])
            self.assertEqual((b / 'knowledge/alpha.json').read_bytes(), before)

    def test_superseded_guidance_and_old_version_survive_a_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            old = record(id='old-practice', type='practice', title='Old practice',
                         summary='Old wording.', review_status='approved')
            new = record(id='new-practice', type='practice', title='New practice',
                         summary='Replacement wording.', review_status='approved',
                         supersedes=[{'id': 'old-practice', 'at': '2026-12-25',
                                      'note': 'Updated after a new check.'}])
            a = make_node(Path(d) / 'a', 'node-a', [old, new])
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            report = import_bundle(b, bundle)
            self.assertEqual(sorted(report['imported']), ['new-practice', 'old-practice'])
            for rid in ('old-practice', 'new-practice'):
                self.assertEqual(main(['--root', str(b), 'approve', rid, '--yes',
                                       '--reviewer', 'B Reviewer']), 0)
            build(b)
            old_page = (b / 'site/records/old-practice/index.html').read_text(encoding='utf-8')
            self.assertIn('Superseded', old_page)
            self.assertIn('href="../new-practice/"', old_page)
            new_page = (b / 'site/records/new-practice/index.html').read_text(encoding='utf-8')
            self.assertIn('What changed', new_page)
            self.assertIn('href="../old-practice/"', new_page)
            self.assertIn('href="../old-practice/"', new_page)

    def test_a_reviewer_can_correct_a_local_reading_without_editing_the_origin(self):
        with tempfile.TemporaryDirectory() as d:
            a = make_node(Path(d) / 'a', 'node-a', sample_records())
            a_before = (a / 'knowledge/alpha.json').read_bytes()
            b = make_node(Path(d) / 'b', 'node-b', [])
            bundle = Path(d) / 'bundle'
            export_bundle(a, bundle)
            import_bundle(b, bundle)
            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--yes',
                                   '--reviewer', 'B Reviewer']), 0)
            self.assertEqual(main(['--root', str(b), 'annotate', 'alpha',
                                   '--body', 'The scope is narrower here.',
                                   '--by', 'B Reviewer']), 0)
            self.assertEqual(main(['--root', str(b), 'approve', 'alpha', '--update',
                                   '--yes', '--reviewer', 'B Reviewer']), 0)
            build(b)
            page = (b / 'site/records/alpha/index.html').read_text(encoding='utf-8')
            self.assertIn('The scope is narrower here.', page)
            self.assertEqual((a / 'knowledge/alpha.json').read_bytes(), a_before)


class TestCommunityOnboardingDocs(unittest.TestCase):
    def test_guide_declares_scope_review_and_limits_without_claiming_adoption(self):
        guide = ' '.join((ROOT / 'docs/COMMUNITY-NODES.md').read_text(
            encoding='utf-8').split())
        for phrase in ('early working prototype', 'no central hub', 'Accepted record types',
                       'Audience', 'AI processing', 'Review', 'Correction',
                       'high-impact', 'qualified', 'independent human review',
                       'pilot', 'no commitment', 'not a real invitation or an endorsement',
                       'No invitation'):
            self.assertIn(phrase.lower(), guide.lower())
        self.assertIn('examples/minimal-community-node/README.md', guide)
        self.assertIn('examples/proposal-template.md', guide)
        self.assertIn('federate-export', guide)
        self.assertIn('federate-import', guide)

    def test_minimal_node_and_proposal_template_are_synthetic_and_reviewable(self):
        minimal = (ROOT / 'examples/minimal-community-node/README.md').read_text(
            encoding='utf-8')
        self.assertIn('synthetic', minimal.lower())
        self.assertIn('not a real community', minimal.lower())
        self.assertIn('independent', minimal.lower())
        proposal = (ROOT / 'examples/proposal-template.md').read_text(encoding='utf-8')
        for phrase in ('Problem or question', 'Proposal and rationale',
                       'Alternative interpretations and disagreement',
                       'Reviewers and conflicts', 'Decision and conditions',
                       'Published revision and next review'):
            self.assertIn(phrase, proposal)


if __name__ == '__main__':
    unittest.main()
