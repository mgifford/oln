import json, pathlib, tempfile, unittest

from core.build import build
from core.model import iter_records
from tests.support import node, record, record_page


class TestBuild(unittest.TestCase):
    def test_exports(self):
        records = [
            record(id='private-sentinel', visibility='private', review_status='approved'),
            record(id='pending-sentinel', review_status='pending'),
            record(id='approved-sentinel', review_status='approved'),
        ]
        with tempfile.TemporaryDirectory() as d:
            root = node(d, records)
            build(root)
            build(root, True)
            for path in (root / 'site').rglob('*'):
                if not path.is_file():
                    continue
                text = path.read_text(encoding='utf-8')
                self.assertNotIn('private-sentinel', text)
                self.assertNotIn('pending-sentinel', text)
            preview = (root / 'preview/index.html').read_text(encoding='utf-8')
            self.assertIn('pending-sentinel', preview)
            self.assertNotIn('private-sentinel', preview)
            self.assertFalse((root / 'preview/federation.json').exists())
            self.assertFalse((root / 'preview/resources.json').exists())
            manifest = json.loads((root / 'site/federation.json').read_text())
            self.assertEqual(manifest['sharing'],
                             {'public_only': True, 'pending_excluded': True,
                              'scopes': ['public']})
            exported = json.loads((root / 'site/resources.json').read_text())
            self.assertEqual([r['id'] for r in exported], ['approved-sentinel'])

    def test_typed_source_role_is_exported_and_rendered(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(
                id='typed', title='Typed record', review_status='approved',
                sources=[{'url': 'https://github.com/example/project', 'role': 'repository',
                          'position': 'The project repository.'}])])
            build(root)
            exported = json.loads((root / 'site/resources.json').read_text())
            self.assertEqual(exported[0]['sources'][0]['role'], 'repository')
            page = record_page(root, 'typed')
            self.assertIn('<span class="meta">repository</span>', page)

    def test_llms_txt_lists_the_machine_files(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', title='One', review_status='approved',
                                   visibility='public')])
            build(root)
            text = (root / 'site/llms.txt').read_text(encoding='utf-8')
            self.assertIn('resources.json', text)
            self.assertIn('federation.json', text)
            self.assertIn('AGENTS.md', text)
            # The MCP server needs a clone; the repository comes from config, not a constant.
            self.assertIn('clone https://example.org/node, then run '
                          '`python3 scripts/oln_mcp.py --root .`', text)
            self.assertIn('(https://example.org/node/blob/main/docs/MCP.md)', text)
            self.assertIn('(https://example.org/node/blob/main/docs/FABRIC.md)', text)
            self.assertIn('relationships between records, sources, topics and claims', text)
            self.assertIn('describes each edge type', text)
            self.assertNotIn('github.com', text)

    def test_remote_mcp_endpoint_is_advertised_only_when_configured(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved')])
            build(root)
            self.assertNotIn('Remote read-only MCP server',
                             (root / 'site/llms.txt').read_text(encoding='utf-8'))
            self.assertNotIn('mcp', json.loads(
                (root / 'site/federation.json').read_text(encoding='utf-8')))
            cfg_path = root / 'config/node.json'
            cfg = json.loads(cfg_path.read_text(encoding='utf-8'))
            cfg['mcp_endpoint'] = 'https://mcp.example.org/mcp'
            cfg_path.write_text(json.dumps(cfg), encoding='utf-8')
            build(root)
            self.assertIn('Remote read-only MCP server (Streamable HTTP, no install, no account): '
                          'https://mcp.example.org/mcp',
                          (root / 'site/llms.txt').read_text(encoding='utf-8'))
            manifest = json.loads((root / 'site/federation.json').read_text(encoding='utf-8'))
            self.assertEqual(manifest['mcp']['endpoint'], 'https://mcp.example.org/mcp')
            self.assertTrue(manifest['mcp']['read_only'])
            cfg['mcp_endpoint'] = 'http://insecure.example.org/mcp'
            cfg_path.write_text(json.dumps(cfg), encoding='utf-8')
            with self.assertRaises(ValueError):
                build(root)

    def test_footer_groups_secondary_links_and_explains_data_access(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved', topics=['testing'])])
            build(root)
            site = root / 'site'
            page = (site / 'index.html').read_text(encoding='utf-8')
            footer = page.split('<footer class="site-footer">', 1)[1]
            self.assertIn('aria-label="Footer"', footer)
            self.assertIn('How this site works', footer)
            self.assertIn('MCP, API and data access', footer)
            self.assertIn('Read-only MCP tools and files', footer)
            for unwanted in ('For AI tools', 'Knowledge JSON', 'Agent guide',
                             'resources.json', 'sitemap.xml'):
                self.assertNotIn(unwanted, footer)
            topics = (site / 'topics/testing.html').read_text(encoding='utf-8')
            self.assertIn('href="../api/index.html"', topics)
            self.assertTrue((site / 'llms.txt').is_file())

    def test_about_explains_the_static_site_and_accessibility(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='one', review_status='approved')])
            build(root)
            page = (root / 'site/about.html').read_text(encoding='utf-8')
            self.assertIn('id="how-this-site-works"', page)
            self.assertIn('id="accessibility"', page)
            self.assertIn('no database', page)
            self.assertIn('read-only MCP server', page)
            self.assertIn('XML sitemap', page)

    def test_rendered_markup(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='one', review_status='approved', topics=['testing']),
                record(id='two', type='question', review_status='approved',
                       relationship='contextual-difference', title='A question?',
                       summary='Is this context dependent?'),
            ])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('2 records', html)
            self.assertIn('tabindex="-1"', html)
            self.assertIn('Type: resource. Review: human-reviewed.', html)
            self.assertIn('Relationship: contextual-difference', html)
            self.assertIn('<section data-type="resource"><h2>Resources</h2>', html)
            self.assertIn('<section data-type="question"><h2>Questions</h2>', html)
            self.assertIn('aria-current="page"', html)
            self.assertIn('contribute.html', html)
            self.assertTrue((root / 'site/contribute.html').exists())
            # No CI job runs an accessibility check, so the footer must not claim one passed.
            self.assertIn('Targets WCAG 2.2 AA. No conformance claim is made.', html)
            self.assertNotIn('checks pass', html)

    def test_home_introduces_the_learning_commons_before_the_library(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='listed', review_status='approved',
                                   needs_review=True)])
            page = build(root) / 'index.html'
            text = page.read_text(encoding='utf-8')
            self.assertLess(text.index('Learning together in an age of AI'),
                            text.index('Search the library'))
            self.assertIn('Stage: early working prototype.', text)
            self.assertIn('remain goals rather than established adoption.', text)
            self.assertIn('File-based federation is a prototype.', text)
            self.assertIn('Apply ideas with or without AI.', text)
            self.assertIn('A reusable setup such as AI Baseline', text)
            self.assertIn('Human review is an additional check, not verification.', text)
            self.assertIn('AI can assist drafting, but cannot approve a record.', text)
            self.assertIn('href="learning.html">Learn by doing', text)
            self.assertIn('href="contribute.html">Contribute or challenge a claim', text)
            self.assertIn('href="guides/index.html">Learning guides', text)
            self.assertNotIn('href="guides/working-with-ai/index.html"', text)
            self.assertNotIn('docs/STATUS.md', text)

    def test_home_links_existing_guide_and_node_status(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d)
            (root / 'config/guides.json').write_text(json.dumps({'guides': [
                {'series': 'working-with-ai', 'title': 'Working with AI',
                 'description': 'Monthly notes.'}]}), encoding='utf-8')
            (root / 'docs').mkdir()
            (root / 'docs/STATUS.md').write_text('# Status', encoding='utf-8')
            site = build(root)
            html = (site / 'index.html').read_text(encoding='utf-8')
            self.assertIn('href="guides/working-with-ai/index.html">Working with AI', html)
            self.assertTrue((site / 'guides/working-with-ai/index.html').is_file())
            self.assertIn('https://example.org/node/blob/main/docs/STATUS.md', html)

    def test_long_unbroken_text_wraps_at_320px(self):
        # WCAG 1.4.10 Reflow: paths, URNs and bare URLs in record text must wrap, not
        # force horizontal scrolling. Links already break anywhere; body text breaks words.
        from core.build import CSS
        body = CSS[CSS.index('body{'):CSS.index('}', CSS.index('body{'))]
        self.assertIn('overflow-wrap:break-word', body)
        self.assertIn('a{overflow-wrap:anywhere', CSS)

    def test_single_record_is_not_pluralised(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='only', review_status='approved')])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('>1 record<', html)
            self.assertNotIn('1 records', html)

    def test_hostile_record_content_is_escaped(self):
        hostile = record(
            id='hostile',
            review_status='approved',
            title='<script>alert(1)</script>',
            summary='quote " and <img src=x onerror=alert(2)> and </article>',
            notes='<b>not markup</b>',
            sources=[{'url': 'javascript:alert(3)'}],
        )
        quoting = record(id='quoting', review_status='approved',
                         sources=[{'url': 'https://example.org/ok?a=1&b="><script>'}])
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [hostile, quoting])
            build(root)
            hostile_page = record_page(root, 'hostile')
            self.assertNotIn('<script>alert(1)</script>', hostile_page)
            self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;', hostile_page)
            start = hostile_page.index('<article')
            article = hostile_page[start:hostile_page.index('</article>', start)]
            self.assertNotIn('<img src=x', article)
            self.assertIn('&lt;img src=x onerror=alert(2)&gt;', article)
            self.assertNotIn('javascript:alert(3)', article)
            self.assertIn('No public source recorded.', article)
            self.assertNotIn('<b>not markup</b>', article)
            self.assertIn('&amp;b=&quot;&gt;&lt;script&gt;',
                          record_page(root, 'quoting'))

    def test_ai_assistance_labels_are_escaped(self):
        assisted = record(id='assisted', review_status='approved',
                          assisted_by=[{'tool': '<img src=x onerror=alert(1)>',
                                        'model': 'm<b>'}])
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [assisted])
            build(root)
            html = record_page(root, 'assisted')
            self.assertNotIn('<img src=x', html)
            self.assertIn('AI-assisted: &lt;img src=x onerror=alert(1)&gt; (m&lt;b&gt;)', html)

    def test_build_refuses_invalid_approved_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='bad', review_status='approved', summary='  ')])
            with self.assertRaises(ValueError) as caught:
                build(root)
            self.assertIn('bad.json', str(caught.exception))

    def test_broken_private_record_does_not_block_public_build(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='fine', review_status='approved'),
                record(id='Bad ID', visibility='private', review_status='approved'),
            ])
            build(root)
            self.assertTrue((root / 'site/index.html').exists())

    def test_topic_pages(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='health-one', review_status='approved', topics=['health', 'accessibility'],
                       title='Health record', captured_at='2026-11-29'),
                record(id='health-question', type='question', review_status='approved',
                       topics=['health'], question_status='open',
                       title='How should health data be governed?', captured_at='2026-11-28'),
                record(id='drupal-one', review_status='approved', topics=['drupal'],
                       title='Drupal record', captured_at='2026-11-20'),
            ])
            (root / 'config/topics.json').write_text(json.dumps({'topics': [
                {'id': 'health', 'label': 'Health',
                 'description': 'Health systems and clinical data.'},
                {'id': 'accessibility', 'label': 'Accessibility'},
                {'id': 'drupal', 'label': 'Drupal'},
                {'id': 'procurement', 'label': 'Procurement'}]}))

            build(root)
            index = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertIn('href="topics/index.html"', index)
            self.assertIn('href="topics/health.html"', index)
            self.assertIn('href="topics/accessibility.html"', index)
            self.assertIn('Health systems and clinical data.', index)
            self.assertIn('class="topic-grid"', index)
            self.assertIn('href="events/index.html"', index)

            topics_index = (root / 'site/topics/index.html').read_text(encoding='utf-8')
            self.assertIn('Health</a> — Health systems and clinical data. (2 records)',
                          topics_index)
            self.assertIn('../index.html', topics_index)

            health = (root / 'site/topics/health.html').read_text(encoding='utf-8')
            self.assertIn('<h2>Records in Health</h2>', health)
            self.assertIn('Health record', health)
            self.assertNotIn('Drupal record', health)
            self.assertIn('href="../index.html"', health)
            self.assertIn('<h2>Related subjects</h2>', health)
            self.assertIn('href="accessibility.html">Accessibility</a>', health)
            self.assertIn('<h2>Open questions</h2>', health)
            self.assertIn('How should health data be governed?', health)

            empty = (root / 'site/topics/procurement.html').read_text(encoding='utf-8')
            self.assertIn('<h2>Records in Procurement</h2>', empty)
            self.assertIn('No published records in this topic yet.', empty)
            self.assertIn('Propose a source', empty)
            self.assertIn('Procurement</a> (no records yet)', topics_index)

    def test_newest_first_within_type(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [
                record(id='older', review_status='approved', title='Older', captured_at='2026-01-01'),
                record(id='newer', review_status='approved', title='Newer', captured_at='2026-11-29'),
            ])
            build(root)
            html = (root / 'site/index.html').read_text(encoding='utf-8')
            self.assertLess(html.index('Newer'), html.index('Older'))

    def test_curated_related_topic_is_shown_when_it_has_no_records(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='health-one', review_status='approved',
                                   topics=['health'], title='Health record')])
            (root / 'config/topics.json').write_text(json.dumps({'topics': [
                {'id': 'health', 'label': 'Health',
                 'description': 'Health systems and clinical data.',
                 'related_topics': ['indigenous-data']},
                {'id': 'indigenous-data', 'label': 'Indigenous data',
                 'description': 'Indigenous rights and authority over data.'}]}))
            build(root)
            health = (root / 'site/topics/health.html').read_text(encoding='utf-8')
            self.assertIn('href="indigenous-data.html">Indigenous data</a>', health)
            self.assertIn('(no records yet)', health)
            page = (root / 'site/topics/indigenous-data.html').read_text(encoding='utf-8')
            self.assertIn('Indigenous rights and authority over data.', page)

    def test_notes_lists_are_rendered_as_lists(self):
        with tempfile.TemporaryDirectory() as d:
            root = node(d, [record(id='listed', review_status='approved',
                                   notes='Lead line:\n- first\n- second')])
            build(root)
            html = record_page(root, 'listed')
            self.assertIn('<p>Lead line:</p><ul><li>first</li><li>second</li></ul>', html)


class TestParagraphs(unittest.TestCase):
    """WCAG 1.3.1: a list written in notes must reach the page as a list."""

    def render(self, text):
        from core.model import paragraphs
        return paragraphs(text)

    def test_lead_line_then_items(self):
        self.assertEqual(self.render('Three groups:\n- Data\n- Evals'),
                         '<p>Three groups:</p><ul><li>Data</li><li>Evals</li></ul>')

    def test_items_only(self):
        self.assertEqual(self.render('- Data\n- Evals'),
                         '<ul><li>Data</li><li>Evals</li></ul>')

    def test_plain_paragraphs_are_unchanged(self):
        text = 'One line\nwith a soft break.\n\nA second block - with a dash.'
        self.assertEqual(self.render(text),
                         '<p>One line\nwith a soft break.</p>'
                         '<p>A second block - with a dash.</p>')

    def test_text_after_a_list_is_its_own_paragraph(self):
        self.assertEqual(self.render('Lead:\n- a\n- b\nAfter.\nMore.\n- c'),
                         '<p>Lead:</p><ul><li>a</li><li>b</li></ul>'
                         '<p>After.\nMore.</p><ul><li>c</li></ul>')

    def test_items_are_escaped_and_nothing_else_is_markdown(self):
        self.assertEqual(self.render('- <b>x</b> & "y"\n-not an item\n  - indented\n1. numbered'),
                         '<ul><li>&lt;b&gt;x&lt;/b&gt; &amp; &quot;y&quot;</li></ul>'
                         '<p>-not an item\n  - indented\n1. numbered</p>')

    def test_blank_blocks_are_dropped(self):
        self.assertEqual(self.render('\n\n- a\n\n   \n\n'), '<ul><li>a</li></ul>')
        self.assertEqual(self.render(''), '')

    def test_ordered_list_with_lead_line(self):
        self.assertEqual(self.render('Six principles:\n1. Everyone has it.\n2. Many benefit.'),
                         '<p>Six principles:</p>'
                         '<ol><li>Everyone has it.</li><li>Many benefit.</li></ol>')

    def test_ordered_list_only(self):
        self.assertEqual(self.render('1. Server\n2. Hosted\n3. Content'),
                         '<ol><li>Server</li><li>Hosted</li><li>Content</li></ol>')

    def test_ordered_items_are_escaped_and_lose_only_their_marker(self):
        self.assertEqual(self.render('1. <b>x</b> & "y"\n2. 10. stays text'),
                         '<ol><li>&lt;b&gt;x&lt;/b&gt; &amp; &quot;y&quot;</li>'
                         '<li>10. stays text</li></ol>')

    def test_a_list_resumed_after_prose_keeps_its_numbers(self):
        self.assertEqual(self.render('1. a\n2. b\nAside.\n3. c\n4. d'),
                         '<ol><li>a</li><li>b</li></ol><p>Aside.</p>'
                         '<ol start="3"><li>c</li><li>d</li></ol>')

    def test_one_entry_per_block_is_one_list(self):
        # As the exhibit and poster leads are written: a lead block, then an entry per block.
        self.assertEqual(self.render('Leads:\n\n1. SDSC.\n\n2. Transform <Health> & co.\n\nGaps.'),
                         '<p>Leads:</p><ol><li>SDSC.</li>'
                         '<li>Transform &lt;Health&gt; &amp; co.</li></ol><p>Gaps.</p>')
        # A trailing newline or an extra blank line does not break the list.
        self.assertEqual(self.render('3. c\n\n4. d\n'), '<ol start="3"><li>c</li><li>d</li></ol>')
        self.assertEqual(self.render('- a\n\n\n- b'), '<ul><li>a</li><li>b</li></ul>')
        # A block of more than one line does not join: its own lines decide.
        self.assertEqual(self.render('1. a\nmore\n\n2. b'), '<p>1. a\nmore</p><p>2. b</p>')

    def test_numbered_looking_prose_stays_a_paragraph(self):
        # One numbered line is not a list: a sentence can open with a year.
        self.assertEqual(self.render('2026. The forum met in Bangkok.'),
                         '<p>2026. The forum met in Bangkok.</p>')
        # Amid prose it stays inside the same paragraph.
        self.assertEqual(self.render('We met in\n2026. Then again.\nLater.'),
                         '<p>We met in\n2026. Then again.\nLater.</p>')
        # So does a numbered block on its own, and blocks whose numbers skip.
        self.assertEqual(self.render('Intro.\n\n1. Only one.\n\nOutro.'),
                         '<p>Intro.</p><p>1. Only one.</p><p>Outro.</p>')
        self.assertEqual(self.render('1. a\n\n3. b'), '<p>1. a</p><p>3. b</p>')
        # Numbers that skip or repeat would be renumbered by <ol>, so they stay text,
        # as do markers without a space, a ")" or non-ASCII digits.
        for text in ('1. a\n3. b', '1. a\n1. b', '1.a\n2.b', '1) a\n2) b', '๑. a\n๒. b'):
            self.assertEqual(self.render(text), f'<p>{text}</p>')


if __name__ == '__main__':
    unittest.main()
