import json, tempfile, unittest

from core.cli import main
from core.events import current_event, load_events, set_current
from tests.support import node, record

# A 2x3 PNG header is enough: only the header is parsed for dimensions.
PNG = (b'\x89PNG\r\n\x1a\n' + (13).to_bytes(4, 'big') + b'IHDR'
       + (2).to_bytes(4, 'big') + (3).to_bytes(4, 'big'))


def saved(root, record_id):
    return json.loads((root / 'knowledge' / f'{record_id}.json').read_text(encoding='utf-8'))


class TestRegistry(unittest.TestCase):
    def test_current_event_and_lookup(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            self.assertEqual(current_event(root), 'gdhf-2026')
            self.assertIn('ehrcon26', load_events(root))

    def test_set_current_rejects_unknown(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            with self.assertRaises(ValueError):
                set_current(root, 'not-an-event')
            self.assertEqual(set_current(root, 'ehrcon26'), 'ehrcon26')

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
            self.assertEqual(saved(root, 'talk')['event'], 'gdhf-2026')

    def test_explicit_event_overrides(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'capture', 'https://example.org/talk',
                  '--event', 'ehrcon26', '--public'])
            self.assertEqual(saved(root, 'talk')['event'], 'ehrcon26')

    def test_private_capture_carries_the_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'capture', 'https://example.org/talk'])
            draft = next((root / 'local/drafts').glob('*.md')).read_text()
            self.assertIn('event: gdhf-2026', draft)

    def test_draft_promotion_keeps_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            main(['--root', str(root), 'draft', 'Session', '--source', 'https://example.org/t',
                  '--summary', 'A claim.'])
            main(['--root', str(root), 'promote', 'session'])
            self.assertEqual(saved(root, 'session')['event'], 'gdhf-2026')


class TestTagEvent(unittest.TestCase):
    def test_tags_existing_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one'), record(id='two')])
            self.assertEqual(main(['--root', str(root), 'tag-event', 'ehrcon26',
                                   'one', 'two']), 0)
            self.assertEqual(saved(root, 'one')['event'], 'ehrcon26')
            self.assertEqual(saved(root, 'two')['event'], 'ehrcon26')

    def test_unknown_event_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one')])
            self.assertEqual(main(['--root', str(root), 'tag-event', 'nope', 'one']), 2)
            self.assertNotIn('event', saved(root, 'one'))


class TestEventPages(unittest.TestCase):
    def test_record_links_to_its_event_page(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='talked', title='Heard at GDHF',
                                   review_status='approved', event='gdhf-2026')])
            main(['--root', str(root), 'build'])
            index = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('href="events/gdhf-2026.html"', index)
            self.assertIn('Global Digital Health Forum 2026', index)
            page = (root / 'site/events/gdhf-2026.html').read_text(encoding='utf-8')
            self.assertIn('<h2>Global Digital Health Forum 2026</h2>', page)
            self.assertIn('Heard at GDHF', page)
            listing = (root / 'site/events/index.html').read_text(encoding='utf-8')
            self.assertIn('Global Digital Health Forum 2026', listing)
            self.assertIn('1 record', listing)

    def test_empty_event_page_is_honest(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='other', review_status='approved')])
            main(['--root', str(root), 'build'])
            page = (root / 'site/events/ehrcon26.html').read_text(encoding='utf-8')
            self.assertIn('No published records from this event yet', page)


class TestEventSummary(unittest.TestCase):
    def test_summary_record_is_shown_first_and_only_once(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='takeaways', title='What I took away', review_status='approved',
                       event='gdhf-2026'),
                record(id='talk', title='A talk', review_status='approved',
                       event='gdhf-2026'),
            ])
            self.assertEqual(main(['--root', str(root), 'event', 'gdhf-2026',
                                   '--summary', 'takeaways']), 0)
            self.assertEqual(current_event(root), 'gdhf-2026')
            main(['--root', str(root), 'build'])
            page = (root / 'site/events/gdhf-2026.html').read_text(encoding='utf-8')
            self.assertIn('<h3>Summary</h3>', page)
            self.assertIn('What I took away', page)
            self.assertIn('<h3>Records from this event</h3>', page)
            self.assertEqual(page.count('What I took away'), 1)
            self.assertIn('<h4>A talk</h4>', page)

    def test_summary_must_belong_to_the_event(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='other', event='ehrcon26')])
            self.assertEqual(main(['--root', str(root), 'event', 'gdhf-2026',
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
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('src="media/shot/shot.png"', html)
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
