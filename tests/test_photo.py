import pathlib, tempfile, unittest

from core.cli import main
from core.flickr import import_photo, is_flickr_photo, parse_page
from core.notes import draft_file, read_draft
from tests.support import node

PAGE = '''<meta property="og:title" content="20260922_085932">
<meta property="og:description" content="openehr.org/ehrcon26/programme/">
<meta property="og:image" content="https://live.staticflickr.com/65535/1_abc_b.jpg">
<meta property="og:url" content="https://www.flickr.com/photos/mgifford/1/">
<meta property="og:image:width" content="1024">'''


class TestParsing(unittest.TestCase):
    def test_metadata(self):
        meta = parse_page(PAGE)
        self.assertEqual(meta['description'], 'openehr.org/ehrcon26/programme/')
        self.assertEqual(meta['image'], 'https://live.staticflickr.com/65535/1_abc_b.jpg')

    def test_only_flickr_photo_pages(self):
        self.assertTrue(is_flickr_photo('https://www.flickr.com/photos/x/1/'))
        self.assertFalse(is_flickr_photo('https://example.org/photo.jpg'))


class TestImport(unittest.TestCase):
    def test_draft_carries_the_extracted_text(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            image = root / 'photo.jpg'
            image.write_bytes(b'x')
            draft_id, info = import_photo(
                root, 'https://www.flickr.com/photos/mgifford/1/',
                event='ehrcon26', topic=['health'],
                fetch=lambda url: PAGE,
                download=lambda url: image,
                available=lambda: True,
                ocr=lambda path: 'EDUCATION, RESEARCH, PRACTICE\nSTANDARDS')
            self.assertEqual(info['text'], 'EDUCATION, RESEARCH, PRACTICE\nSTANDARDS')
            draft = read_draft(root, draft_id)
            self.assertEqual(draft['meta']['event'], 'ehrcon26')
            self.assertIn('https://www.flickr.com/photos/mgifford/1/', draft['meta']['sources'][0])
            self.assertIn('EDUCATION, RESEARCH, PRACTICE', draft['body'])
            self.assertIn('openehr.org/ehrcon26/programme/', draft['body'])
            self.assertTrue(draft_file(root, draft_id).exists())

    def test_blank_ocr_is_reported_not_invented(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            image = root / 'photo.jpg'
            image.write_bytes(b'x')
            draft_id, info = import_photo(
                root, 'https://www.flickr.com/photos/mgifford/2/',
                fetch=lambda url: PAGE, download=lambda url: image,
                available=lambda: True, ocr=lambda path: '')
            self.assertEqual(info['text'], '')
            self.assertIn('No text was recognised', read_draft(root, draft_id)['body'])

    def test_rejects_non_flickr(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            with self.assertRaises(ValueError):
                import_photo(root, 'https://example.org/x')


class TestTriage(unittest.TestCase):
    def test_scan_creates_no_draft(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            image = root / 'photo.jpg'
            image.write_bytes(b'x')
            from core.flickr import read_photo
            result = read_photo('https://www.flickr.com/photos/mgifford/3/',
                                fetch=lambda url: PAGE,
                                download=lambda url: image,
                                available=lambda: True,
                                ocr=lambda path: 'A slide heading')
            self.assertEqual(result['text'], 'A slide heading')
            self.assertFalse((root / 'local').exists())

    def test_min_chars_skips_thin_slides(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            empty = {'meta': {'description': '', 'title': '', 'image': 'x'},
                     'text': 'Too short', 'note': '', 'url': 'u'}
            with mock.patch('core.flickr.read_photo', return_value=empty), \
                    mock.patch('core.flickr.ocr_available', return_value=True):
                status = main(['--root', str(root), 'photo',
                               'https://www.flickr.com/photos/mgifford/4/',
                               '--min-chars', '50'])
            self.assertEqual(status, 0)
            self.assertFalse((root / 'local/drafts').exists())


class TestCommand(unittest.TestCase):
    def test_command_rejects_non_flickr_url(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(main(['--root', str(root), 'photo', 'https://example.org/x']), 1)


if __name__ == '__main__':
    unittest.main()
