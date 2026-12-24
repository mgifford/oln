import json, tempfile, unittest, zlib

from core.cli import main
from core.events import current_event, load_events, set_current
from tests.support import node, record

# A 2x3 PNG header is enough: only the header is parsed for dimensions.
PNG = (b'\x89PNG\r\n\x1a\n' + (13).to_bytes(4, 'big') + b'IHDR'
       + (2).to_bytes(4, 'big') + (3).to_bytes(4, 'big'))

# Stand-in for a location, device or author in image metadata.
PRIVATE = b'GPS 45.42N 75.69W'


def jpeg_segment(marker, payload):
    return bytes([0xFF, marker]) + (len(payload) + 2).to_bytes(2, 'big') + payload


def exif(orientation):
    """Big-endian EXIF block whose first directory holds only an Orientation tag."""
    entry = ((0x0112).to_bytes(2, 'big') + (3).to_bytes(2, 'big') + (1).to_bytes(4, 'big')
             + orientation.to_bytes(2, 'big') + b'\x00\x00')
    return (b'Exif\x00\x00MM\x00\x2a' + (8).to_bytes(4, 'big') + (1).to_bytes(2, 'big')
            + entry + (0).to_bytes(4, 'big') + PRIVATE)


def jpeg(orientation=1):
    """A 2x3 JPEG with JFIF, EXIF and a comment before the frame and scan."""
    return (b'\xff\xd8'
            + jpeg_segment(0xE0, b'JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00')
            + jpeg_segment(0xE1, exif(orientation))
            + jpeg_segment(0xFE, b'Taken by ' + PRIVATE)
            + jpeg_segment(0xC0, b'\x08' + (3).to_bytes(2, 'big') + (2).to_bytes(2, 'big')
                           + b'\x01\x01\x11\x00')
            + b'\xff\xda' + (8).to_bytes(2, 'big') + b'\x01\x01\x00\x00\x3f\x00'
            + b'\x12\x34\xff\xd9')


def png_chunk(kind, data):
    return (len(data).to_bytes(4, 'big') + kind + data
            + zlib.crc32(kind + data).to_bytes(4, 'big'))


PNG_WITH_TEXT = (b'\x89PNG\r\n\x1a\n'
                 + png_chunk(b'IHDR', (2).to_bytes(4, 'big') + (3).to_bytes(4, 'big')
                             + b'\x08\x02\x00\x00\x00')
                 + png_chunk(b'tEXt', b'Comment\x00' + PRIVATE)
                 + png_chunk(b'IEND', b''))


def saved(root, record_id):
    return json.loads((root / 'knowledge' / f'{record_id}.json').read_text(encoding='utf-8'))


class TestRegistry(unittest.TestCase):
    def test_current_event_and_lookup(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(current_event(root), 'event-one')
            self.assertIn('event-two', load_events(root))

    def test_set_current_rejects_unknown(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            with self.assertRaises(ValueError):
                set_current(root, 'not-an-event')
            self.assertEqual(set_current(root, 'event-two'), 'event-two')

    def test_unknown_event_on_a_record_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='x', event='made-up-event')])
            status = main(['--root', str(root), 'validate'])
            self.assertEqual(status, 1)


class TestCaptureWithEvent(unittest.TestCase):
    def test_capture_uses_current_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'capture', 'https://example.org/talk', '--public'])
            self.assertEqual(saved(root, 'talk')['event'], 'event-one')

    def test_explicit_event_overrides(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'capture', 'https://example.org/talk',
                  '--event', 'event-two', '--public'])
            self.assertEqual(saved(root, 'talk')['event'], 'event-two')

    def test_private_capture_carries_the_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'capture', 'https://example.org/talk'])
            draft = next((root / 'local/drafts').glob('*.md')).read_text()
            self.assertIn('event: event-one', draft)

    def test_draft_promotion_keeps_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session', '--source', 'https://example.org/t',
                  '--summary', 'A claim.'])
            main(['--root', str(root), 'promote', 'session'])
            self.assertEqual(saved(root, 'session')['event'], 'event-one')


class TestTagEvent(unittest.TestCase):
    def test_tags_existing_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one'), record(id='two')])
            self.assertEqual(main(['--root', str(root), 'tag-event', 'event-two',
                                   'one', 'two']), 0)
            self.assertEqual(saved(root, 'one')['event'], 'event-two')
            self.assertEqual(saved(root, 'two')['event'], 'event-two')

    def test_unknown_event_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one')])
            self.assertEqual(main(['--root', str(root), 'tag-event', 'nope', 'one']), 2)
            self.assertNotIn('event', saved(root, 'one'))


class TestEventPages(unittest.TestCase):
    def test_record_links_to_its_event_page(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='talked', title='Heard at GDHF',
                                   review_status='approved', event='event-one')])
            main(['--root', str(root), 'build'])
            index = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('href="events/event-one.html"', index)
            self.assertIn('Test event one', index)
            page = (root / 'site/events/event-one.html').read_text(encoding='utf-8')
            self.assertIn('<h2>Test event one</h2>', page)
            self.assertIn('Heard at GDHF', page)
            listing = (root / 'site/events/index.html').read_text(encoding='utf-8')
            self.assertIn('Test event one', listing)
            self.assertIn('1 record', listing)

    def test_empty_event_page_is_honest(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='other', review_status='approved')])
            main(['--root', str(root), 'build'])
            page = (root / 'site/events/event-two.html').read_text(encoding='utf-8')
            self.assertIn('No published records from this event yet', page)


class TestEventSummary(unittest.TestCase):
    def test_summary_record_is_shown_first_and_only_once(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='takeaways', title='What I took away', review_status='approved',
                       event='event-one'),
                record(id='talk', title='A talk', review_status='approved',
                       event='event-one'),
            ])
            self.assertEqual(main(['--root', str(root), 'event', 'event-one',
                                   '--summary', 'takeaways']), 0)
            self.assertEqual(current_event(root), 'event-one')
            main(['--root', str(root), 'build'])
            page = (root / 'site/events/event-one.html').read_text(encoding='utf-8')
            self.assertIn('<h3>Summary</h3>', page)
            self.assertIn('What I took away', page)
            self.assertIn('<h3>Records linked to this event</h3>', page)
            self.assertEqual(page.count('What I took away'), 1)
            self.assertIn('href="../records/talk/">A talk</a>', page)
            self.assertIn('Learning about a domain', page)

    def test_summary_must_belong_to_the_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='other', event='event-two')])
            self.assertEqual(main(['--root', str(root), 'event', 'event-one',
                                   '--summary', 'other']), 2)


class TestScreenshots(unittest.TestCase):
    def test_attach_copies_and_renders(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot', review_status='approved')])
            image = root / 'shot.png'
            image.write_bytes(PNG)
            self.assertEqual(main(['--root', str(root), 'attach', 'shot', str(image),
                                   '--alt', 'Slide with four bullet points',
                                   '--caption', 'Opening slide']), 0)
            entry = saved(root, 'shot')['media'][0]
            self.assertEqual(entry['path'], 'media/shot/shot.png')
            self.assertEqual((entry['width'], entry['height']), (2, 3))
            main(['--root', str(root), 'build'])
            html = (root / 'site/records/shot/index.html').read_text(encoding='utf-8')
            self.assertIn('src="../../media/shot/shot.png"', html)
            self.assertIn('alt="Slide with four bullet points"', html)
            self.assertIn('width="2" height="3"', html)
            self.assertIn('<figcaption>Opening slide</figcaption>', html)
            self.assertTrue((root / 'site/media/shot/shot.png').exists())

    def test_attach_requires_alt_text(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot')])
            image = root / 'shot.png'
            image.write_bytes(PNG)
            self.assertEqual(main(['--root', str(root), 'attach', 'shot', str(image),
                                   '--alt', '   ']), 2)
            self.assertNotIn('media', saved(root, 'shot'))

    def test_attach_rejects_non_images(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot')])
            text = root / 'notes.txt'
            text.write_text('not an image', encoding='utf-8')
            self.assertEqual(main(['--root', str(root), 'attach', 'shot', str(text),
                                   '--alt', 'something']), 2)

    def attach(self, root, name, data):
        image = root / name
        image.write_bytes(data)
        return main(['--root', str(root), 'attach', 'shot', str(image),
                     '--alt', 'Slide with four bullet points'])

    def test_attach_removes_jpeg_metadata(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot')])
            self.assertEqual(self.attach(root, 'photo.jpg', jpeg()), 0)
            entry = saved(root, 'shot')['media'][0]
            stored = (root / entry['path']).read_bytes()
            self.assertNotIn(PRIVATE, stored)
            self.assertNotIn(b'Exif', stored)
            self.assertIn(b'JFIF', stored)
            self.assertTrue(stored.endswith(b'\x12\x34\xff\xd9'))
            self.assertEqual((entry['width'], entry['height']), (2, 3))

    def test_attach_removes_png_text(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot')])
            self.assertEqual(self.attach(root, 'screen.png', PNG_WITH_TEXT), 0)
            entry = saved(root, 'shot')['media'][0]
            stored = (root / entry['path']).read_bytes()
            self.assertNotIn(PRIVATE, stored)
            self.assertIn(b'IHDR', stored)
            self.assertIn(b'IEND', stored)
            self.assertEqual((entry['width'], entry['height']), (2, 3))

    def test_attach_refuses_a_rotated_jpeg_rather_than_turning_it(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot')])
            self.assertEqual(self.attach(root, 'photo.jpg', jpeg(orientation=6)), 2)
            self.assertNotIn('media', saved(root, 'shot'))
            self.assertFalse((root / 'media').exists())

    def test_attach_refuses_webp_with_metadata(self):
        exif_chunk = b'EXIF' + (len(PRIVATE)).to_bytes(4, 'little') + PRIVATE + b'\x00'
        body = b'WEBP' + b'VP8X' + (10).to_bytes(4, 'little') + bytes(10) + exif_chunk
        webp = b'RIFF' + len(body).to_bytes(4, 'little') + body
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='shot')])
            self.assertEqual(self.attach(root, 'photo.webp', webp), 2)
            self.assertNotIn('media', saved(root, 'shot'))

    def test_unpublished_images_stay_out_of_the_site(self):
        pending = record(id='pending-shot')
        pending['media'] = [{'path': 'media/pending-shot/x.png', 'alt': 'A slide'}]
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [pending, record(id='shown', review_status='approved')])
            for path in ('media/pending-shot/x.png', 'media/unreferenced/y.png'):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes(PNG)
            self.assertEqual(main(['--root', str(root), 'build']), 0)
            self.assertFalse((root / 'site/media').exists())

    def test_missing_media_file_is_a_validation_error(self):
        broken = record(id='shot', review_status='approved')
        broken['media'] = [{'path': 'media/shot/missing.png', 'alt': 'Gone'}]
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [broken])
            self.assertEqual(main(['--root', str(root), 'validate']), 1)

    def test_media_without_alt_is_a_validation_error(self):
        broken = record(id='shot')
        broken['media'] = [{'path': 'media/shot/x.png'}]
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [broken])
            (root / 'media/shot').mkdir(parents=True)
            (root / 'media/shot/x.png').write_bytes(PNG)
            self.assertEqual(main(['--root', str(root), 'validate']), 1)


if __name__ == '__main__':
    unittest.main()
