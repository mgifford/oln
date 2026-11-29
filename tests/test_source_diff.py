import json, pathlib, tempfile, unittest

from core.sources import DIFF_MAX_CHARS, check, diff_for, report_text
from tests.support import node


def commit_payload(files):
    return json.dumps({'sha': 'f' * 40, 'files': files}).encode()


def fetcher_for(files):
    def fetch(url, headers=None, timeout=25):
        if '/commits?path=' in url:
            return 200, {}, json.dumps([{
                'sha': 'c' * 40,
                'commit': {'committer': {'date': '2026-11-30T00:00:00Z'}}}]).encode()
        if '/commits/' in url:
            return 200, {}, commit_payload(files)
        return 200, {}, b''
    return fetch


class TestDiff(unittest.TestCase):
    def test_github_file_diff_is_limited_to_that_file(self):
        files = [
            {'filename': 'docs/OTHER.md', 'additions': 9, 'deletions': 9,
             'patch': '+ unrelated'},
            {'filename': 'docs/FILE.md', 'additions': 2, 'deletions': 1,
             'patch': '@@ -1 +1 @@\n-old\n+new'},
        ]
        source = {'type': 'github-file',
                  'url': 'https://github.com/o/repo/blob/main/docs/FILE.md'}
        result = diff_for(source, 'c' * 40, fetcher_for(files))
        self.assertTrue(result['available'])
        self.assertEqual(result['files'], 1)
        self.assertIn('docs/FILE.md', result['text'])
        self.assertIn('+new', result['text'])
        self.assertNotIn('unrelated', result['text'])

    def test_large_patches_are_truncated(self):
        files = [{'filename': 'big.md', 'additions': 1, 'deletions': 0,
                  'patch': '+' + 'x' * (DIFF_MAX_CHARS * 2)}]
        source = {'type': 'github-repo', 'url': 'https://github.com/o/repo'}
        result = diff_for(source, 'c' * 40, fetcher_for(files))
        self.assertTrue(result['available'])
        self.assertIn('truncated', result['text'])
        self.assertLessEqual(len(result['text']), DIFF_MAX_CHARS + 200)

    def test_web_pages_report_why_there_is_no_diff(self):
        source = {'type': 'web', 'url': 'https://example.org/page'}
        result = diff_for(source, 'abc', fetcher_for([]))
        self.assertFalse(result['available'])
        self.assertIn('not stored', result['reason'])

    def test_failed_commit_fetch_is_not_a_crash(self):
        def broken(url, headers=None, timeout=25):
            raise OSError('network down')
        source = {'type': 'github-repo', 'url': 'https://github.com/o/repo'}
        result = diff_for(source, 'c' * 40, broken)
        self.assertFalse(result['available'])
        self.assertIn('could not read the commit', result['reason'])


class TestCheckWithDiffs(unittest.TestCase):
    def test_changed_source_carries_its_diff(self):
        registry = [{'id': 'file-one', 'type': 'github-file',
                     'url': 'https://github.com/o/repo/blob/main/docs/FILE.md',
                     'enabled': True}]
        files = [{'filename': 'docs/FILE.md', 'additions': 1, 'deletions': 0,
                  'patch': '+new line'}]
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            (root / 'config/sources.json').write_text(json.dumps(registry), encoding='utf-8')
            check(root, fetcher=fetcher_for(files))
            from core.sources import review
            review(root, 'file-one', force=True)
            report = check(root, fetcher=fetcher_for(files))
            self.assertEqual(report['changed'], [])
            # a new commit makes it changed again
            def newer(url, headers=None, timeout=25):
                if '/commits?path=' in url:
                    return 200, {}, json.dumps([{
                        'sha': 'e' * 40,
                        'commit': {'committer': {'date': '2026-12-01T00:00:00Z'}}}]).encode()
                return 200, {}, commit_payload(files)
            report = check(root, fetcher=newer)
            self.assertEqual(len(report['changed']), 1)
            text = report_text(report)
            self.assertIn('1 file(s) changed', text)
            self.assertIn('+new line', text)

    def test_no_diff_flag_skips_the_extra_request(self):
        registry = [{'id': 'file-one', 'type': 'github-file',
                     'url': 'https://github.com/o/repo/blob/main/docs/FILE.md',
                     'enabled': True}]
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            (root / 'config/sources.json').write_text(json.dumps(registry), encoding='utf-8')
            report = check(root, fetcher=fetcher_for([]), diffs=False)
            self.assertNotIn('diffs', report)


if __name__ == '__main__':
    unittest.main()
