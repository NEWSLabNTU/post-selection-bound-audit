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
doc=pair(A/'BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md','71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4','786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032')

import re
for i,s in enumerate(doc,1):
    if s.startswith(chr(96)*3+'claims'): break
    if not re.search(r'(/home/|/mnt/|private/|private\\|/restricted|\\restricted)',s,re.I):print(i,re.sub('[a-f0-9]{64}','<h>',s))
for s in doc[i:]:
    if re.search(r'Dense|[\\/]private|受限|[\\/]restricted|/home/|/mnt/|trace.cuts|MTR|donor|heldout|sealed',s,re.I):
        print(s[:6],'omitted from index')
    else: print(re.sub('[a-f0-9]{64}','<h>',s)[:200])
