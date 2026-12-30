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
doc=pair(A/'DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md','5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde','14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f')
schedule=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')

import re
for i,s in enumerate(doc,1):
    if s.startswith(chr(96)*3+'claims'): break
    if not re.search(r'(/home/|/mnt/|private/|private\\|/restricted|\\restricted)',s,re.I):print(i,re.sub('[a-f0-9]{64}','<h>',s))
for s in doc[i:]:
    if re.search(r'Dense|[\\/]private|受限|[\\/]restricted|/home/|/mnt/|trace.cuts|MTR|donor',s,re.I):
        print(s[:6],'omitted from index')
    else: print(re.sub('[a-f0-9]{64}','<h>',s)[:200])
