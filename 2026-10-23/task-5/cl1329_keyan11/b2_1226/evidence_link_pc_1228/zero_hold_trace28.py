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
doc=pair(A/'CUSTODY_AND_ROOT_CONTINUE_20261228.md','20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b','8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce')

import re
for i,s in enumerate(doc,1):
    if s.startswith(chr(96)*3+'claims'): break
    if not re.search(r'(/home/|/mnt/|private/|private\\|/restricted|\\restricted)',s,re.I):print(i,re.sub('[a-f0-9]{64}','<h>',s))
for s in doc[i:]:
    if re.search(r'Dense|[\\/]private|受限|[\\/]restricted|/home/|/mnt/|trace.cuts|MTR|donor|heldout|sealed',s,re.I):
        print(s[:6],'omitted from index')
    else: print(re.sub('[a-f0-9]{64}','<h>',s)[:200])
