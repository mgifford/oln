import unittest,tempfile,pathlib,json,shutil
from core.build import ROOT,build
class TestBuild(unittest.TestCase):
    def test_exports(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            for name in ('config','knowledge'): shutil.copytree(ROOT/name,root/name)
            for id,vis,status in [('private-sentinel','private','approved'),('pending-sentinel','public','pending')]:
                (root/'knowledge'/f'{id}.json').write_text(json.dumps(dict(id=id,title=id,type='lesson',summary=id,visibility=vis,review_status=status)))
            build(root);build(root,True)
            for f in (root/'site').iterdir():
                self.assertNotIn('private-sentinel',f.read_text());self.assertNotIn('pending-sentinel',f.read_text())
            self.assertIn('pending-sentinel',(root/'preview/index.html').read_text());self.assertNotIn('private-sentinel',(root/'preview/index.html').read_text())
            self.assertFalse((root/'preview/federation.json').exists())
    def test_rendered_markup(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            for name in ('config','knowledge'): shutil.copytree(ROOT/name,root/name)
            for p in (root/'knowledge').glob('*.json'): p.unlink()
            rec=dict(id='only-one',title='Only one',type='lesson',summary='Single record.',topics=[],visibility='public',review_status='approved',sources=[{'url':'https://example.org/a'}])
            (root/'knowledge/only-one.json').write_text(json.dumps(rec))
            build(root)
            html=(root/'site/index.html').read_text()
            self.assertIn('1 record<',html);self.assertNotIn('1 records',html)
            self.assertIn('tabindex="-1"',html)
            article=html[html.index('<article'):html.index('</article>')]
            self.assertIn('Type: lesson. Status: approved.',article)
            self.assertNotIn('Relationship',article);self.assertNotIn('|',article)
            self.assertNotIn(': </li>',html)
            self.assertIn('<span aria-hidden="true">|</span>',html)
