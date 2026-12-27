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
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md','c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7','592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc')
for i,s in enumerate(doc,1): print(i,s)
