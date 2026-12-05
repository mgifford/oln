import json, pathlib, subprocess, sys, tempfile, unittest
from unittest import mock

from core import mcp_server
from core.model import ROOT
from tests.support import node, record

SERVER = ROOT / 'scripts/oln_mcp.py'


def start(root):
    return subprocess.Popen([sys.executable, str(SERVER), '--root', str(root)],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True)


def send(proc, message):
    proc.stdin.write(json.dumps(message) + '\n')
    proc.stdin.flush()


def receive(proc):
    return json.loads(proc.stdout.readline())


class TestServer(unittest.TestCase):
    def test_initialize_and_tool_list(self):
        with tempfile.TemporaryDirectory() as d:
            proc = start(node(d))
            send(proc, {'jsonrpc': '2.0', 'id': 1, 'method': 'initialize',
                        'params': {'protocolVersion': '2024-11-05'}})
            init = receive(proc)
            self.assertEqual(init['result']['serverInfo']['name'], 'oln')
            self.assertIn('tools', init['result']['capabilities'])
            send(proc, {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/list'})
            tools = [tool['name'] for tool in receive(proc)['result']['tools']]
            self.assertIn('search_records', tools)
            self.assertIn('get_record', tools)
            proc.stdin.close()
            proc.wait(timeout=10)

    def test_search_and_get_a_public_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', title='Open record', summary='About testing.',
                                   review_status='approved', visibility='public')])
            proc = start(root)
            send(proc, {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
                        'params': {'name': 'search_records',
                                   'arguments': {'query': 'testing'}}})
            result = receive(proc)['result']['content'][0]['text']
            self.assertEqual([item['id'] for item in json.loads(result)], ['one'])
            send(proc, {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/call',
                        'params': {'name': 'get_record', 'arguments': {'id': 'one'}}})
            self.assertIn('Open record', receive(proc)['result']['content'][0]['text'])
            proc.stdin.close()
            proc.wait(timeout=10)

    def test_pending_records_are_invisible(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='draft', title='Pending record')])
            proc = start(root)
            send(proc, {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call',
                        'params': {'name': 'search_records', 'arguments': {'query': 'Pending'}}})
            result = receive(proc)['result']['content'][0]['text']
            self.assertEqual(json.loads(result), [])
            proc.stdin.close()
            proc.wait(timeout=10)

    def test_graph_tools(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='a', title='A', review_status='approved', sources=[
                    {'url': 'https://example.org/rare', 'title': 'Rare'}]),
                record(id='b', title='B', review_status='approved', sources=[
                    {'url': 'https://example.org/rare/', 'title': 'Rare'}]),
                record(id='c', title='C', review_status='approved', related=['a']),
            ])
            proc = start(root)

            def call(mid, name, arguments):
                send(proc, {'jsonrpc': '2.0', 'id': mid, 'method': 'tools/call',
                            'params': {'name': name, 'arguments': arguments}})
                return json.loads(receive(proc)['result']['content'][0]['text'])

            neighbours = call(1, 'get_neighbors', {'id': 'a'})
            self.assertTrue(any(item['id'].endswith(':record:c') for item in neighbours))
            shared = call(2, 'find_shared_sources', {'id': 'a'})
            self.assertEqual(shared[0]['records'][0]['id'], 'b')
            paths = call(3, 'find_paths', {'start': 'c', 'end': 'b', 'max_hops': 3})
            self.assertTrue(paths)
            metrics = call(4, 'get_graph_metrics', {})
            self.assertEqual(metrics['metrics']['records'], 3)
            proc.stdin.close()
            proc.wait(timeout=10)

    def test_resource_read_returns_llms_text(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved',
                                   visibility='public')])
            proc = start(root)
            send(proc, {'jsonrpc': '2.0', 'id': 1, 'method': 'resources/read',
                        'params': {'uri': 'oln://llms.txt'}})
            text = receive(proc)['result']['contents'][0]['text']
            self.assertIn('resources.json', text)
            self.assertIn('AGENTS.md', text)
            proc.stdin.close()
            proc.wait(timeout=10)


class TestBounds(unittest.TestCase):
    def test_path_search_depth_and_count_are_capped(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved')])
            with mock.patch.object(mcp_server, 'find_paths', return_value=[]) as search:
                mcp_server.handle(root, 'tools/call', {
                    'name': 'find_paths',
                    'arguments': {'start': 'one', 'end': 'one',
                                  'max_hops': 1000, 'limit': 1000}})
            self.assertEqual(search.call_args.args[3:],
                             (mcp_server.MAX_HOPS, mcp_server.MAX_PATHS))

    def test_topic_ids_are_case_insensitive(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='upper', topics=['HTML'], review_status='approved'),
                record(id='lower', topics=['html'], review_status='approved'),
            ])
            found = mcp_server.handle(root, 'tools/call', {
                'name': 'search_records',
                'arguments': {'query': '', 'topic': 'html', 'limit': 50}})
            ids = [item['id'] for item in
                   json.loads(found['content'][0]['text'])]
            self.assertEqual(set(ids), {'upper', 'lower'})
            listed = mcp_server.handle(root, 'tools/call',
                                       {'name': 'list_topics', 'arguments': {}})
            topics = json.loads(listed['content'][0]['text'])
            html = [topic for topic in topics if topic['id'] == 'html']
            self.assertEqual(len(html), 1)
            self.assertEqual(html[0]['records'], 2)
            self.assertIn('url', html[0])

    def test_source_list_is_short_and_compact_unless_asked(self):
        rows = [record(id=f'r{index}', review_status='approved',
                       sources=[{'url': f'https://example.org/{index}'}])
                for index in range(25)]

        def listed(arguments):
            result = mcp_server.handle(root, 'tools/call',
                                       {'name': 'list_sources', 'arguments': arguments})
            text = result['content'][0]['text']
            self.assertNotIn('\n', text)
            return json.loads(text)

        with tempfile.TemporaryDirectory() as d:
            root = node(d, rows)
            self.assertEqual(len(listed({})), 20)
            self.assertEqual(len(listed({'limit': 100})), 25)


if __name__ == '__main__':
    unittest.main()
