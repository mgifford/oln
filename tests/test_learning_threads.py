import json, re, tempfile, unittest

from core import mcp_server
from core.build import build
from core.learning import learning_kinds, group_rows, LEARNING_IDS
from core.validate import validate_record
from tests.support import node, record


def view_section(page, anchor):
    match = re.search(
        r'<section class="learning-view" aria-labelledby="' + re.escape(anchor) + r'">'
        r'(.*?)</section>', page, re.S)
    return match.group(1) if match else ''


class TestLearningClassification(unittest.TestCase):
    def test_legacy_records_use_type_defaults_and_can_serve_several_views(self):
        cases = [
            (record(type='resource'), ['domain']),
            (record(type='project'), ['domain', 'research']),
            (record(type='experiment'), ['research']),
            (record(type='skill'), ['ai']),
            (record(type='practice'), ['synthesis']),
            (record(type='question'), ['synthesis']),
            (record(type='lesson'), ['synthesis']),
            (record(type='disagreement'), ['synthesis']),
            (record(type='evidence'), []),
            (record(type='resource', topics=['ai']), ['domain', 'ai']),
            (record(type='practice', series='working-with-ai'), ['ai', 'synthesis']),
            (record(type='lesson', outcome='failed'), ['research', 'synthesis']),
        ]
        for item, expected in cases:
            with self.subTest(item=item['type'], expected=expected):
                self.assertEqual(learning_kinds(item), expected)

    def test_explicit_learning_replaces_defaults_and_empty_means_unclassified(self):
        self.assertEqual(learning_kinds(record(type='resource', learning=['synthesis'])),
                         ['synthesis'])
        self.assertEqual(learning_kinds(record(type='resource',
                                               learning=['synthesis', 'domain'])),
                         ['domain', 'synthesis'])
        self.assertEqual(learning_kinds(record(type='resource', learning=[])), [])

    def test_invalid_learning_values_are_errors(self):
        for value in ('domain', ['unknown'], ['domain', 'domain']):
            errors, _warnings = validate_record(record(learning=value))
            self.assertTrue(any('learning' in message for message in errors), (value, errors))

    def test_group_rows_keeps_one_row_per_view_and_reports_unclassified(self):
        rows = [
            record(id='multi', type='project', learning=['domain', 'ai']),
            record(id='none', type='resource', learning=[]),
            record(id='plain', type='resource'),
        ]
        groups, unclassified = group_rows(rows)
        self.assertEqual([item['id'] for item in groups['domain']], ['multi', 'plain'])
        self.assertEqual([item['id'] for item in groups['ai']], ['multi'])
        self.assertEqual([item['id'] for item in unclassified], ['none'])
        self.assertEqual(sum(len(group) for group in groups.values()), 3)


class TestLearningViews(unittest.TestCase):
    def test_learning_page_groups_without_duplicating_within_a_view(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='source-one', type='resource', title='Source one',
                       summary='A source.', review_status='approved', topics=['testing']),
                record(id='question-one', type='question', title='Question one',
                       summary='A question.', review_status='approved',
                       question_status='open', topics=['testing']),
                record(id='experiment-one', type='experiment', title='Experiment one',
                       summary='A check.', review_status='approved', topics=['testing'],
                       method='Run a check.', expected='A result.', observed='A failure.',
                       result='refuted', limitations='One run.'),
                record(id='skill-one', type='skill', title='Skill one', summary='A skill.',
                       review_status='approved'),
                record(id='old-practice', type='practice', title='Old practice',
                       summary='Replaced.', review_status='approved'),
                record(id='new-practice', type='practice', title='New practice',
                       summary='Replacement.', review_status='approved',
                       supersedes=[{'id': 'old-practice', 'note': 'A newer check.'}]),
            ])
            site = build(root)
            page = (site / 'learning.html').read_text(encoding='utf-8')
            self.assertIn('<h2 id="learning-views-by-kind">Browse by learning view</h2>',
                          page)
            for kind in LEARNING_IDS:
                self.assertIn(f'id="learning-{kind}"', page)
            self.assertIn('id="learning-unclassified"', page)
            research = view_section(page, 'learning-research')
            self.assertIn('Experiment one', research)
            self.assertEqual(research.count('href="records/experiment-one/"'), 1)
            synthesis = view_section(page, 'learning-synthesis')
            self.assertIn('Question one', synthesis)
            self.assertIn('Old practice', synthesis)
            self.assertIn('New practice', synthesis)
            self.assertIn('Working with AI (1)', page)
            self.assertIn('Unclassified (0)', page)

    def test_topic_and_event_pages_offer_the_same_grouping_with_empty_states(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', type='resource', title='A shared record',
                       review_status='approved', topics=['testing'], event='event-one'),
                record(id='two', type='experiment', title='A failed check',
                       review_status='approved', topics=['testing'], event='event-one',
                       method='Ran one check.', expected='Pass.', observed='Fail.',
                       result='refuted', limitations='One run.'),
            ])
            site = build(root)
            topic = (site / 'topics/testing.html').read_text(encoding='utf-8')
            event = (site / 'events/event-one.html').read_text(encoding='utf-8')
            for page in (topic, event):
                self.assertIn('id="learning-domain"', page)
                self.assertIn('id="learning-research"', page)
                self.assertIn('A shared record', page)
                self.assertIn('A failed check', page)
                self.assertIn('No records in this view here yet.', page)
                self.assertIn('See this view across the node', page)
            self.assertIn('<h2>Records in Testing</h2>', topic)
            # The old empty event message still applies when no records exist at all.
            empty = (site / 'events/event-two.html').read_text(encoding='utf-8')
            self.assertIn('No published records from this event yet', empty)

    def test_exports_keep_learning_and_review_state_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='listed', type='resource', title='Listed only',
                       review_status='approved', needs_review=True, topics=['testing']),
                record(id='reviewed', type='skill', title='Human reviewed',
                       review_status='approved', topics=['testing']),
            ])
            site = build(root)
            resources = json.loads((site / 'resources.json').read_text(encoding='utf-8'))
            by_id = {item['id']: item for item in resources}
            self.assertEqual(by_id['listed']['learning_kinds'], ['domain'])
            self.assertEqual(by_id['reviewed']['learning_kinds'], ['ai'])
            self.assertIs(by_id['listed'].get('needs_review'), True)
            index = json.loads((site / 'records/index.json').read_text(encoding='utf-8'))
            entries = {item['id']: item for item in index['records']}
            self.assertIs(entries['listed']['needs_review'], True)
            self.assertNotIn('needs_review', entries['reviewed'])
            self.assertEqual(entries['reviewed']['learning_kinds'], ['ai'])
            markdown = (site / 'records/listed/index.md').read_text(encoding='utf-8')
            self.assertIn('- Learning views: domain', markdown)
            self.assertIn('- Review: not yet reviewed', markdown)
            index_markdown = (site / 'records/index.md').read_text(encoding='utf-8')
            self.assertIn('not yet reviewed', index_markdown)
            self.assertIn('learning views: domain', index_markdown)
            search = (site / 'search.html').read_text(encoding='utf-8')
            self.assertIn('record.learning_kinds', search)

    def test_pending_private_team_and_rejected_records_stay_out_of_new_views(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='public-one', type='resource', title='Public title',
                       review_status='approved', topics=['testing']),
                record(id='pending-one', type='resource', title='Pending secret',
                       review_status='pending', topics=['testing']),
                record(id='rejected-one', type='resource', title='Rejected secret',
                       review_status='rejected', topics=['testing']),
                record(id='team-one', type='resource', title='Team secret',
                       review_status='approved', visibility='team', topics=['testing']),
                record(id='private-one', type='resource', title='Private secret',
                       review_status='approved', visibility='private', topics=['testing']),
            ])
            site = build(root)
            for name in ('learning.html', 'learning-threads.html', 'rounds.html',
                         'resources.json', 'records/index.json'):
                text = (site / name).read_text(encoding='utf-8')
                for marker in ('pending-one', 'rejected-one', 'team-one', 'private-one',
                               'Pending secret', 'Rejected secret', 'Team secret',
                               'Private secret'):
                    self.assertNotIn(marker, text, name)

    def test_research_round_view_uses_existing_records_and_shows_groups(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='round-question', type='question', title='What should be tested?',
                       summary='An open question.', review_status='approved',
                       question_status='open',
                       research_round={'name': 'A round', 'scope': 'One scope.',
                                       'exclusions': ['Out of scope'],
                                       'existing_knowledge': ['round-source'],
                                       'status': 'open', 'started': '2026-01-01'}),
                record(id='round-source', type='resource', title='A starting source',
                       summary='Source.', review_status='approved'),
                record(id='round-experiment', type='experiment', title='A planned check',
                       summary='Not run.', review_status='approved',
                       question='round-question', method='A plan.', expected='A result.',
                       result='incomplete'),
            ])
            site = build(root)
            page = (site / 'rounds.html').read_text(encoding='utf-8')
            self.assertIn('A round', page)
            self.assertIn('One scope.', page)
            self.assertIn('Out of scope', page)
            self.assertIn('href="records/round-source/"', page)
            self.assertIn('What should be tested?', page)
            self.assertIn('A planned check', page)
            self.assertIn('id="round-0-research"', page)
            record_page = (site / 'records/round-question/index.html').read_text(
                encoding='utf-8')
            self.assertIn('Research round', record_page)
            self.assertIn('One scope.', record_page)
            planned = (site / 'records/round-experiment/index.html').read_text(
                encoding='utf-8')
            self.assertNotIn('<dt>Observed</dt>', planned)
            self.assertIn('A plan.', planned)
            empty = node(d + '/empty')
            empty_page = build(empty)
            self.assertIn('No published research rounds yet',
                          (empty_page / 'rounds.html').read_text(encoding='utf-8'))

    def test_learning_thread_is_a_view_of_public_records_only(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='thread-source', type='resource', title='Thread source',
                       summary='Source.', review_status='approved'),
                record(id='thread-question', type='question', title='Thread question',
                       review_status='approved', question_status='open',
                       summary='A question.'),
                record(id='thread-pending', type='lesson', title='Thread secret',
                       summary='Not public.', review_status='pending'),
            ])
            (root / 'config/learning-threads.json').write_text(json.dumps({'threads': [
                {'id': 'one', 'title': 'A visible thread', 'intro': 'Read this order.',
                 'status': 'Example of the intended workflow.',
                 'steps': [{'label': 'Source', 'record': 'thread-source'},
                           {'label': 'Question', 'record': 'thread-question'},
                           {'label': 'Hidden step', 'record': 'thread-pending'}],
                 'try_next': {'record': 'thread-question', 'note': 'Run the check.'},
                 'limitations': 'Not a completed check.'},
                {'id': 'hidden', 'title': 'A hidden thread',
                 'steps': [{'label': 'One', 'record': 'thread-source'},
                           {'label': 'Two', 'record': 'thread-pending'}]},
            ]}), encoding='utf-8')
            site = build(root)
            page = (site / 'learning-threads.html').read_text(encoding='utf-8')
            self.assertIn('A visible thread', page)
            self.assertIn('href="records/thread-source/"', page)
            self.assertIn('href="records/thread-question/"', page)
            self.assertIn('Example of the intended workflow.', page)
            self.assertIn('Run the check.', page)
            self.assertNotIn('A hidden thread', page)
            self.assertNotIn('Thread secret', page)
            self.assertNotIn('thread-pending', page)
            self.assertIn('learning-threads.html',
                          (site / 'learning.html').read_text(encoding='utf-8'))
            sitemap = (site / 'sitemap.xml').read_text(encoding='utf-8')
            self.assertIn('learning-threads.html', sitemap)
            self.assertIn('rounds.html', sitemap)

    def test_thread_configuration_rejects_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            (root / 'config/learning-threads.json').write_text(json.dumps({'threads': [
                {'id': 'dup', 'title': 'One', 'steps': [
                    {'label': 'a', 'record': 'one'}, {'label': 'b', 'record': 'two'}]},
                {'id': 'dup', 'title': 'Two', 'steps': [
                    {'label': 'a', 'record': 'one'}, {'label': 'b', 'record': 'two'}]},
            ]}), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'duplicate thread id'):
                build(root)

    def test_empty_learning_views_are_explained(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='only', type='resource', title='Only record',
                                   review_status='approved', learning=[])])
            page = (build(root) / 'learning.html').read_text(encoding='utf-8')
            self.assertIn('Unclassified (1)', page)
            self.assertIn('Only record', page)
            self.assertIn('No records in this view here yet.', page)
            self.assertIn('Unclassified records are listed separately.', page)


class TestLearningConnections(unittest.TestCase):
    def chain_root(self, directory):
        return node(directory, [
            record(id='a-source', type='resource', title='A source',
                   summary='A source claim.', review_status='approved',
                   sources=[{'url': 'https://example.org/source',
                             'title': 'Source', 'revision': 'v1'}]),
            record(id='a-question', type='question', title='A question',
                   summary='An open question.', review_status='approved',
                   question_status='open', related=['a-source'],
                   next_steps='Run one check with a known input.',
                   research_round={'name': 'A round', 'scope': 'One scope.',
                                   'existing_knowledge': ['a-source'],
                                   'status': 'open'}),
            record(id='a-check', type='experiment', title='A completed check',
                   summary='A failed check.', review_status='approved',
                   question='a-question', method='Ran one check.',
                   hypothesis='The operation is supported.', expected='It passes.',
                   observed='It failed on the first operation.', result='refuted',
                   limitations='One run.', related=['a-source'],
                   evidence=[{'url': 'https://example.org/check',
                              'type': 'experiment', 'stance': 'challenges',
                              'summary': 'The check failed.',
                              'visibility': 'public', 'review_status': 'approved'}]),
            record(id='a-planned', type='experiment', title='A planned check',
                   summary='Not run.', review_status='approved',
                   question='a-question', method='Plan only.', expected='Unknown.',
                   result='incomplete'),
            record(id='old-practice', type='practice', title='Old practice',
                   summary='Older.', review_status='approved',
                   next_steps='Try this next.'),
            record(id='new-practice', type='practice', title='New practice',
                   summary='Newer.', review_status='approved',
                   supersedes=[{'id': 'old-practice', 'note': 'Replaced after a check.'}]),
            record(id='unrelated', type='resource', title='Unrelated record',
                   summary='Something else.', review_status='approved',
                   topics=['other-topic']),
        ])

    def test_detail_pages_link_based_on_experiments_changes_and_next_steps(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.chain_root(d)
            site = build(root)
            question = (site / 'records/a-question/index.html').read_text(encoding='utf-8')
            self.assertIn('Learning connections', question)
            self.assertIn('<dt>Based on</dt>', question)
            self.assertIn('href="../a-source/"', question)
            self.assertIn('<dt>Related experiment</dt>', question)
            self.assertIn('href="../a-check/"', question)
            self.assertIn('<dt>Try next</dt>', question)
            self.assertIn('Run one check with a known input.', question)
            completed = (site / 'records/a-check/index.html').read_text(encoding='utf-8')
            self.assertIn('It failed on the first operation.', completed)
            self.assertIn('challenges', completed.lower())
            self.assertIn('A failed check.', completed)
            self.assertIn('href="../a-question/"', completed)
            old = (site / 'records/old-practice/index.html').read_text(encoding='utf-8')
            self.assertIn('<dt>What changed</dt>', old)
            self.assertIn('href="../new-practice/"', old)
            new = (site / 'records/new-practice/index.html').read_text(encoding='utf-8')
            self.assertIn('<dt>What changed</dt>', new)
            self.assertIn('href="../old-practice/"', new)
            self.assertIn('Supersedes', new)

    def test_a_planned_check_cannot_become_an_observed_result(self):
        with tempfile.TemporaryDirectory() as d:
            root = self.chain_root(d)
            errors, _warnings = validate_record(record(
                id='planned', type='experiment', review_status='pending',
                result='supported', method='Only a plan.', expected='A result.'))
            self.assertTrue(any('needs an observed field' in message for message in errors))
            site = build(root)
            planned = (site / 'records/a-planned/index.html').read_text(encoding='utf-8')
            self.assertNotIn('<dt>Observed</dt>', planned)
            self.assertIn('<dt>Result</dt><dd>incomplete</dd>', planned)
            self.assertIn('incomplete', (site / 'experiments.html').read_text(
                encoding='utf-8').lower())

    def test_learning_filter_and_review_state_are_in_mcp_results(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='listed-research', type='experiment', title='Listed research',
                       summary='A failed check.', review_status='approved',
                       needs_review=True, method='Ran it.', expected='Pass.',
                       observed='Fail.', result='refuted'),
                record(id='other-domain', type='resource', title='Other', summary='Source.',
                       review_status='approved'),
            ])
            result = mcp_server._call(root, 'search_records',
                                      {'query': 'Listed', 'learning': 'research'})
            items = json.loads(result['content'][0]['text'])
            self.assertEqual([item['id'] for item in items], ['listed-research'])
            self.assertEqual(items[0]['learning_kinds'], ['research'])
            self.assertIs(items[0]['needs_review'], True)
            no_match = mcp_server._call(root, 'list_records',
                                        {'learning': 'ai'})
            self.assertEqual(json.loads(no_match['content'][0]['text']), [])
            all_rows = json.loads(mcp_server._call(
                root, 'list_records', {'limit': 100})['content'][0]['text'])
            self.assertEqual(len(all_rows), 2)
            self.assertEqual(all_rows[0]['learning_kinds'], ['domain'])


if __name__ == '__main__':
    unittest.main()
