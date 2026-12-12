import contextlib, http.server, json, tempfile, threading, unittest
from unittest import mock

from core.cli import main
from core.links import (FAILURES, check, classify, collect, failures, fetch_status,
                        report)
from tests.support import node, record


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200 if self.path == '/ok' else 404
        self.send_response(code)
        self.send_header('Content-Length', '0')
        self.end_headers()

    def log_message(self, *args):
        pass


class AgentHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        blocked = 'OLN link check' in (self.headers.get('User-Agent') or '')
        self.send_response(403 if blocked else 200)
        self.send_header('Content-Length', '0')
        self.end_headers()

    def log_message(self, *args):
        pass


@contextlib.contextmanager
def serve(handler=Handler):
    server = http.server.HTTPServer(('127.0.0.1', 0), handler)
    # A short poll interval lets shutdown() return at once instead of after 0.5 s.
    thread = threading.Thread(target=server.serve_forever, kwargs={'poll_interval': 0.01},
                              daemon=True)
    thread.start()
    try:
        yield f'http://127.0.0.1:{server.server_port}'
    finally:
        server.shutdown()
        thread.join()


def fake_fetcher(table, default=(404, None, None)):
    def fetch(url, timeout):
        return table.get(url, default)
    return fetch


class TestClassification(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(classify(200), 'ok')
        self.assertEqual(classify(204), 'ok')
        self.assertEqual(classify(402), 'blocked')
        self.assertEqual(classify(403), 'blocked')
        self.assertEqual(classify(429), 'blocked')
        self.assertEqual(classify(404), 'broken')
        self.assertEqual(classify(410), 'broken')
        self.assertEqual(classify(500), 'error')
        self.assertEqual(classify(None), 'unreachable')

    def test_blocked_is_advisory_not_a_failure(self):
        self.assertNotIn('blocked', FAILURES)
        self.assertIn('broken', FAILURES)
        self.assertIn('unreachable', FAILURES)


class TestCollect(unittest.TestCase):
    def test_collects_sources_and_evidence_and_ignores_unsafe_urls(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', sources=[
                {'url': 'https://example.org/a'},
                {'url': 'javascript:alert(1)'},
            ], evidence=[{'url': 'https://example.org/b', 'visibility': 'public',
                          'review_status': 'approved'}])])
            targets = collect(root)
            self.assertEqual([url for _r, url in targets],
                             ['https://example.org/a', 'https://example.org/b'])

    def test_record_filter(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', sources=[{'url': 'https://example.org/a'}]),
                record(id='two', sources=[{'url': 'https://example.org/b'}]),
            ])
            self.assertEqual([url for _r, url in collect(root, 'two')],
                             ['https://example.org/b'])


class TestAgentFallback(unittest.TestCase):
    def test_a_page_that_blocks_our_agent_is_retried_plainly(self):
        with serve(AgentHandler) as base:
            status, final, error = fetch_status(f'{base}/ok')
        self.assertEqual(status, 200)
        self.assertIsNone(error)

    def test_the_same_retry_works_without_curl(self):
        with serve(AgentHandler) as base, \
                mock.patch('core.links.shutil.which', return_value=None):
            status, _final, error = fetch_status(f'{base}/ok')
        self.assertEqual(status, 200)
        self.assertIsNone(error)


class TestCheck(unittest.TestCase):
    def test_counts_and_owners(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', sources=[{'url': 'https://example.org/a'},
                                          {'url': 'https://example.org/gone'}]),
                record(id='two', sources=[{'url': 'https://example.org/a'},
                                          {'url': 'https://example.org/blocked'}]),
            ])
            fetch = fake_fetcher({
                'https://example.org/a': (200, 'https://example.org/a', None),
                'https://example.org/blocked': (403, 'https://example.org/blocked', None),
                'https://example.org/gone': (404, 'https://example.org/gone', None),
            })
            result = check(root, retry_delay=0, fetcher=fetch)
            self.assertEqual(result['checked'], 3)
            self.assertEqual(result['counts'], {'ok': 1, 'blocked': 1, 'broken': 1})
            self.assertEqual(sorted(result['urls']['https://example.org/a']['records']),
                             ['one', 'two'])
            self.assertIn('https://example.org/gone', failures(result))
            self.assertNotIn('https://example.org/blocked', failures(result))

    def test_exceptions_are_skipped_and_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', sources=[{'url': 'https://example.org/blocked'}]),
                            record(id='two', sources=[{'url': 'https://example.org/ok'}])])
            (root / 'config/link-check-exceptions.json').write_text(json.dumps({
                'exceptions': [{'url': 'https://example.org/blocked',
                                'reason': 'network block', 'added': '2026-11-29'}]}))
            result = check(root, retry_delay=0, fetcher=fake_fetcher(
                {'https://example.org/ok': (200, 'https://example.org/ok', None)}))
            self.assertEqual(result['checked'], 1)
            self.assertIn('https://example.org/blocked', result['excepted'])
            self.assertEqual(result['excepted']['https://example.org/blocked']['reason'],
                             'network block')
            self.assertEqual(failures(result), {})

    def test_second_pass_clears_a_transient_failure(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', sources=[{'url': 'https://example.org/flaky'}])])
            calls = {'n': 0}

            def flaky(url, timeout):
                calls['n'] += 1
                if calls['n'] == 1:
                    return 503, url, None
                return 200, url, None

            result = check(root, retry_delay=0, fetcher=flaky)
            self.assertEqual(result['counts'].get('ok'), 1)
            self.assertEqual(failures(result), {})

    def test_a_slow_host_gets_a_longer_second_attempt(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', sources=[{'url': 'https://example.org/slow'}])])
            seen = []

            def slow(url, timeout):
                seen.append(timeout)
                if timeout < 45:
                    return None, url, 'timeout'
                return 200, url, None

            result = check(root, retry_delay=0, fetcher=slow)
            self.assertEqual(result['counts'].get('ok'), 1)
            self.assertGreaterEqual(max(seen), 45)

    def test_unreachable_is_classified(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', sources=[{'url': 'https://example.org/x'}])])
            fetch = fake_fetcher(
                {'https://example.org/x': (None, 'https://example.org/x', 'timeout')})
            result = check(root, retry_delay=0, fetcher=fetch)
            self.assertEqual(result['counts']['unreachable'], 1)

    def test_report_names_the_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='claims', title='A claim',
                                   sources=[{'url': 'https://example.org/gone'}])])
            result = check(root, retry_delay=0, fetcher=fake_fetcher({}))
            text = report(result)
            self.assertIn('https://example.org/gone', text)
            self.assertIn('recorded in: claims', text)


class TestCommand(unittest.TestCase):
    def setUp(self):
        # The command pauses before retrying failures; the pause is not under test.
        patcher = mock.patch('core.links.time.sleep')
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_healthy_links_exit_zero(self):
        with serve() as base:
            with tempfile.TemporaryDirectory() as d:
                root = node(d, [record(id='one', sources=[{'url': base + '/ok'}])])
                self.assertEqual(main(['--root', str(root), 'check-links',
                                       '--record', 'one', '--workers', '1']), 0)

    def test_broken_link_exits_one(self):
        with serve() as base:
            with tempfile.TemporaryDirectory() as d:
                root = node(d, [record(id='one', sources=[{'url': base + '/missing'}])])
                self.assertEqual(main(['--root', str(root), 'check-links',
                                       '--record', 'one', '--workers', '1']), 1)

    def test_json_report_written(self):
        with serve() as base:
            with tempfile.TemporaryDirectory() as d:
                root = node(d, [record(id='one', sources=[{'url': base + '/ok'}])])
                path = 'local/report.json'
                main(['--root', str(root), 'check-links', '--record', 'one',
                      '--workers', '1', '--json', path])
                data = json.loads((root / path).read_text(encoding='utf-8'))
                self.assertEqual(data['checked'], 1)
                self.assertEqual(data['counts'], {'ok': 1})


if __name__ == '__main__':
    unittest.main()
