import json, tempfile, unittest

from core.build import (HOW_STAGES, HOW_STAGE_LABELS, build,
                        load_how_oln_works)
from tests.support import node, record


def capability_config(**overrides):
    data = {
        'schema_version': 1,
        'owner': 'A maintainer',
        'checked_at': '2026-12-24',
        'review_reference': 'https://example.org/review',
        'review_reference_label': 'Review thread',
        'ai_baseline_url': 'https://example.org/ai-baseline',
        'capabilities': [
            {'stage': 'available', 'title': 'Source-linked records',
             'detail': 'A public example exists.',
             'links': [{'label': 'Record index', 'href': 'records/index.html'}]},
            {'stage': 'prototype', 'title': 'File-based exchange',
             'detail': 'A bounded local test exists.',
             'links': [{'label': 'Federation guide', 'doc': 'docs/FEDERATION.md'}]},
            {'stage': 'planned', 'title': 'Community nodes',
             'detail': 'No independent node has joined yet.',
             'links': [{'label': 'Planned work', 'href': 'https://example.org/issues/1'}]},
            {'stage': 'not-objective', 'title': 'Automatic approval',
             'detail': 'A person decides publication.',
             'links': [{'label': 'Governance', 'href': 'governance.html'}]},
        ],
        'example': {
            'label': 'Example of the intended workflow, not a completed evidence chain',
            'intro': 'These public records are pieces of a possible thread.',
            'steps': [
                {'record': 'public-one', 'note': 'A public step.'},
                {'record': 'private-one', 'note': 'A hidden step.'},
                {'record': 'public-two', 'note': 'Another public step.'},
            ],
            'planned': {'label': 'Phase 2 planned work',
                        'href': 'https://example.org/issues/2'},
        },
        'walkthrough': [
            {'label': 'Open the record index', 'href': 'records/index.html',
             'text': 'A real public page.'},
        ],
    }
    data.update(overrides)
    return data


class TestHowOlnWorks(unittest.TestCase):
    def test_page_exists_without_configuration_and_needs_no_javascript(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            site = build(root)
            page = (site / 'how-oln-works.html').read_text(encoding='utf-8')
            self.assertEqual(page.count('<h1>'), 1)
            self.assertIn('OLN in one minute', page)
            self.assertIn('early working prototype of a shared learning commons', page)
            self.assertIn('with several AI tools, a local model, or no AI at all', page)
            self.assertIn('Three places where learning lives', page)
            self.assertIn('Private working context', page)
            self.assertIn('AI Baseline', page)
            self.assertNotIn('>AI Baseline</a>', page)
            self.assertIn('Domain and project repositories remain the canonical owners', page)
            self.assertIn('From a source to reuse', page)
            self.assertIn('class="how-cycle" aria-hidden="true"', page)
            for step in ('Source', 'Experiment', 'Reflection', 'Review', 'Reuse'):
                self.assertIn(f'<strong>{step}.</strong>', page)
            self.assertIn('This node has not published a dated capability table yet.', page)
            # Every expected reading path is ordinary links in the initially delivered HTML.
            for href in ('records/index.html', 'learning.html', 'api/index.html',
                         'events/index.html', 'topics/index.html', 'contribute.html'):
                self.assertIn(f'href="{href}"', page)
            # The shared navigation route and the homepage both point to the explanation.
            self.assertIn('href="how-oln-works.html" aria-current="page">How OLN works</a>',
                          page)
            index = (site / 'index.html').read_text(encoding='utf-8')
            self.assertIn('<a href="how-oln-works.html"><strong>How OLN works</strong></a>',
                          index)
            sitemap = (site / 'sitemap.xml').read_text(encoding='utf-8')
            self.assertIn('https://example.org/how-oln-works.html', sitemap)

    def test_status_table_is_dated_grouped_and_links_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            (root / 'config/how-oln-works.json').write_text(
                json.dumps(capability_config()), encoding='utf-8')
            site = build(root)
            page = (site / 'how-oln-works.html').read_text(encoding='utf-8')
            self.assertIn('Status owner: A maintainer.', page)
            self.assertIn('Last checked: 2026-12-24.', page)
            self.assertIn('href="https://example.org/review">Review thread</a>', page)
            self.assertIn('Demonstrated in this public implementation.', page)
            self.assertIn('Not implemented or demonstrated yet.', page)
            self.assertIn('Something OLN does not try to do.', page)
            self.assertIn('<caption id="capability-caption">Capability status', page)
            self.assertIn('<th scope="col">Capability</th>', page)
            self.assertIn('<th scope="rowgroup" colspan="3">Available now</th>', page)
            for _key, label, _description in HOW_STAGES:
                self.assertIn(f'<th scope="rowgroup" colspan="3">{label}</th>', page)
            self.assertLess(page.index('Available now'), page.index('Prototype or pilot'))
            self.assertLess(page.index('Prototype or pilot'), page.index('>Planned<'))
            self.assertLess(page.index('>Planned<'), page.index('Not an objective'))
            self.assertIn('href="https://example.org/node/blob/main/docs/FEDERATION.md"', page)
            self.assertIn('href="https://example.org/issues/1"', page)
            self.assertIn('href="https://example.org/ai-baseline"', page)
            self.assertIn('class="table-scroll" role="region"', page)
            self.assertIn('tabindex="0"', page)

    def test_example_and_walkthrough_only_link_public_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='public-one', type='lesson', title='Public lesson one',
                       review_status='approved'),
                record(id='public-two', type='question', title='Public question two',
                       review_status='approved'),
                record(id='private-one', type='lesson', title='Private sentinel',
                       review_status='approved', visibility='private'),
                record(id='pending-one', type='lesson', title='Pending sentinel',
                       review_status='pending'),
            ])
            (root / 'config/how-oln-works.json').write_text(
                json.dumps(capability_config()), encoding='utf-8')
            site = build(root)
            page = (site / 'how-oln-works.html').read_text(encoding='utf-8')
            self.assertIn('Public lesson one', page)
            self.assertIn('Public question two', page)
            self.assertNotIn('Private sentinel', page)
            self.assertNotIn('private-one', page)
            self.assertNotIn('Pending sentinel', page)
            self.assertNotIn('pending-one', page)
            self.assertIn('A public step.', page)
            self.assertNotIn('A hidden step.', page)
            self.assertIn('Phase 2 planned work', page)
            self.assertIn('Open the record index', page)

    def test_unknown_stage_or_missing_required_field_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            bad = capability_config()
            bad['capabilities'][0]['stage'] = 'almost-done'
            (root / 'config/how-oln-works.json').write_text(
                json.dumps(bad), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'unknown stage'):
                load_how_oln_works(root)
            bad = capability_config()
            bad['capabilities'][0].pop('links')
            (root / 'config/how-oln-works.json').write_text(
                json.dumps(bad), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'needs links'):
                load_how_oln_works(root)
            bad = capability_config(checked_at='yesterday')
            (root / 'config/how-oln-works.json').write_text(
                json.dumps(bad), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'YYYY-MM-DD'):
                load_how_oln_works(root)
            with tempfile.TemporaryDirectory() as other:
                self.assertIsNone(load_how_oln_works(node(other)))

    def test_guide_and_skill_index_link_to_the_shared_explanation(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='skill-one', type='skill', title='A skill', review_status='approved',
                sources=[{'url': 'https://example.org/skill', 'revision': 'abc123'}])])
            (root / 'config/guides.json').write_text(json.dumps({'guides': [
                {'series': 'working-with-ai', 'title': 'Working with AI',
                 'description': 'Monthly notes.'}]}), encoding='utf-8')
            site = build(root)
            guide = (site / 'guides/working-with-ai/index.html').read_text(encoding='utf-8')
            self.assertIn('href="../../how-oln-works.html">How OLN works</a>', guide)
            skills = (site / 'skills/index.html').read_text(encoding='utf-8')
            self.assertIn('href="../how-oln-works.html">How OLN works</a>', skills)
            llms = (site / 'llms.txt').read_text(encoding='utf-8')
            self.assertIn('https://example.org/how-oln-works.html', llms)
            agents = (site / 'agents.md').read_text(encoding='utf-8')
            self.assertIn('https://example.org/how-oln-works.html', agents)
            about = (site / 'about.html').read_text(encoding='utf-8')
            self.assertIn('href="how-oln-works.html">How OLN works</a>', about)

    def test_every_configured_stage_label_is_one_of_the_four(self):
        self.assertEqual(set(HOW_STAGE_LABELS), {key for key, _label, _d in HOW_STAGES})
        self.assertEqual(len(HOW_STAGES), 4)


if __name__ == '__main__':
    unittest.main()
