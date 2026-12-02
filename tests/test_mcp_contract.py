"""The shared MCP contract and fixtures.

The local server (core.mcp_server) and the remote one (workers/mcp) load the same
schemas/mcp-tools.json and are tested against the same fixtures. These tests keep the
committed fixtures in step with the Python server; the TypeScript tests replay them.
"""
import json
import tempfile
import unittest
from pathlib import Path

from core import mcp_server
from core.graph import find_paths
from tests import mcp_fixtures
from tests.support import node, record

FIXTURES = mcp_fixtures.FIXTURES


class TestFixturesAreCurrent(unittest.TestCase):
    def test_committed_fixtures_match_a_fresh_generation(self):
        with tempfile.TemporaryDirectory() as directory:
            fresh = mcp_fixtures.generate(directory)
            names = ['cases.json', 'dense-graph.json'] + [
                f'site/{name}' for name in mcp_fixtures.SITE_FILES]
            for name in names:
                with self.subTest(file=name):
                    self.assertEqual(
                        (fresh / name).read_text(encoding='utf-8'),
                        (FIXTURES / name).read_text(encoding='utf-8'),
                        f'{name} is stale: run python3 -m tests.mcp_fixtures')

    def test_published_fixture_holds_no_pending_or_private_record(self):
        for name in mcp_fixtures.SITE_FILES:
            text = (FIXTURES / 'site' / name).read_text(encoding='utf-8')
            for marker in ('secret', 'private-note', 'Private approved'):
                self.assertNotIn(marker, text, name)


class TestContract(unittest.TestCase):
    def test_tools_and_resources_come_from_the_contract(self):
        contract = json.loads(mcp_server.CONTRACT_PATH.read_text(encoding='utf-8'))
        self.assertEqual(mcp_server.TOOLS, contract['tools'])
        self.assertEqual(mcp_server.RESOURCES, contract['resources'])
        names = [tool['name'] for tool in contract['tools']]
        self.assertEqual(len(names), len(set(names)))

    def test_every_tool_has_a_fixture_case(self):
        contract = json.loads(mcp_server.CONTRACT_PATH.read_text(encoding='utf-8'))
        cases = json.loads((FIXTURES / 'cases.json').read_text(encoding='utf-8'))['cases']
        called = {case['params'].get('name') for case in cases
                  if case['method'] == 'tools/call' and 'result' in case}
        self.assertEqual({tool['name'] for tool in contract['tools']} - called, set())

    def test_schema_bounds_match_the_limits(self):
        limits = mcp_server.LIMITS
        schemas = mcp_server.TOOL_SCHEMAS
        self.assertEqual(schemas['search_records']['properties']['limit']['maximum'],
                         limits['search_max'])
        self.assertEqual(schemas['list_sources']['properties']['limit']['maximum'],
                         limits['sources_max'])
        self.assertEqual(schemas['get_neighbors']['properties']['limit']['maximum'],
                         limits['neighbors_max'])
        self.assertEqual(schemas['find_paths']['properties']['max_hops']['maximum'],
                         limits['hops_max'])
        self.assertEqual(schemas['find_paths']['properties']['limit']['maximum'],
                         limits['paths_max'])


class TestBounds(unittest.TestCase):
    def test_path_search_stops_at_its_work_budget(self):
        dense = json.loads((FIXTURES / 'dense-graph.json').read_text(encoding='utf-8'))
        for query in dense['queries']:
            stats = {}
            paths = find_paths(dense['graph'], query['start'], query['end'],
                               query['max_hops'], query['limit'],
                               max_work=mcp_server.LIMITS['path_work_max'], stats=stats)
            self.assertEqual(paths, query['paths'])
            self.assertEqual(stats['exhausted'], query['exhausted'])
        self.assertTrue(any(query['exhausted'] and not query['paths']
                            for query in dense['queries']))

    def test_unbounded_path_search_is_unchanged_for_the_cli(self):
        graph = {'nodes': [{'id': 'a'}, {'id': 'b'}],
                 'edges': [{'source': 'a', 'target': 'b', 'type': 'references'}]}
        self.assertEqual(len(find_paths(graph, 'a', 'b')), 1)

    def test_oversized_result_is_refused_not_truncated(self):
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, [record(
                id='huge', review_status='approved',
                notes='x' * (mcp_server.LIMITS['result_max_chars'] + 10))])
            with self.assertRaises(mcp_server.RpcError) as caught:
                mcp_server.handle(root, 'tools/call',
                                  {'name': 'get_record', 'arguments': {'id': 'huge'}})
            self.assertIn('over the limit', caught.exception.message)

    def test_search_limit_is_capped(self):
        rows = [record(id=f'r{index}', review_status='approved', summary='common')
                for index in range(60)]
        with tempfile.TemporaryDirectory() as directory:
            root = node(directory, rows)
            result = mcp_server.handle(root, 'tools/call', {
                'name': 'search_records', 'arguments': {'query': 'common', 'limit': 500}})
            self.assertEqual(len(json.loads(result['content'][0]['text'])),
                             mcp_server.LIMITS['search_max'])


if __name__ == '__main__':
    unittest.main()
