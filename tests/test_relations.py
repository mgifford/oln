import json, tempfile, unittest

from core.build import build
from core.graph import build_graph
from core.relations import RELATION_TYPES, relation_errors, render
from core.validate import validate_record, validate_tree
from tests.support import node, record


def evidence(claim, stance='supports'):
    return {'url': 'https://example.org/evidence', 'type': 'primary-documentation',
            'stance': stance, 'claim': claim, 'summary': 'S.', 'limitations': 'L.',
            'visibility': 'public', 'review_status': 'approved'}


def software(**overrides):
    base = record(id='product', title='A product', review_status='approved',
                  claims=[{'id': 'tested', 'text': 'The product was assessed.'},
                          {'id': 'guess', 'text': 'It might fit.'}],
                  evidence=[evidence('tested'), evidence('guess', 'informs')],
                  relations=[{'type': 'tested-against', 'target': 'spec',
                              'status': 'documented', 'claim': 'tested', 'version': '1.1',
                              'observed': '2026-12-04'},
                             {'type': 'aligns-with',
                              'target_url': 'https://standards.example.org/thing',
                              'target_label': 'A standard', 'status': 'proposed',
                              'drafted_by': 'model'}])
    base.update(overrides)
    return base


class RelationValidationTests(unittest.TestCase):
    def test_valid_relations_pass(self):
        self.assertEqual(relation_errors(software()), [])

    def test_documented_needs_a_claim_with_supporting_evidence(self):
        errors = relation_errors(software(relations=[
            {'type': 'implements', 'target': 'spec', 'status': 'documented'}]))
        self.assertTrue(any('names the claim' in e for e in errors))
        errors = relation_errors(software(relations=[
            {'type': 'implements', 'target': 'spec', 'status': 'documented', 'claim': 'guess'}]))
        self.assertTrue(any('no supporting evidence' in e for e in errors))
        errors = relation_errors(software(relations=[
            {'type': 'implements', 'target': 'spec', 'status': 'proposed', 'claim': 'nope'}]))
        self.assertTrue(any("'nope' is not a claim" in e for e in errors))

    def test_shape_rules(self):
        cases = [
            ({'type': 'invented', 'target': 'spec', 'status': 'proposed'}, 'type must be'),
            ({'type': 'extends', 'status': 'proposed'}, 'exactly one of'),
            ({'type': 'extends', 'target': 'spec', 'target_url': 'https://x.org/',
              'target_label': 'X', 'status': 'proposed'}, 'exactly one of'),
            ({'type': 'extends', 'target': 'product', 'status': 'proposed'}, 'itself'),
            ({'type': 'extends', 'target_url': 'ftp://x.org/', 'target_label': 'X',
              'status': 'proposed'}, 'http(s) URL'),
            ({'type': 'extends', 'target_url': 'https://x.org/', 'status': 'proposed'},
             'needs a target_label'),
            ({'type': 'extends', 'target': 'spec', 'status': 'likely'}, 'status must be'),
            ({'type': 'extends', 'target': 'spec', 'status': 'proposed', 'observed': 'today'},
             'ISO date'),
            ({'type': 'extends', 'target': 'spec', 'status': 'proposed', 'drafted_by': 'bot'},
             'drafted_by'),
        ]
        for item, expected in cases:
            errors = relation_errors(software(relations=[item]))
            self.assertTrue(any(expected in e for e in errors), (item, errors))
        repeated = [{'type': 'extends', 'target': 'spec', 'status': 'proposed'}] * 2
        self.assertTrue(any('repeats' in e for e in relation_errors(software(relations=repeated))))
        self.assertEqual(relation_errors(software(relations=[])),
                         ['relations must be a non-empty list'])

    def test_record_validation_includes_relations(self):
        errors, _warnings = validate_record(software(relations=[{'type': 'x'}]))
        self.assertTrue(any('relations item 1' in e for e in errors))

    def test_unknown_target_record_is_an_error_in_the_tree(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [software()])
            errors, _warnings = validate_tree(root)
            self.assertTrue(any("relation to unknown record 'spec'" in e for e in errors))
            root = node(d, [software(), record(id='spec', title='Spec')])
            errors, _warnings = validate_tree(root)
            self.assertFalse(any('relation to unknown' in e for e in errors))


def mapped(**overrides):
    item = {'subject_url': 'https://products.example.org/thing/v41', 'subject_label': 'Thing v41',
            'type': 'tested-against', 'target_url': 'https://specs.example.org/registries/23q4',
            'target_label': 'Registries 23Q4', 'status': 'documented', 'claim': 'tested'}
    item.update(overrides)
    return software(id='map', relations=[item])


class RelationSubjectTests(unittest.TestCase):
    def test_a_named_subject_validates(self):
        self.assertEqual(relation_errors(mapped()), [])
        cases = [
            ({'subject_url': 'ftp://x.org/'}, 'subject_url must be an http(s) URL'),
            ({'subject_label': None}, 'needs a subject_label'),
            ({'subject_url': 'https://specs.example.org/registries/23q4'}, 'cannot relate to itself'),
        ]
        for overrides, expected in cases:
            item = mapped(**overrides)
            if overrides.get('subject_label', '') is None:
                del item['relations'][0]['subject_label']
            errors = relation_errors(item)
            self.assertTrue(any(expected in e for e in errors), (overrides, errors))
        label_only = software(relations=[{'type': 'extends', 'target': 'spec',
                                          'status': 'proposed', 'subject_label': 'X'}])
        self.assertTrue(any('subject_url must be' in e for e in relation_errors(label_only)))

    def test_same_link_from_two_subjects_is_not_a_repeat(self):
        record = mapped()
        second = dict(record['relations'][0], subject_url='https://products.example.org/other',
                      subject_label='Other')
        record['relations'].append(second)
        self.assertEqual(relation_errors(record), [])
        record['relations'].append(dict(second))
        self.assertTrue(any('repeats' in e for e in relation_errors(record)))

    def test_render_names_the_subject(self):
        html = render(mapped())
        self.assertIn('<a href="https://products.example.org/thing/v41">Thing v41</a> tested '
                      'against <a href="https://specs.example.org/registries/23q4">'
                      'Registries 23Q4</a>', html)

    def test_graph_edge_starts_at_the_subject(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [mapped(review_status='approved')])
            graph = build_graph(root)
            by_label = {n.get('label'): n for n in graph['nodes']}
            subject = by_label['Thing v41']['id']
            target = by_label['Registries 23Q4']['id']
            record = next(n['id'] for n in graph['nodes'] if n['type'] == 'record')
            edges = {(e['source'], e['target'], e['type'], e['origin']) for e in graph['edges']}
            self.assertIn((subject, target, 'tested-against', 'documented'), edges)
            # The holding record cites the subject, so the edge can be traced to its record.
            self.assertTrue(any(s == record and t == subject and ty == 'cites'
                                for s, t, ty, _origin in edges))
            self.assertFalse(any(e['source'] == record and e['type'] == 'tested-against'
                                 for e in graph['edges']))


class RelationOutputTests(unittest.TestCase):
    def test_graph_edges_carry_status_as_origin(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [software(), record(id='spec', title='Spec',
                                               review_status='approved')])
            graph = build_graph(root)
            typed = [e for e in graph['edges'] if e['type'] in RELATION_TYPES]
            kinds = {(e['type'], e['origin']) for e in typed}
            self.assertIn(('tested-against', 'documented'), kinds)
            self.assertIn(('aligns-with', 'proposed'), kinds)
            source = next(e for e in typed if e['type'] == 'aligns-with')['target']
            node_by_id = {n['id']: n for n in graph['nodes']}
            self.assertEqual(node_by_id[source]['type'], 'source')
            self.assertEqual(node_by_id[source]['label'], 'A standard')
            # A pair joined by a relation is not offered again as a suggestion.
            pairs = {frozenset((s['source'], s['target'])) for s in graph['suggestions']}
            self.assertNotIn(frozenset((typed[0]['source'], typed[0]['target'])), pairs)

    def test_pending_target_is_dropped_with_a_warning(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [software(), record(id='spec', title='Spec')])
            graph = build_graph(root)
            warnings = graph['manifest']['warnings']
            self.assertTrue(any('relation target' in w and 'not in the public export' in w
                                for w in warnings))
            # The public graph manifest must not leak an unpublished record id.
            self.assertFalse(any("'spec'" in w for w in warnings))

    def test_render_groups_by_status_and_labels_proposals(self):
        html = render(software(), '', str, {'spec': 'The specification'})
        self.assertIn('Relations: documented', html)
        self.assertIn('Relations: proposed, not a finding', html)
        self.assertIn('Tested against <a href="index.html#spec">The specification</a>', html)
        self.assertIn('1.1; observed 2026-12-04', html)
        self.assertIn('drafted by a model', html)
        self.assertLess(html.index('documented'), html.index('proposed'))
        self.assertEqual(render(record()), '')

    def test_relations_are_exported_and_rendered(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [software(), record(id='spec', title='Spec',
                                               review_status='approved')])
            site = build(root)
            exported = json.loads((site / 'resources.json').read_text())
            items = exported['records'] if isinstance(exported, dict) else exported
            product = next(r for r in items if r['id'] == 'product')
            self.assertEqual(product['relations'][0]['type'], 'tested-against')
            self.assertIn('Relations: documented',
                          (site / 'records/product/index.html').read_text())


if __name__ == '__main__':
    unittest.main()
