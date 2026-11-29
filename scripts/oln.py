import argparse,json,sys,pathlib,datetime
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from core.build import ROOT,build,load,records,safe_url
p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
for cmd in ('build','preview','doctor','reflect'): sub.add_parser(cmd)
a=sub.add_parser('capture');a.add_argument('id');a.add_argument('url');a.add_argument('title');a.add_argument('--type',default='resource');a.add_argument('--topic',action='append',default=[])
a=sub.add_parser('approve');a.add_argument('id')
a=p.parse_args()
if a.cmd in ('build','preview'): build(preview=a.cmd=='preview')
elif a.cmd=='doctor':
    print('Approved:',len(records(ROOT)));print('Public candidates including approved:',len(records(ROOT,True)));print('Configured peers:',len(load(ROOT/'config/network.json')['peers']))
elif a.cmd=='capture':
    import re
    if not re.fullmatch('[a-z0-9][a-z0-9-]*',a.id) or not safe_url(a.url): p.error('Invalid ID or URL')
    f=ROOT/'knowledge'/f'{a.id}.json'
    with f.open('x') as out: json.dump(dict(id=a.id,title=a.title,type=a.type,summary='',topics=a.topic,visibility='public',review_status='pending',sources=[{'url':a.url}],evidence=[]),out,indent=2)
    print('Pending public candidate created. Review before approval; never capture private data here.')
elif a.cmd=='approve':
    matches=[f for f in (ROOT/'knowledge').rglob('*.json') if load(f).get('id')==a.id]
    if len(matches)!=1: p.error('Expected one matching record')
    f=matches[0];r=load(f)
    if r.get('visibility')!='public' or not r.get('summary','').strip(): p.error('Public visibility and nonempty summary required')
    if input('Confirm source, accuracy, licensing and public sharing review [yes/no]: ')!='yes': sys.exit(1)
    r['review_status']='approved';f.write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
elif a.cmd=='reflect':
    print('# Reflection draft: '+str(datetime.date.today()))
    for r in records(ROOT,True): print('\n## '+r['title']+'\nStatus: '+r['review_status']+'\n'+r.get('next_steps','Review and identify learning.'))
    print('\nThis is a review inventory, not a change-detection report or verified synthesis.')
