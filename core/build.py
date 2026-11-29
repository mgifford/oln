import json, html, pathlib, shutil, re
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(p): return json.loads(p.read_text())
def esc(v): return html.escape(str(v),quote=True)
def safe_url(u): return isinstance(u,str) and urlsplit(u).scheme in ('http','https') and bool(urlsplit(u).hostname)
def records(root, preview=False):
    result=[]; ids=set()
    for p in sorted((root/'knowledge').rglob('*.json')):
        r=load(p)
        if r.get('visibility')!='public' or r.get('review_status') not in (('approved','pending') if preview else ('approved',)): continue
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*',r['id']) or r['id'] in ids: raise ValueError('Invalid or duplicate ID')
        ids.add(r['id'])
        for k in ('title','type','summary'): 
            if not isinstance(r[k],str): raise ValueError(k)
        fields=['id','type','title','summary','topics','relationship','next_steps','review_status']
        item={k:r[k] for k in fields if k in r}
        item['sources']=[{k:s[k] for k in ('url','position','revision') if k in s} for s in r.get('sources',[]) if safe_url(s.get('url'))]
        item['evidence']=[{k:e[k] for k in ('url','type','summary','limitations') if k in e} for e in r.get('evidence',[]) if isinstance(e,dict) and safe_url(e.get('url')) and e.get('visibility')=='public' and e.get('review_status')=='approved']
        result.append(item)
    return result

def build(root=ROOT,preview=False):
    cfg=load(root/'config/node.json'); out=root/('preview' if preview else 'site')
    if cfg['visibility']!='public': raise ValueError('Public build disabled for private node')
    rows=records(root,preview)
    if out.exists(): shutil.rmtree(out)
    out.mkdir()
    def write(name,data): (out/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    if not preview:
        write('resources.json',rows)
        write('federation.json',{'schema_version':1,'id':cfg['id'],'name':cfg['name'],'resources':'resources.json'})
    def count(n,one,many): return f'{n} {one if n==1 else many}'
    cards=[]
    for r in rows:
        links=''.join(f'<li><a href="{esc(s["url"])}">{esc(s["url"])}</a>{": "+esc(s["position"]) if s.get("position") else ""}</li>' for s in r['sources'])
        evidence=''.join(f'<li><a href="{esc(e["url"])}">{esc(e.get("type","Evidence"))}</a>: {esc(e.get("summary",""))} {esc(e.get("limitations",""))}</li>' for e in r['evidence'])
        meta=[f'Type: {esc(r["type"])}',f'Status: {esc(r["review_status"])}']
        if r.get('relationship'): meta.append(f'Relationship: {esc(r["relationship"])}')
        topics=f'<p>Topics: {esc(", ".join(r["topics"]))}</p>' if r.get('topics') else ''
        steps=f'<h4>Next steps</h4><p>{esc(r["next_steps"])}</p>' if r.get('next_steps') else ''
        cards.append(f'<article id="{esc(r["id"])}" data-type="{esc(r["type"])}"><h3>{esc(r["title"])}</h3><p class="meta">{". ".join(meta)}.</p><p>{esc(r["summary"])}</p>{topics}<h4>Sources and positions</h4><ul>{links}</ul><h4>Evidence</h4>{"<ul>"+evidence+"</ul>" if evidence else "<p>No evidence recorded.</p>"}{steps}</article>')
    options=''.join(f'<option>{esc(t)}</option>' for t in sorted({r['type'] for r in rows}))
    sep=' <span aria-hidden="true">|</span> '
    items=[] if preview else ['<a href="resources.json">Knowledge JSON</a>','<a href="federation.json">Federation manifest</a>']
    items.append(f'<a href="{esc(cfg.get("repository","https://github.com/mgifford/oln"))}/issues/new/choose">Propose a contribution</a>')
    nav=sep.join(items)
    (out/'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{esc(cfg['description'])}"><link rel="icon" href="data:,"><title>{esc(cfg['name'])}</title><style>body{{font:1.1rem/1.6 system-ui;max-width:78ch;margin:auto;padding:1rem;color-scheme:light dark;background:Canvas;color:CanvasText}}a{{overflow-wrap:anywhere;color:LinkText}}:focus-visible{{outline:3px solid;outline-offset:3px}}article{{border-block-start:1px solid;padding-block:1rem}}.meta{{font-size:1rem}}input,select{{font:inherit;max-width:100%}}[hidden]{{display:none}}</style></head><body><a href="#main">Skip to content</a><header><h1>{esc(cfg['name'])}</h1><p>{esc(cfg['description'])}</p><p>{'Local preview: includes pending public candidates. Do not publish.' if preview else 'Reviewed public knowledge. Open questions are not established findings.'}</p><nav>{nav}</nav></header><main id="main" tabindex="-1"><h2>Knowledge library</h2><div id="filters" hidden><label for="search">Search</label> <input id="search" type="search"><p><label for="kind">Knowledge type</label> <select id="kind"><option value="">All</option>{options}</select></p></div><p id="count" role="status">{count(len(rows),'record','records')}</p>{''.join(cards)}</main><script>const q=document.querySelector('#search'),k=document.querySelector('#kind');document.querySelector('#filters').hidden=false;function filter(){{let n=0;document.querySelectorAll('article').forEach(a=>{{a.hidden=!(a.textContent.toLowerCase().includes(q.value.toLowerCase())&&(!k.value||a.dataset.type===k.value));if(!a.hidden)n++}});document.querySelector('#count').textContent=n+(n===1?' matching record':' matching records')}}q.addEventListener('input',filter);k.addEventListener('change',filter)</script></body></html>''')
if __name__=='__main__': build()
