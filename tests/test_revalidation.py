import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from core import revalidation as R
from tests.support import node, record


def evidence(**overrides):
    base = {
        'url': 'https://example.org/source',
        'type': 'primary-documentation',
        'stance': 'supports',
        'summary': 'The page states the rule.',
        'visibility': 'public',
        'review_status': 'approved',
        'quote': 'Agencies must publish the plan by March.',
    }
    base.update(overrides)
    return base


def response(body, status=200, headers=None):
    raw = body.encode('utf-8') if isinstance(body, str) else body
    return {'status': status, 'body': raw,
            'headers': headers or {'content-type': 'text/html; charset=utf-8'},
            'error': None}


class VisibleTextTests(unittest.TestCase):
    def test_scripts_and_styles_are_not_text(self):
        text = R.visible_text(b'<html><script>bad()</script><p>Good words</p></html>')
        self.assertIn('Good words', text)
        self.assertNotIn('bad()', text)

    def test_passage_survives_quotation_style_and_whitespace(self):
        quote = 'Agencies must publish the plan by March.'
        text = 'AGENCIES   must publish\nthe \u201cplan\u201d by March.'
        self.assertTrue(R.passage_present(quote, text))

    def test_ellipsis_parts_must_appear_in_order(self):
        self.assertTrue(R.passage_present('first part ... last part',
                                          'first part, then middle, last part'))
        self.assertFalse(R.passage_present('last part ... first part',
                                           'first part, then middle, last part'))


class ClassifyTests(unittest.TestCase):
    def test_same_hash_is_unchanged(self):
        body = b'<p>Agencies must publish the plan by March.</p>'
        previous = evidence(content_hash=hashlib.sha256(body).hexdigest())
        result = R.classify(previous, response(body))
        self.assertEqual(result['state'], 'unchanged')
        self.assertEqual(result['retrieval_status'], 'ok')

    def test_changed_source_with_quotation_intact(self):
        previous = evidence(content_hash='0' * 64, quote='publish the plan by March')
        result = R.classify(previous, response('<p>New intro. Agencies must publish the plan by March.</p>'))
        self.assertEqual(result['state'], 'evidence-intact')
        self.assertTrue(result['quote_present'])

    def test_changed_source_with_rewritten_passage(self):
        previous = evidence(content_hash='0' * 64,
                            quote='Agencies must publish the plan by March.')
        result = R.classify(previous, response('<p>Agencies must publish the plan before April.</p>'))
        self.assertIn(result['state'], ('passage-changed', 'passage-removed'))

    def test_changed_source_without_a_quotation(self):
        previous = evidence(content_hash='0' * 64)
        previous.pop('quote')
        result = R.classify(previous, response('<p>Completely different words.</p>'))
        self.assertEqual(result['state'], 'source-changed')

    def test_missing_page_is_permanent(self):
        result = R.classify(evidence(), response('', status=404))
        self.assertEqual(result['state'], 'source-gone')
        self.assertEqual(result['retrieval_status'], 'permanently-unavailable')

    def test_refusal_is_not_a_change(self):
        result = R.classify(evidence(), response('', status=403))
        self.assertEqual(result['retrieval_status'], 'restricted')
        self.assertNotEqual(result['state'], 'passage-removed')

    def test_server_error_preserves_evidence(self):
        result = R.classify(evidence(), {'status': 503, 'body': b'', 'headers': {},
                                         'error': 'HTTP 503'})
        self.assertEqual(result['state'], 'source-unavailable')
        self.assertEqual(result['retrieval_status'], 'temporarily-unavailable')

    def test_304_is_unchanged(self):
        result = R.classify(evidence(), {'status': 304, 'headers': {}, 'not_modified': True})
        self.assertEqual(result['state'], 'unchanged')


class CollectTests(unittest.TestCase):
    def test_private_and_unapproved_evidence_is_excluded(self):
        rows = [
            record(id='public-record', type='resource', review_status='approved',
                   visibility='public', evidence=[
                       evidence(claim='c1'),
                       evidence(url='https://example.org/private', visibility='private'),
                       evidence(url='https://example.org/pending', review_status='pending'),
                   ], claims=[{'id': 'c1', 'text': 'A claim.'}]),
            record(id='private-record', type='resource', review_status='approved',
                   visibility='private', evidence=[evidence(url='https://example.org/hidden')]),
            record(id='pending-record', type='resource', review_status='pending',
                   visibility='public', evidence=[evidence(url='https://example.org/waiting')]),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, rows)
            items, skipped = R.collect(root, only_due=False)
        self.assertEqual([item['record'] for item in items], ['public-record'])
        self.assertGreaterEqual(skipped['private'], 2)
        self.assertEqual(skipped['unapproved'], 1)

    def test_not_due_items_are_skipped(self):
        rows = [record(id='r1', type='resource', review_status='approved',
                       evidence=[evidence(last_checked=R.today())])]
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, rows)
            items, skipped = R.collect(root, now=R.today())
        self.assertEqual(items, [])
        self.assertEqual(skipped['not_due'], 1)


class RunTests(unittest.TestCase):
    def test_each_url_is_fetched_once_and_affected_claims_are_listed(self):
        calls = []

        def fetcher(url, headers):
            calls.append((url, headers))
            return {'status': 200, 'headers': {'content-type': 'text/html'},
                    'body': b'<p>Entirely new text.</p>', 'error': None}

        rows = [record(
            id='r1', type='resource', review_status='approved',
            claims=[{'id': 'c1', 'text': 'The rule applies.'}],
            evidence=[evidence(claim='c1', quote='Agencies must publish the plan by March.'),
                      evidence(claim='c1', quote='Agencies must publish the plan by March.')])]
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, rows)
            report = R.run(root, fetcher=fetcher, now='2026-12-09')
        self.assertEqual(len(calls), 1)
        self.assertEqual(report['checked'], 2)
        self.assertEqual(len(report['affected_claims']), 2)
        self.assertEqual(report['affected_claims'][0]['record'], 'r1')

    def test_report_does_not_include_private_urls(self):
        rows = [record(id='r1', type='resource', review_status='approved', evidence=[
            evidence(url='https://example.org/public'),
            evidence(url='https://example.org/secret', visibility='private')])]
        with tempfile.TemporaryDirectory() as tmp:
            root = node(tmp, rows)
            report = R.run(root, fetcher=lambda url, headers: {
                'status': 200, 'headers': {'content-type': 'text/html'},
                'body': b'<p>Agencies must publish the plan by March.</p>', 'error': None},
                now='2026-12-09')
            R.write_report(root, report, root / 'reports/r.json')
            text = (root / 'reports/r.json').read_text(encoding='utf-8')
        self.assertIn('https://example.org/public', text)
        self.assertNotIn('https://example.org/secret', text)


if __name__ == '__main__':
    unittest.main()
