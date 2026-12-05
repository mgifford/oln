import json, pathlib, re, tempfile, unittest

from core.build import build
from tests.support import node, record

PNG = (b'\x89PNG\r\n\x1a\n' + (13).to_bytes(4, 'big') + b'IHDR'
       + (2).to_bytes(4, 'big') + (3).to_bytes(4, 'big'))


class TestSiteStructure(unittest.TestCase):
    """Architecture guarantees the site must keep, checked without a browser."""

    def build_site(self, root):
        record_one = record(id='one', title='One', review_status='approved',
                            summary='A claim.', topics=['testing'],
                            sources=[{'url': 'https://example.org/a', 'title': 'Example A',
                                      'position': 'Says something.'}])
        record_one['media'] = [{'path': 'media/one/shot.png', 'alt': 'A described image',
                                'width': 2, 'height': 3}]
        (root / 'media/one').mkdir(parents=True)
        (root / 'media/one/shot.png').write_bytes(PNG)
        (root / 'knowledge/one.json').write_text(json.dumps(record_one), encoding='utf-8')
        (root / 'knowledge/hidden.json').write_text(json.dumps(
            record(id='hidden', title='Hidden', visibility='private',
                   review_status='approved')), encoding='utf-8')
        (root / 'knowledge/updates').mkdir()
        (root / 'knowledge/updates/one.json').write_text(json.dumps({
            'record_id': 'one', 'status': 'pending', 'base': 'x',
            'add_sources': [{'url': 'https://pending.example/'}]}), encoding='utf-8')
        build(root)
        return root / 'site'

    def test_pages_have_one_h1_and_landmarks(self):
        with tempfile.TemporaryDirectory() as d:
            site = self.build_site(node(d))
            pages = list(site.rglob('*.html'))
            self.assertTrue(pages)
            for page in pages:
                text = page.read_text(encoding='utf-8')
                self.assertEqual(len(re.findall(r'<h1[ >]', text)), 1, page.name)
                for landmark in ('<header', '<main', '<footer', '<nav'):
                    self.assertIn(landmark, text, page.name)

    def test_skip_link_target_is_focusable(self):
        with tempfile.TemporaryDirectory() as d:
            site = self.build_site(node(d))
            text = (site / 'index.html').read_text(encoding='utf-8')
            self.assertIn('href="#main"', text)
            self.assertIn('id="main" tabindex="-1"', text)

    def test_every_image_has_alt_text(self):
        with tempfile.TemporaryDirectory() as d:
            site = self.build_site(node(d))
            for page in site.rglob('*.html'):
                for tag in re.findall(r'<img[^>]*>', page.read_text(encoding='utf-8')):
                    self.assertIn('alt="', tag, page.name)
                    self.assertNotIn('alt=""', tag, page.name)

    def test_no_external_asset_requests(self):
        with tempfile.TemporaryDirectory() as d:
            site = self.build_site(node(d))
            for page in site.rglob('*.html'):
                text = page.read_text(encoding='utf-8')
                for match in re.findall(r'<(?:script|img)[^>]*src="([^"]+)"', text):
                    self.assertFalse(match.startswith(('http://', 'https://')),
                                     f'{page.name} loads {match}')
                for match in re.findall(r'<link[^>]*rel="stylesheet"[^>]*href="([^"]+)"', text):
                    self.assertFalse(match.startswith(('http://', 'https://')),
                                     f'{page.name} loads {match}')

    def test_non_public_material_never_reaches_the_site(self):
        with tempfile.TemporaryDirectory() as d:
            site = self.build_site(node(d))
            for path in site.rglob('*'):
                if not path.is_file():
                    continue
                text = path.read_text(encoding='utf-8', errors='replace')
                self.assertNotIn('pending.example', text, path.name)
                self.assertNotIn('Hidden', text, path.name)
                self.assertNotIn('Edit the auto-generated summary', text, path.name)


if __name__ == '__main__':
    unittest.main()
