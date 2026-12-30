from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
name='OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228'
expected='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
r=src(t/('CLAIMS_'+name+'.txt'),'1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4')
ck('terminal',r.strip().splitlines()[-1],'RESULT: PASS')
ck('original digest in receipt',expected in r.lower(),True)
paper=src(t/(name+'.md'),expected)
import json,re,stat
bound={}
scope=set("C13 C1800 C1816 C1922 C1996 C2310 C2591 C2592 C27 C2834 C3000 C3025 C3030 C3031 C3073 C3078 C3079".split())
for ln in paper.splitlines():
    if ' | sha | T5\\' not in ln: continue
    cid,typ,path,h=ln.split(' | ')
    ck(cid+' original receipt',any(k.startswith(cid+' sha ') and 'expected '+h in k and 'observed '+h in k and k.endswith('MATCH') for k in r.splitlines()),True)
    if cid in scope:
        p=Path(path[3:])
        data=p.read_bytes()
        ck(cid+' named admin content',hashlib.sha256(data).hexdigest(),h)
        bound[cid]=(p,data,h)
ck('scope',sorted(bound),sorted(scope))
for v,u in [('C3030','C3031'),('C2591','C2592')]:
    note=bound[u][1].decode('utf-8-sig')
    ck(v+' pair',note.strip().splitlines()[-1]=='RESULT: PASS' and bound[v][2] in note,True)
ck('prior handoff index includes same references',bound['C3025'][2] in bound['C2834'][1].decode('utf-8-sig'),True)
from pathlib import Path
import json,sys,hashlib,stat,re,importlib.util
pr=Path(__file__).resolve().parent
pub=Path("cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228")
def module(n,p,expect):
    if hashlib.sha256(p.read_bytes()).hexdigest()!=expect: raise ValueError("module")
    spec=importlib.util.spec_from_file_location(n,p)
    use=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(use)
    return use
L=module("links",pub/"links.py","93aabd7516c7718387de2cfb8624d2ac0e8019a0ec6f366e8ada901709ad0af5")
ref=(pr/"reference28.json").read_bytes()
refpin=(pr/"records/reference28.sha").read_text().strip()
job=L.Local(ref,refpin)
a=L.parse(ref,65536)

import os
root=Path.cwd().resolve()
meta=json.loads((pr/'code.json').read_bytes())
raw=Path(meta['pc24.py']['file']).read_bytes()
ck('producer pc24 unchanged',L.sha(raw),meta['pc24.py']['pin'])
def pre(p):
    rel=p.relative_to(root); parent=root
    for part in rel.parts:
        parent/=part
        if getattr(parent.lstat(),'st_file_attributes',0)&1024:raise ValueError('reparse')
    st=p.lstat()
    if not (stat.S_ISREG(st.st_mode) and st.st_nlink==1 and 0<st.st_size<=1048576):raise ValueError('nonunique')
    return st
K=Path(meta['pc24.py']['file']).parent.parent
base=K/'event30'
names=['issue.json','transport-draft.json','start241.json']
ps=[base/k for k in names]
u=[pre(p) for p in ps]
ck('unique named objects',len({(v.st_dev,v.st_ino) for v in u}),3)
ck('J prior handoff equals already acknowledged GO',a['go'],'8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8')
def readone(i,expected):
    with ps[i].open('rb') as data:
        if not os.path.samestat(u[i],os.fstat(data.fileno())):raise ValueError('identity')
        b=data.read(u[i].st_size+1)
        after=os.fstat(data.fileno())
    ck(names[i]+' stable',os.path.samestat(after,pre(ps[i])) and after.st_mtime_ns==u[i].st_mtime_ns and len(b)==u[i].st_size,True)
    ck(names[i]+' pinned',L.sha(b),expected)
    return b
j=readone(0,a['go'])
gh=L.parse(j,65536,True)['grant']
ck('grant B same',gh,'0f44d064c0276b041fc1a544f438e7f734fab67904532c6ac8179b2f1dc88c3b')
g=readone(1,gh)
v=readone(2,L.parse(g,1048576,True)['facts']['241'])
s=job.deployment(j,g,v)
for k in L.SEEDS:ck('station image '+k,s[k]['image'],'START_BOUND')
ck('reader pin vs job',L.parse(j,65536)['reader'],a['reader'])
ck('startup callback set type',type(L.parse(v,1048576)['callbacks']) is dict,True)
with (pr/'deploy28.json').open('xb') as fd:fd.write(L.wire(dict(config=job._cfg,reference=refpin,grant=gh,actual=L.sha(v))))
print('LOCAL_MATCH. Three unique signed-out administrative records tied to expected program version and live event.')
