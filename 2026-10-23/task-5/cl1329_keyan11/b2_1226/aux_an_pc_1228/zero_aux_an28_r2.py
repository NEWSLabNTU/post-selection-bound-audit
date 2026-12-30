from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md','1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba','511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c')

import re
own=read(A/'OWNER_1308_20261226.txt','e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c')
aux=read(A/'records/owner_aux_matrix28.json','1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b')
for what,t in [('role',own),('scope',aux)]:
    for j,s in enumerate(t,1):
        if re.search(r'统筹|主表|辅助|授权|总表|分工|委托|01a2ba70|01a2b0bf',s) and not re.search(r'[/\\]|受限|私件|[0-9][.][0-9]|密钥',s):print(what,j,s[:182])
for i,s in enumerate(doc,1):
    if s.startswith(chr(96)*3+'claims'): break
    if not re.search(r'(/home/|/mnt/|private/|private\\|/restricted|\\restricted)',s,re.I):print(i,re.sub('[a-f0-9]{64}','<h>',s))
for s in doc[i:]:
    if re.search(r'Dense|[\\/]private|受限|[\\/]restricted|/home/|/mnt/|trace.cuts|MTR|donor|heldout|sealed',s,re.I):
        print(s[:6],'omitted from index')
    else: print(re.sub('[a-f0-9]{64}','<h>',s)[:200])
