"""PC evidence reconciliation and in-memory fault probes only. No job or model entry."""
import ast, copy, hashlib, json, re, runpy
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
H=lambda b:hashlib.sha256(b).hexdigest()
def require(v,why):
    if not v:raise ValueError(why)
def load(f,h):
    raw=f.read_bytes()
    require(H(raw)==h,f.name)
    return raw
INDEX='e5f720facd8ae5ec68ad24eb5da7e20c1fef86efd4359cd21b3c8d3b37a7dc10'
SCOPE='ccdd958f4f426d03f443d4a73ea095c7a7317a330060a12c0bf3efa7fdedb055'
M='9c129022c8efc64fdec53c80ea6dea758677f36a49d54bef987a8fcd2a0df666'
load(D/'manifest13.py',M)
m=runpy.run_path(str(D/'manifest13.py'))
idx=json.loads(load(D/'INDEX13.json',INDEX))
ref=m['encode'](m['build'](idx['pc_reviewed_at'],SCOPE))
def verify(obj):
    require(m['encode'](obj)==ref,'different from pinned sources')
verify(idx)
for n,h in idx['superseded_not_adopted'].items():load(D.parent/n,h)
f={n:h for e in idx['items'] for n,h in e['evidence'].items()}
def raw(s):
    n,=[n for n in f if n.endswith('/'+s)]
    return load(T/n,f[n])
for i,x in enumerate(idx['items'],1):
    a=dict(x)
    digest=a.pop('entry_sha256')
    require(H(m['encode'](a))==digest and a['item']==i and a['evidence'] and
            a['pc_reviewed_at']==idx['pc_reviewed_at'],'entry')
    print(i,a['name'],len(a['evidence']),digest)
locks=next(ast.literal_eval(a.value) for a in ast.parse(raw('joint_lf/forward142.py')).body if isinstance(a,ast.Assign) and a.targets[0].id=='LOCKS')
models=json.loads(raw('models.review.json'))
end=raw('terminal08.json')
require(H(end)==models['terminal08']['sha256'],'terminal')
cps=models['checkpoints'].copy()
require('20261008' not in cps and json.loads(end)['terminal_state']=='finished','terminal role')
cps['20261008']=json.loads(end)
seed_order=[20261006,20261007,20261008]
require(sorted(locks)==seed_order==[r['system'] for r in idx['first_receipts']],'seed coverage')
require(all(len(set(x))==3 for x in zip(*locks.values())),'reused lock')
def match(s,row,launch,cp):
    require(row['system']==launch['seed']==cp.get('seed',s)==s and
            row['checkpoint_epoch']==cp['epoch']==150 and row['checkpoint']==cp['sha256']==locks[s][1]
            and launch['sha256']==locks[s][0] and launch['path'].endswith('/%s.json'%s)
            and ('/formal-s%s-v1/checkpoints/epoch=150-'%s) in cp['path'],'seed/weight')
records=['s20261006_formal_first_readback/formal_gpu.json','S07_FORMAL_AVAILABLE_BINDINGS_20261205.json','S08_STATUS_20261205_03_RAW.txt']
for seed,r,record in zip(seed_order,idx['first_receipts'],records):
    match(seed,r,models['launch'][str(seed)],cps[str(seed)])
    require(set(re.findall(r'MIG-[a-f0-9-]{36}',raw(record).decode()))=={idx['source_identity']['PIN142']['mig_uuid']},'dev MIG')
require(raw('6366_10.4.42.241/stdout.txt').splitlines()[37].count(b'f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8')==1,'origin')
for loc,i in [('6366_10.4.42.241/stdout.txt',16),('6281_10.4.42.243/stdout.txt',24)]:
    require(idx['source_identity']['IDENT'].encode() in raw(loc).splitlines()[i-1],'projection')
print('Three E150 locks and registered MIG agree. PC records only. No fresh model verification.')
def negative(tag,fn,*args):
    try:fn(*args)
    except ValueError:
        print('rejected',tag)
        return
    raise RuntimeError(tag)
for field,v in [('signed_at','2026-12-22T10:00:00+08:00'),('truth_join',True),('permit',True),
                ('pc_reviewed_at','2026-12-21T12:00:00+08:00'),('items',idx['items'][:-1])]:
    negative(field,verify,dict(idx,**{field:v}))
bad=copy.deepcopy(idx)
bad['items'][9]['evidence'].popitem()
negative('omitted item10 evidence',verify,bad)
for old in idx['nonoperative_versions']:
    bad=copy.deepcopy(idx)
    bad['selected_role_map'][old['target']]=old['old']
    negative(old['target'],verify,bad)
for i,s in enumerate(seed_order):
    negative('wrong seed for '+str(s),match,s,idx['first_receipts'][i],models['launch'][str(s)],cps[str(seed_order[(i+1)%3])])
print('PC verification complete',INDEX)
