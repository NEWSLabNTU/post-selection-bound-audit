from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

for p,h,c in [["cl_mainline_coord_resume_20261226/takeover/MATCH_WF_SEED_BEFORE_28G.md","f0ba711f42b250b4d69058ed803c4a0dc838f7673fb8fcc2494f1dfa4f965759","ccb1997d183814046f9f768ddb5af5fddf03635cd958bfa06442ceeadc3688a8"],["cl1328_wf_origin/womd_schema_28g/HANDOFF_WF_SCORED_SCHEMA_28G.md","0cda7e41d38c935f2f1b1cc6d0ac73d0eb220956d726f56c5f3e1f0afeecf1a5","1b86cfa69b7ef6a5d7d7ac3bbc40441d667d02a839b4976c1297271da7c56ebb"]]:
    doc=pair(T/p,h,c)
    for i,s in enumerate(doc,1):
        if s.startswith('```claims'):break
        print('order' if p.startswith('cl_mainline') else 'schema',i,s)
print('RESULT: PASS')
