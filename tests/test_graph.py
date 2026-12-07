import contextlib, io, json, pathlib, tempfile, unittest

from core.build import build
from core.cli import main
from core.graph import build_graph, shortest_path
from core.model import source_id
from core.relations import RELATION_TYPES
from tests.support import node, record


def by_id(graph):
    return {item['id']: item for item in graph['nodes']}


def edge_set(graph):
    return {(item['source'], item['target'], item['type']) for item in graph['edges']}


class TestStructure(unittest.TestCase):
    def test_identities_and_structural_edges(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='one', title='One', review_status='approved',
                topics=['Accessibility', 'html'],
                sources=[{'url': 'https://Example.org/a/#x', 'title': 'A source'}],
                claims=[{'id': 'c1', 'text': 'A claim.'}],
                evidence=[{'url': 'https://example.org/evidence', 'type': 'research',
                           'stance': 'supports', 'summary': 'Supports it.',
                           'limitations': 'One study.', 'claim': 'c1',
                           'visibility': 'public', 'review_status': 'approved'}],
                related=['two'])])
            (root / 'knowledge/two.json').write_text(json.dumps(record(
                id='two', title='Two', review_status='approved')))
            graph = build_graph(root)
            nodes = by_id(graph)
            sid = source_id('https://Example.org/a/#x')
            self.assertIn('oln:test-node:record:one', nodes)
            self.assertIn(f'oln:test-node:source:{sid}', nodes)
            self.assertIn('oln:test-node:claim:one:c1', nodes)
            self.assertIn('oln:test-node:topic:accessibility', nodes)
            self.assertEqual(nodes['oln:test-node:topic:html']['label'], 'html')
            edges = edge_set(graph)
            self.assertIn(('oln:test-node:record:one',
                           f'oln:test-node:source:{sid}', 'cites'), edges)
            self.assertIn(('oln:test-node:record:one',
                           'oln:test-node:claim:one:c1', 'asserts'), edges)
            self.assertIn((f'oln:test-node:source:{source_id("https://example.org/evidence")}',
                           'oln:test-node:claim:one:c1', 'evidence-supports'), edges)
            self.assertIn(('oln:test-node:record:one',
                           'oln:test-node:record:two', 'references'), edges)

    def test_same_input_same_graph(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='one', review_status='approved', topics=['accessibility'],
                sources=[{'url': 'https://example.org/a', 'title': 'A'}])])
            self.assertEqual(build_graph(root), build_graph(root))

    def test_build_writes_the_graph(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved',
                                   sources=[{'url': 'https://example.org/a'}])])
            site = build(root)
            self.assertTrue((site / 'graph/manifest.json').is_file())
            self.assertTrue((site / 'graph/nodes.json').is_file())
            manifest = json.loads((site / 'federation.json').read_text())
            self.assertEqual(manifest['graph'], 'graph/manifest.json')

    def test_manifest_describes_every_edge_type(self):
        def evidence(stance):
            return {'url': f'https://example.org/{stance}', 'type': 'research',
                    'stance': stance, 'summary': 'S.', 'limitations': 'L.', 'claim': 'c1',
                    'visibility': 'public', 'review_status': 'approved'}

        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='q', type='question', title='Q?', review_status='approved'),
                record(id='old', title='Old', review_status='approved'),
                record(id='exp', type='experiment', title='Exp', review_status='approved',
                       question='q', topics=['testing'], related=['old'],
                       supersedes=[{'id': 'old', 'note': 'Replaced.'}],
                       claims=[{'id': 'c1', 'text': 'A claim.'}],
                       evidence=[evidence('supports'), evidence('challenges'),
                                 evidence('informs')],
                       relations=[{'type': kind, 'target': 'old', 'status': 'proposed'}
                                  for kind in RELATION_TYPES]),
            ])
            graph = build_graph(root)
            emitted = {item['type'] for item in graph['edges']}
            described = graph['manifest']['edge_types']
            self.assertEqual(emitted, set(described))
            for spec in described.values():
                self.assertEqual(set(spec), {'from', 'to', 'field', 'description'})
            site = build(root)
            written = json.loads((site / 'graph/manifest.json').read_text())
            self.assertEqual(written['edge_types'], described)

    def test_pending_and_private_records_are_absent(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='public', review_status='approved', title='PUBLIC'),
                record(id='pending', title='PENDINGMARKER'),
                record(id='private', title='PRIVATEMARKER', visibility='private',
                       review_status='approved'),
            ])
            text = json.dumps(build_graph(root))
            self.assertIn('PUBLIC', text)
            self.assertNotIn('PENDINGMARKER', text)
            self.assertNotIn('PRIVATEMARKER', text)
            self.assertNotIn('oln:test-node:record:pending', text)
            self.assertNotIn('oln:test-node:record:private', text)


class TestSuggestions(unittest.TestCase):
    def test_only_uncommon_features_are_suggested(self):
        with tempfile.TemporaryDirectory() as d:
            records = [record(id=f'r{i}', title=f'R{i}', review_status='approved',
                              topics=['accessibility']) for i in range(10)]
            records[0]['sources'] = [{'url': 'https://example.org/rare', 'title': 'Rare'}]
            records[1]['sources'] = [{'url': 'https://example.org/rare/', 'title': 'Rare'}]
            records[2]['related'] = ['r3']
            root = node(d, records)
            graph = build_graph(root)
            pairs = {frozenset((s['source'], s['target'])) for s in graph['suggestions']}
            self.assertIn(frozenset(('oln:test-node:record:r0',
                                     'oln:test-node:record:r1')), pairs)
            self.assertNotIn(frozenset(('oln:test-node:record:r2',
                                        'oln:test-node:record:r3')), pairs)
            broad_only = frozenset(('oln:test-node:record:r4',
                                    'oln:test-node:record:r5'))
            self.assertNotIn(broad_only, pairs)
            suggestion = next(s for s in graph['suggestions']
                              if frozenset((s['source'], s['target'])) ==
                              frozenset(('oln:test-node:record:r0',
                                         'oln:test-node:record:r1')))
            self.assertEqual(suggestion['status'], 'suggested')
            self.assertIn('rare', ' '.join(r['label'].lower()
                                           for r in suggestion['reasons']))


    def test_generic_topic_alone_is_not_suggested(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', topics=['html'],
                       sources=[{'url': 'https://example.org/a'}]),
                record(id='b', title='B', review_status='approved', topics=['html'],
                       sources=[{'url': 'https://example.org/b'}]),
            ])
            (root / 'config/topics.json').write_text(json.dumps({'topics': [
                {'id': 'html', 'label': 'HTML', 'generic': True}]}), encoding='utf-8')
            self.assertEqual(build_graph(root)['suggestions'], [])

    def test_generic_topic_with_a_shared_source_is_suggested(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', topics=['html'],
                       sources=[{'url': 'https://example.org/shared', 'title': 'Shared paper'}]),
                record(id='b', title='B', review_status='approved', topics=['html'],
                       sources=[{'url': 'https://example.org/shared', 'title': 'Shared paper'}]),
            ])
            (root / 'config/topics.json').write_text(json.dumps({'topics': [
                {'id': 'html', 'label': 'HTML', 'generic': True}]}), encoding='utf-8')
            suggestions = build_graph(root)['suggestions']
            self.assertEqual(len(suggestions), 1)
            self.assertIn('Shared paper', suggestions[0]['explanation'])
            self.assertNotIn('HTML', suggestions[0]['explanation'])

    def test_narrow_topic_alone_is_still_suggested(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', topics=['drupal'],
                       sources=[{'url': 'https://example.org/a'}]),
                record(id='b', title='B', review_status='approved', topics=['drupal'],
                       sources=[{'url': 'https://example.org/b'}]),
            ])
            (root / 'config/topics.json').write_text(json.dumps({'topics': [
                {'id': 'drupal', 'label': 'Drupal'}]}), encoding='utf-8')
            suggestions = build_graph(root)['suggestions']
            self.assertEqual(len(suggestions), 1)
            self.assertIn('Drupal', suggestions[0]['explanation'])


class TestPath(unittest.TestCase):
    def test_bounded_path_and_reverse_direction(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', review_status='approved', related=['b']),
                record(id='b', review_status='approved', related=['c']),
                record(id='c', review_status='approved'),
            ])
            graph = build_graph(root)
            path = shortest_path(graph, 'oln:test-node:record:a',
                                 'oln:test-node:record:c', max_hops=3)
            self.assertEqual(len(path), 2)
            self.assertIsNone(shortest_path(graph, 'oln:test-node:record:a',
                                           'oln:test-node:record:c', max_hops=1))
            reverse = shortest_path(graph, 'oln:test-node:record:b',
                                    'oln:test-node:record:a', max_hops=1)
            self.assertEqual(reverse[0]['direction'], 'reverse')
            self.assertIsNone(shortest_path(graph, 'oln:test-node:record:a',
                                            'oln:test-node:record:missing'))


class TestNeighborhoods(unittest.TestCase):
    def test_backlinks_shared_sources_and_suggestions_are_separate(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', sources=[
                    {'url': 'https://example.org/rare', 'title': 'Rare source'}]),
                record(id='b', title='B', review_status='approved', sources=[
                    {'url': 'https://example.org/rare/', 'title': 'Rare source'}]),
                record(id='c', title='C', review_status='approved', related=['a']),
            ])
            site = build(root)
            html = (site / 'records/a/index.html').read_text(encoding='utf-8')
            start = html.index('id="a"')
            article = html[start:html.index('</article>', start)]
            self.assertIn('Referenced by', article)
            self.assertIn('C', article)
            self.assertIn('Shared sources', article)
            self.assertIn('Rare source', article)
            self.assertIn('Suggested connections', article)
            self.assertIn('A suggestion is not a finding', article)


class TestConnectionsPage(unittest.TestCase):
    def test_page_lists_suggestions_as_candidates(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='Alpha', review_status='approved', sources=[
                    {'url': 'https://example.org/rare', 'title': 'Rare source'}]),
                record(id='b', title='Beta', review_status='approved', sources=[
                    {'url': 'https://example.org/rare/', 'title': 'Rare source'}]),
            ])
            site = build(root)
            html = (site / 'connections.html').read_text(encoding='utf-8')
            self.assertIn('Alpha', html)
            self.assertIn('Beta', html)
            self.assertIn('Suggested, not reviewed', html)
            self.assertIn('not a finding', html)
            self.assertIn('records/a/', html)
            self.assertIn('records/b/', html)

    def test_empty_page_does_not_call_records_disconnected(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', title='One', review_status='approved')])
            site = build(root)
            html = (site / 'connections.html').read_text(encoding='utf-8')
            self.assertIn('No suggested connections', html)
            self.assertIn('not a judgement', html)


class TestGapsPage(unittest.TestCase):
    def test_page_lists_review_opportunities(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='lonely', title='Lonely', review_status='approved',
                       topics=['testing'],
                       claims=[{'id': 'c1', 'text': 'Unsupported claim.'}]),
                record(id='q', type='question', title='Question', review_status='approved',
                       question_status='open', topics=['testing']),
                record(id='e', type='experiment', title='Experiment',
                       review_status='approved', topics=['testing']),
                record(id='shared', title='Shared', review_status='approved',
                       topics=['testing']),
            ])
            site = build(root)
            html = (site / 'gaps.html').read_text(encoding='utf-8')
            self.assertIn('Knowledge gaps', html)
            self.assertIn('No record-to-record connections', html)
            self.assertIn('Lonely', html)
            self.assertIn('Unsupported claim.', html)
            self.assertIn('Questions without experiments', html)
            self.assertIn('Experiments without questions', html)
            self.assertIn('not quality judgements', html)

    def test_source_change_gaps_are_listed(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='one', title='One', review_status='approved', topics=['testing'],
                sources=[{'url': 'https://github.com/o/one'}])])
            (root / 'config/sources.json').write_text(json.dumps([
                {'id': 'repo-one', 'type': 'github-repo',
                 'url': 'https://github.com/o/one', 'enabled': True}]), encoding='utf-8')
            (root / 'reports').mkdir()
            (root / 'reports/source-state.json').write_text(json.dumps({'sources': {
                'repo-one': {'detected': 'b' * 40, 'reviewed': 'a' * 40,
                             'detected_at': '2026-12-01', 'reviewed_at': '2026-11-01',
                             'detail': 'commit 2026-12-01', 'affects': ['one']}}}),
                encoding='utf-8')
            site = build(root)
            html = (site / 'gaps.html').read_text(encoding='utf-8')
            self.assertIn('Tracked sources changed since review (1)', html)
            self.assertIn('repo-one', html)
            self.assertIn('commit 2026-12-01', html)
            self.assertIn('last reviewed 2026-11-01', html)
            self.assertIn('One', html)

    def test_records_with_no_tracked_source_are_listed(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='lonely', title='Lonely', review_status='approved', topics=['testing'])])
            (root / 'config/sources.json').write_text(json.dumps([
                {'id': 'other', 'type': 'web',
                 'url': 'https://example.org/tracked', 'enabled': True}]), encoding='utf-8')
            site = build(root)
            html = (site / 'gaps.html').read_text(encoding='utf-8')
            self.assertIn('Records with no tracked source (1 of 1)', html)
            self.assertIn('Lonely', html)

    def test_clean_graph_has_no_gaps_at_these_definitions(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', topics=['testing'],
                       related=['b'],
                       claims=[{'id': 'c1', 'text': 'Supported.'}],
                       evidence=[{'url': 'https://example.org/e', 'type': 'research',
                                  'stance': 'supports', 'summary': 'Supports.',
                                  'limitations': 'One study.', 'claim': 'c1',
                                  'visibility': 'public', 'review_status': 'approved'}]),
                record(id='b', title='B', review_status='approved', topics=['testing'],
                       related=['a']),
                record(id='q', type='question', title='Q', review_status='approved',
                       question_status='open', topics=['testing']),
                record(id='e', type='experiment', title='E', review_status='approved',
                       topics=['testing'], question='q'),
            ])
            site = build(root)
            html = (site / 'gaps.html').read_text(encoding='utf-8')
            self.assertIn('No gaps at these definitions.', html)


class TestCommands(unittest.TestCase):
    def test_build_stats_and_path(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', related=['b']),
                record(id='b', title='B', review_status='approved'),
            ])
            out = pathlib.Path(d) / 'graph'
            self.assertEqual(main(['--root', str(root), 'graph', 'build',
                                   '--out', str(out)]), 0)
            for name in ('manifest.json', 'nodes.json', 'edges.json',
                         'suggestions.json', 'metrics.json'):
                self.assertTrue((out / name).is_file(), name)
            stats = io.StringIO()
            with contextlib.redirect_stdout(stats):
                self.assertEqual(main(['--root', str(root), 'graph', 'stats']), 0)
            self.assertIn('"records": 2', stats.getvalue())
            path = io.StringIO()
            with contextlib.redirect_stdout(path):
                self.assertEqual(main(['--root', str(root), 'graph', 'path',
                                       'a', 'b', '--out', str(out)]), 0)
            self.assertIn('references', path.getvalue())


if __name__ == '__main__':
    unittest.main()
