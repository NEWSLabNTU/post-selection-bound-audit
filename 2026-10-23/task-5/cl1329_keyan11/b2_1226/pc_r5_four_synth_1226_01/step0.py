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
for i,s in enumerate(pair(A/'DISPATCH_R5_FOUR_CHECKS_SYNTH_PC_20261226.md','5dd2878eba0313ed91473656b368e535e47bc564d059d8e373ee2a9efe9d1648','0d60bbae296f7d4a4691a84668a1f9f6fbb3f786328cb6f0f5b5922a8dcfef15'),1):print(i,s)
