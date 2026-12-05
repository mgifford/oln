import json, pathlib, tempfile, unittest

from core.graph import build_graph, find_paths, rank_paths, score_path, DEFAULT_RANKING
from tests.support import node, record


def rec(**kwargs):
    """A record fixture with no sources unless the test supplies them."""
    kwargs.setdefault('sources', [])
    return record(**kwargs)


def build(records, topics=None):
    with tempfile.TemporaryDirectory() as d:
        root = node(d, records)
        if topics is not None:
            (pathlib.Path(d) / 'config/topics.json').write_text(
                json.dumps(topics), encoding='utf-8')
        return build_graph(root)


def rid(short):
    return f'oln:test-node:record:{short}'


def records_for(graph, path):
    return [item.rsplit(':', 1)[-1] for item in path['records']]


class TestGrouping(unittest.TestCase):
    def test_reciprocal_references_are_one_sequence(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved', related=['a']),
        ])
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=2, mode='records')
        self.assertEqual(len(paths), 1)
        self.assertEqual(records_for(graph, paths[0]), ['a', 'b'])
        # Both directions of the same edge are preserved as variants of the one sequence.
        self.assertEqual(paths[0]['merged'], 2)
        self.assertEqual(paths[0]['edge_variants'], 2)

    def test_parallel_edges_stay_separate_in_edge_mode(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['b'],
                   relations=[{'type': 'implements', 'status': 'documented', 'target': 'b'}]),
            rec(id='b', title='B', review_status='approved'),
        ])
        merged = rank_paths(graph, rid('a'), rid('b'), max_hops=1, mode='records')
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]['edge_variants'], 2)
        split = rank_paths(graph, rid('a'), rid('b'), max_hops=1, mode='edges')
        self.assertEqual(len(split), 2)
        self.assertEqual(len(find_paths(graph, rid('a'), rid('b'), max_hops=1, limit=5)), 2)

    def test_all_mode_keeps_every_raw_path(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved', related=['a']),
        ])
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=2, mode='all')
        self.assertEqual(len(paths), 2)
        self.assertTrue(all(path['merged'] == 1 for path in paths))

    def test_unknown_mode_is_rejected(self):
        graph = build([rec(id='a', title='A', review_status='approved')])
        with self.assertRaises(ValueError):
            rank_paths(graph, rid('a'), rid('a'), mode='shortest')


class TestCycles(unittest.TestCase):
    def test_cycle_is_traversed_once_without_repeating_nodes(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved', related=['c']),
            rec(id='c', title='C', review_status='approved', related=['a']),
        ])
        paths = rank_paths(graph, rid('a'), rid('c'), max_hops=4, mode='records', limit=5)
        self.assertTrue(paths)
        for path in paths:
            names = records_for(graph, path)
            self.assertEqual(len(names), len(set(names)), 'a simple path cannot repeat a node')
            self.assertLessEqual(len(names) - 1, 4)

    def test_shared_node_routes_are_both_retained(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['x']),
            rec(id='x', title='X', review_status='approved', related=['b', 'y']),
            rec(id='y', title='Y', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved'),
        ])
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=3, mode='records', limit=5)
        sequences = [records_for(graph, path) for path in paths]
        self.assertIn(['a', 'x', 'b'], sequences)
        self.assertIn(['a', 'x', 'y', 'b'], sequences)


class TestRanking(unittest.TestCase):
    def test_documented_relation_outranks_a_plain_reference(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['c'],
                   relations=[{'type': 'implements', 'status': 'documented', 'target': 'd'}]),
            rec(id='c', title='C', review_status='approved', related=['b']),
            rec(id='d', title='D', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved'),
        ])
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=2, mode='records')
        self.assertEqual(records_for(graph, paths[0]), ['a', 'd', 'b'])
        self.assertIn('documented relation (implements)', paths[0]['reasons'])

    def test_direct_reference_outranks_two_hops_through_a_hub(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['b', 'x']),
            rec(id='x', title='X', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved'),
        ])
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=2, mode='records')
        self.assertEqual(records_for(graph, paths[0]), ['a', 'b'])

    def test_generic_topic_is_kept_but_ranked_below_a_typed_link(self):
        topics = {'topics': [{'id': 'testing', 'label': 'Testing', 'generic': True},
                             {'id': 'health', 'label': 'Health'}]}
        graph = build([
            rec(id='a', title='A', review_status='approved', topics=['testing'],
                   related=['c']),
            rec(id='b', title='B', review_status='approved', topics=['testing']),
            rec(id='c', title='C', review_status='approved', topics=['testing'],
                related=['b']),
        ], topics=topics)
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=3, mode='records', limit=5)
        sequences = [records_for(graph, path) for path in paths]
        # The route through the broad topic stays in the graph; it is not deleted.
        self.assertIn(['a', 'testing', 'b'], sequences)
        via_c = [path for path in paths if records_for(graph, path) == ['a', 'c', 'b']]
        via_topic = [path for path in paths if records_for(graph, path) == ['a', 'testing', 'b']]
        self.assertTrue(via_topic and via_c)
        self.assertLess(via_topic[0]['score'], via_c[0]['score'])

    def test_broad_topic_is_named_in_the_explanation(self):
        topics = {'topics': [{'id': 'testing', 'label': 'Testing', 'generic': True}]}
        graph = build([
            rec(id='a', title='A', review_status='approved', topics=['testing']),
            rec(id='b', title='B', review_status='approved', topics=['testing']),
        ], topics=topics)
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=2, mode='records')
        self.assertTrue(any('broad topic' in reason for reason in paths[0]['reasons']))

    def test_alternative_mode_prefers_a_route_without_the_shared_node(self):
        graph = build([
            rec(id='a', title='A', review_status='approved', related=['x', 'z']),
            rec(id='x', title='X', review_status='approved', related=['b', 'y']),
            rec(id='y', title='Y', review_status='approved', related=['b']),
            rec(id='z', title='Z', review_status='approved', related=['b']),
            rec(id='b', title='B', review_status='approved'),
        ])
        paths = rank_paths(graph, rid('a'), rid('b'), max_hops=3, mode='alternative', limit=2)
        sequences = [records_for(graph, path) for path in paths]
        self.assertEqual(sequences[0], ['a', 'x', 'b'])
        self.assertEqual(sequences[1], ['a', 'z', 'b'])

    def test_score_path_is_pure(self):
        graph = build([rec(id='a', title='A', review_status='approved')])
        self.assertEqual(score_path([], graph)[0], 0.0)


class TestMetrics(unittest.TestCase):
    def test_metrics_separate_explicit_and_inferred_connectivity(self):
        topics = {'topics': [{'id': 'testing', 'label': 'Testing', 'generic': True},
                             {'id': 'health', 'label': 'Health'}]}
        graph = build([
            rec(id='a', title='A', review_status='approved', topics=['health'],
                   related=['b'], claims=[{'id': 'c1', 'text': 'A claim.'}]),
            rec(id='b', title='B', review_status='approved', topics=['health']),
        ], topics=topics)
        metrics = graph['metrics']
        self.assertEqual(metrics['direct_record_relationships'], 1)
        self.assertEqual(metrics['claims_without_linked_evidence'], 1)
        self.assertEqual(metrics['cross_topic_record_relationships'], 0)
        generic = build([
            rec(id='a', title='A', review_status='approved', topics=['testing']),
            rec(id='b', title='B', review_status='approved', topics=['testing']),
        ], topics=topics)
        self.assertEqual(generic['metrics']['broad_topic_edges'], 2)

    def test_source_specificity_counts_citing_records(self):
        graph = build([
            rec(id='a', title='A', review_status='approved',
                   sources=[{'url': 'https://example.org/shared'}]),
            rec(id='b', title='B', review_status='approved',
                   sources=[{'url': 'https://example.org/shared'}]),
            rec(id='c', title='C', review_status='approved',
                   sources=[{'url': 'https://example.org/only-one'}]),
        ])
        specificity = graph['metrics']['source_specificity']
        self.assertEqual(specificity.get('shared-two-or-three'), 1)
        self.assertEqual(specificity.get('single-record'), 1)


if __name__ == '__main__':
    unittest.main()
