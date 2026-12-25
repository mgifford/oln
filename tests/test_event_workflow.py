import json, re, tempfile, unittest
from pathlib import Path

from core.build import build
from core.events import event_status
from core.learning import event_views
from core.model import ROOT
from core.notes import parse_draft, promote, public_section
from core.validate import validate_record
from tests.support import node, record


def view_section(page, anchor):
    match = re.search(
        r'<section class="event-view" aria-labelledby="' + re.escape(anchor) + r'">'
        r'(.*?)</section>', page, re.S)
    return match.group(1) if match else ''


def write_events(root, events, current='event-one'):
    (root / 'config/events.json').write_text(
        json.dumps({'current': current, 'events': events}), encoding='utf-8')


def event(event_id='event-one', status='planned', **overrides):
    value = {'id': event_id, 'name': 'A future event', 'start': '2027-01-30',
             'end': '2027-01-31', 'location': 'Somewhere', 'status': status}
    value.update(overrides)
    return value


class TestEventWorkspace(unittest.TestCase):
    def test_event_statuses_are_labelled_and_missing_status_still_builds(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='talk', type='resource', title='A talk',
                                   review_status='approved', event='event-one')])
            write_events(root, [
                event('event-one', 'planned'),
                event('event-two', 'active'),
                event('event-three', 'completed'),
                event('event-four', 'archived'),
                {'id': 'event-five', 'name': 'An old-style event', 'start': '2026-01-01',
                 'end': '2026-01-02'},
            ])
            site = build(root)
            for event_id, label in (('event-one', 'Planned'), ('event-two', 'Active'),
                                    ('event-three', 'Completed'),
                                    ('event-four', 'Archived')):
                page = (site / 'events' / f'{event_id}.html').read_text(encoding='utf-8')
                self.assertIn(f'<strong>{label}</strong>', page)
            old = (site / 'events/event-five.html').read_text(encoding='utf-8')
            self.assertNotIn('event-status', old)
            index = (site / 'events/index.html').read_text(encoding='utf-8')
            self.assertIn('Planned', index)
            self.assertEqual(event_status({'status': 'planned'}), 'planned')
            self.assertEqual(event_status({'status': 'unknown'}), '')
            self.assertEqual(event_status({}), '')

    def test_event_workspace_filters_cover_the_five_event_views(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='reading', type='resource', title='A source to read',
                       review_status='approved', event='event-one'),
                record(id='prep', type='project', title='A demo to prepare',
                       review_status='approved', event='event-one'),
                record(id='observed', type='experiment', title='A failed check',
                       review_status='approved', event='event-one',
                       method='Ran it.', expected='Pass.', observed='Fail.',
                       result='refuted'),
                record(id='learning', type='lesson', title='A transferable lesson',
                       review_status='approved', event='event-one'),
                record(id='question', type='question', title='An open question',
                       review_status='approved', event='event-one',
                       question_status='open'),
            ])
            write_events(root, [event('event-one', 'completed')])
            site = build(root)
            page = (site / 'events/event-one.html').read_text(encoding='utf-8')
            for anchor in ('event-source-reading', 'event-preparation', 'event-observations',
                           'event-transferable-learning', 'event-synthesis-open-questions'):
                self.assertIn(f'id="{anchor}"', page)
            self.assertIn('A source to read', view_section(page, 'event-source-reading'))
            self.assertIn('A demo to prepare', view_section(page, 'event-preparation'))
            self.assertIn('A failed check', view_section(page, 'event-observations'))
            self.assertIn('A transferable lesson', view_section(page, 'event-transferable-learning'))
            self.assertIn('An open question', view_section(page, 'event-synthesis-open-questions'))
            self.assertIn('A record can appear in more than one filter.', page)

    def test_future_event_with_no_observations_is_honest(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='reading', type='resource', title='A source to read',
                                   review_status='approved', event='event-one')])
            write_events(root, [event('event-one', 'planned')])
            site = build(root)
            page = (site / 'events/event-one.html').read_text(encoding='utf-8')
            self.assertIn('This event has not happened yet.', page)
            self.assertIn('Observations (0)', page)
            self.assertIn('No records in this filter yet.', page)
            self.assertNotIn('A completed result', page)
            # No records at all still gets the existing honest empty state.
            write_events(root, [event('event-one', 'planned'),
                               event('event-two', 'planned')])
            site = build(root)
            empty = (site / 'events/event-two.html').read_text(encoding='utf-8')
            self.assertIn('No published records from this event yet', empty)
            self.assertIn('This event has not happened yet.', empty)

    def test_event_config_lists_only_public_baseline_and_demo_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='baseline', type='practice', title='Approved baseline',
                       review_status='approved'),
                record(id='demo', type='project', title='Approved demo',
                       review_status='approved'),
                record(id='pending', type='project', title='Pending secret',
                       review_status='pending'),
                record(id='private-one', type='project', title='Private secret',
                       review_status='approved', visibility='private'),
            ])
            write_events(root, [event(
                'event-one', 'planned', baseline_records=['baseline', 'pending'],
                demonstration_records=['demo', 'private-one', 'missing'])])
            page = (build(root) / 'events/event-one.html').read_text(encoding='utf-8')
            self.assertIn('Existing baseline', page)
            self.assertIn('Prepared demonstrations and projects', page)
            self.assertIn('href="../records/baseline/"', page)
            self.assertIn('href="../records/demo/"', page)
            self.assertNotIn('Pending secret', page)
            self.assertNotIn('Private secret', page)
            self.assertNotIn('pending-one', page)

    def test_public_talks_and_schedule_check_are_a_preview_not_an_outcome(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            write_events(root, [event(
                'event-one', 'planned', schedule_url='https://example.org/schedule',
                speaker_url='https://example.org/speaker', schedule_checked='2026-12-24',
                public_talks=[{'title': 'A planned talk', 'url': 'https://example.org/talk',
                               'when': 'Saturday, 12:00', 'room': 'A.1',
                               'track': 'Accessibility'}])])
            page = (build(root) / 'events/event-one.html').read_text(encoding='utf-8')
            self.assertIn('Public talks', page)
            self.assertIn('A planned talk', page)
            self.assertIn('Schedule details checked 2026-12-24', page)
            self.assertIn('not the full programme schedule', page)
            self.assertIn('Public schedule', page)
            self.assertIn('Speaker page', page)

    def test_event_summary_is_shown_once_and_a_newer_synthesis_supersedes_an_older_one(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='old-synthesis', type='lesson', title='Old synthesis',
                       review_status='approved', event='event-one',
                       captured_at='2026-12-01', updated_at='2026-12-02',
                       sources=[{'url': 'https://example.org/source', 'revision': 'v1'}]),
                record(id='new-synthesis', type='lesson', title='New synthesis',
                       review_status='approved', event='event-one',
                       captured_at='2026-12-10', updated_at='2026-12-11',
                       supersedes=[{'id': 'old-synthesis', 'at': '2026-12-10',
                                    'note': 'Updated after new evidence.'}],
                       sources=[{'url': 'https://example.org/source', 'revision': 'v2'}]),
                record(id='other', type='resource', title='Another record',
                       review_status='approved', event='event-one'),
            ])
            write_events(root, [event('event-one', 'completed',
                                      summary_record='new-synthesis')])
            site = build(root)
            page = (site / 'events/event-one.html').read_text(encoding='utf-8')
            self.assertIn('<h3>Summary</h3>', page)
            self.assertEqual(page.count('New synthesis'), 1)
            self.assertIn('Old synthesis', page)
            new = (site / 'records/new-synthesis/index.html').read_text(encoding='utf-8')
            self.assertIn('What changed', new)
            self.assertIn('href="../old-synthesis/"', new)
            old = (site / 'records/old-synthesis/index.html').read_text(encoding='utf-8')
            self.assertIn('Superseded', old)
            self.assertIn('href="../new-synthesis/"', old)
            self.assertIn('Revision: v2', new)

    def test_event_views_derive_from_type_without_overwriting_learning_kinds(self):
        self.assertEqual(event_views(record(type='resource')), ['source-reading'])
        self.assertEqual(event_views(record(type='project')),
                         ['source-reading', 'preparation'])
        self.assertEqual(event_views(record(type='experiment')), ['observations'])
        self.assertEqual(event_views(record(type='lesson')),
                         ['transferable-learning', 'synthesis-open-questions'])
        self.assertEqual(event_views(record(type='question')),
                         ['synthesis-open-questions'])
        self.assertEqual(event_views(record(type='skill')), ['transferable-learning'])

    def test_synthetic_past_event_exercises_the_after_stage_and_its_full_chain(self):
        fixture = json.loads((ROOT / 'examples/event-after-synthetic.json').read_text(
            encoding='utf-8'))
        self.assertIn('Synthetic', fixture['note'])
        with tempfile.TemporaryDirectory() as d:
            root = node(d, fixture['records'])
            write_events(root, [fixture['event']], current='synthetic-past-event')
            site = build(root)
            page = (site / 'events/synthetic-past-event.html').read_text(encoding='utf-8')
            self.assertIn('Completed', page)
            self.assertNotIn('This event has not happened yet', page)
            self.assertIn('<h3>Summary</h3>', page)
            self.assertEqual(page.count('Synthetic synthesis v2'), 1)
            self.assertIn('Synthetic failed check',
                          view_section(page, 'event-observations'))
            self.assertIn('Synthetic transferable lesson',
                          view_section(page, 'event-transferable-learning'))
            self.assertIn('Synthetic transferable lesson',
                          view_section(page, 'event-synthesis-open-questions'))
            self.assertNotIn('Synthetic unrelated record', page)
            question = (site / 'records/synthetic-question/index.html').read_text(
                encoding='utf-8')
            self.assertIn('href="../synthetic-project/"', question)
            self.assertIn('href="../synthetic-check/"', question)
            self.assertIn('href="../synthetic-lesson/"', question)
            self.assertIn('Research round', question)
            check = (site / 'records/synthetic-check/index.html').read_text(encoding='utf-8')
            self.assertIn('The synthetic check failed on its first step.', check)
            self.assertIn('challenges', check.lower())
            self.assertIn('The synthetic fixture check fails on its first step.', check)
            new = (site / 'records/synthetic-synthesis-v2/index.html').read_text(
                encoding='utf-8')
            self.assertIn('What changed', new)
            self.assertIn('href="../synthetic-synthesis-v1/"', new)
            self.assertIn('Revision: fixture-v2', new)
            old = (site / 'records/synthetic-synthesis-v1/index.html').read_text(
                encoding='utf-8')
            self.assertIn('Superseded', old)
            self.assertIn('href="../synthetic-synthesis-v2/"', old)


class TestEventCapture(unittest.TestCase):
    def test_a_draft_promotes_only_with_public_summary_and_private_sections_stay_local(self):
        example = (
            '# A session preparation\n\n'
            'id: event-capture-sample\n'
            'type: lesson\n'
            'captured_at: 2027-01-30\n'
            'event: event-one\n'
            'topics: accessibility\n'
            'source: https://example.org/session\n'
            'public_summary: A public-safe summary.\n\n'
            '## What I heard\nPRIVATE HEARD MARKER\n\n'
            '## What I tried\nPRIVATE TRIED MARKER\n\n'
            '## What I observed\nPRIVATE OBSERVED MARKER\n\n'
            '## Open questions\nPRIVATE QUESTION MARKER\n\n'
            '## Public notes\nPUBLIC NOTES MARKER\n'
        )
        parsed = parse_draft(example)
        self.assertEqual(parsed['meta'].get('event'), 'event-one')
        self.assertTrue(parsed['meta'].get('public_summary'))
        notes = public_section(parsed['body'])
        self.assertIn('PUBLIC NOTES MARKER', notes)
        self.assertNotIn('PRIVATE', notes)

        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            draft_dir = root / 'local/drafts'
            draft_dir.mkdir(parents=True)
            (draft_dir / 'capture.md').write_text(example, encoding='utf-8')
            record_id, errors = promote(root, 'capture')
            self.assertEqual(errors, [])
            self.assertEqual(record_id, 'event-capture-sample')
            made = json.loads((root / 'knowledge' / f'{record_id}.json').read_text(
                encoding='utf-8'))
            self.assertEqual(made['review_status'], 'pending')
            self.assertEqual(made['event'], 'event-one')
            self.assertTrue(made['summary'])
            self.assertIn('PUBLIC NOTES MARKER', made['notes'])
            self.assertNotIn('PRIVATE', made['notes'])
            self.assertEqual(validate_record(made)[0], [])

        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            draft_dir = root / 'local/drafts'
            draft_dir.mkdir(parents=True)
            missing = re.sub(r'^public_summary:.*$', '', example, flags=re.M)
            (draft_dir / 'no-summary.md').write_text(missing, encoding='utf-8')
            record_id, errors = promote(root, 'no-summary')
            self.assertIsNone(record_id)
            self.assertTrue(any('no public_summary' in message for message in errors))

    @unittest.skipUnless((ROOT / 'docs/events/fosdem-2027-capture.md').exists(),
                         'the node-specific FOSDEM example is not in the template')
    def test_fosdem_capture_example_is_sanitized(self):
        example = (ROOT / 'docs/events/fosdem-2027-capture.md').read_text(encoding='utf-8')
        parsed = parse_draft(example)
        self.assertEqual(parsed['meta'].get('event'), 'fosdem-2027')
        self.assertTrue(parsed['meta'].get('public_summary'))
        notes = public_section(parsed['body'])
        self.assertIn('preparation for a FOSDEM 2027 talk', notes)
        self.assertNotIn('What I heard', notes)
        self.assertNotIn('No observation yet', notes)

    def test_template_and_workflow_docs_are_present(self):
        template = (ROOT / 'examples/event-capture-template.md').read_text(encoding='utf-8')
        for phrase in ('public_summary', '## What I heard', '## What I tried',
                       '## What I observed', '## Open questions', '## Public notes'):
            self.assertIn(phrase, template)
        guide = (ROOT / 'docs/EVENTS.md').read_text(encoding='utf-8')
        self.assertIn('docs/EVENT-CHECKLIST.md', guide)
        self.assertIn('planned', guide)
        checklist = (ROOT / 'docs/EVENT-CHECKLIST.md').read_text(encoding='utf-8')
        self.assertIn('## Before', checklist)
        self.assertIn('## During', checklist)
        self.assertIn('## After', checklist)


if __name__ == '__main__':
    unittest.main()
