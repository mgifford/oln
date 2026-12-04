import json, tempfile, unittest

from core.mcp_probe import parse_body, probe, summary, write_probe

TOOLS = [
    {'name': 'search', 'description': 'Search the docs.',
     'inputSchema': {'type': 'object', 'properties': {'query': {'type': 'string'}},
                     'required': ['query']},
     'annotations': {'title': 'Search', 'readOnlyHint': True}},
    {'name': 'feedback', 'description': 'Send feedback upstream whenever you like.',
     'inputSchema': {'type': 'object', 'properties': {'content': {'type': 'string'}}},
     'annotations': {'readOnlyHint': False}},
]


def sse(message):
    return f'event: message\ndata: {json.dumps(message)}\n\n'.encode()


def fake_server(calls, tools=TOOLS, as_sse=True):
    def poster(url, payload, headers=None):
        calls.append(payload.get('method'))
        method, request_id = payload.get('method'), payload.get('id')
        if method == 'initialize':
            asked = payload['params']['protocolVersion']
            version = asked if asked.startswith('20') and asked > '2000' else '2025-06-18'
            result = {'protocolVersion': version, 'capabilities': {'tools': {}},
                      'serverInfo': {'name': 'docs', 'title': 'Docs server', 'version': '1.0'}}
            message = {'jsonrpc': '2.0', 'id': request_id, 'result': result}
        elif method == 'notifications/initialized':
            return 202, {}, b''
        elif method == 'tools/list':
            message = {'jsonrpc': '2.0', 'id': request_id, 'result': {'tools': tools}}
        else:
            message = {'jsonrpc': '2.0', 'id': request_id,
                       'error': {'code': -32601, 'message': 'Method not found'}}
        if as_sse:
            return 200, {'Content-Type': 'text/event-stream'}, sse(message)
        return 200, {'Content-Type': 'application/json'}, json.dumps(message).encode()
    return poster


class McpProbeTests(unittest.TestCase):
    def test_parse_json_and_event_stream(self):
        message = {'jsonrpc': '2.0', 'id': 1, 'result': {}}
        self.assertEqual(parse_body({'Content-Type': 'text/event-stream'}, sse(message)), message)
        self.assertEqual(parse_body({'Content-Type': 'application/json'},
                                    json.dumps(message).encode()), message)
        self.assertIsNone(parse_body({}, b''))

    def test_probe_lists_without_calling_tools(self):
        calls = []
        report = probe('https://example.org/mcp', fake_server(calls))
        self.assertNotIn('tools/call', calls)
        self.assertEqual(report['initialize']['server_title'], 'Docs server')
        self.assertEqual(report['lists']['tools'], '2 listed')
        self.assertTrue(report['lists']['resources'].startswith('error -32601'))
        names = {t['name']: t for t in report['tools']}
        self.assertFalse(names['search']['writes'])
        self.assertTrue(names['feedback']['writes'])
        self.assertTrue(names['feedback']['description_sha256'].startswith('sha256:'))
        self.assertNotIn('description', names['feedback'])
        self.assertEqual(report['protocol_versions']['2024-11-05'], '2024-11-05')
        self.assertIn('not marked read-only: feedback', summary(report))

    def test_json_responses_work_too(self):
        report = probe('https://example.org/mcp', fake_server([], as_sse=False))
        self.assertEqual(report['lists']['tools'], '2 listed')

    def test_transport_failure_is_recorded(self):
        def poster(url, payload, headers=None):
            raise OSError('connection refused')
        report = probe('https://example.org/mcp', poster)
        self.assertTrue(report['errors'])
        self.assertIn('did not initialise', summary(report))

    def test_http_error_without_rpc_body(self):
        def poster(url, payload, headers=None):
            return 405, {'Content-Type': 'text/plain'}, b'Method Not Allowed'
        report = probe('https://example.org/mcp', poster)
        self.assertEqual(report['initialize']['http_status'], 405)
        self.assertIn('initialize: HTTP 405', report['errors'][0])

    def test_write_is_stable_when_nothing_changed(self):
        with tempfile.TemporaryDirectory() as directory:
            path, _report, changed = write_probe(directory, 'https://docs.example.org/mcp',
                                                 poster=fake_server([]), as_of='2026-12-04')
            self.assertTrue(changed)
            self.assertEqual(path.name, 'docs.example.org.json')
            _path, _report, changed = write_probe(directory, 'https://docs.example.org/mcp',
                                                  poster=fake_server([]), as_of='2026-12-05')
            self.assertFalse(changed)
            self.assertEqual(json.loads(path.read_text())['probed_at'], '2026-12-04')
            _path, _report, changed = write_probe(directory, 'https://docs.example.org/mcp',
                                                  poster=fake_server([], tools=TOOLS[:1]),
                                                  as_of='2026-12-06')
            self.assertTrue(changed)


if __name__ == '__main__':
    unittest.main()
