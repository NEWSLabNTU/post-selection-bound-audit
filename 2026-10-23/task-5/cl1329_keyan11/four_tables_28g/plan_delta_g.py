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

import difflib
a=read(D/'PLAN_G_WF.md','4bc17895e180fc64b7db4b83abcef3dfbd72811571365008a42ecd42ae100417')
b=read(D/'PLAN_G_WF_HEADER.md','4f8cd5bd3c3ac06fa6b2d2a4d5a2318d22b7f83b1b8a8275fbd93f3a2249af02')
for ln in difflib.unified_diff(a,b,fromfile='PLAN_G_WF.md',tofile='PLAN_G_WF_HEADER.md',n=0,lineterm=''):print(ln)
ck('only line',[i for i,(x,y) in enumerate(zip(a,b),1) if x!=y],[18])
ck('exact bytes',(D/'PLAN_G_WF_HEADER.md').read_bytes()==(D/'PLAN_G_WF.md').read_bytes().replace(a[17].encode(),(a[17][:-1]+' [C935][C1800]|').encode(),1),True)
ck('retained claims',sum(' | sha | ' in s for s in b),48)
read(D/'CLAIMS_PLAN_G_WF.txt','9e0944c5a6cc93b237be76ef3d62ed911c3b9c4c323ef1b683cbe1c3d8980168')
for p,h in [["request28g_wf.sh","ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"],["receive_g_wf.py","7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"],["check_g_wf.py","6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"],["synthetic_g_wf.py","5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c"],["records/pack_g_wf.txt","a3c83975b8136be9c8ae632a699de2ad2dcc1ff9dd83f18e8f5a38a4bcebafec"],["gate_g.py","43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"]]:read(D/p,h)
print('RESULT: PASS')
