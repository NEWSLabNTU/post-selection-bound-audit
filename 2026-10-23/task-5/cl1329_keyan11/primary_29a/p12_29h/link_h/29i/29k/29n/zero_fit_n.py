from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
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
p=A/'P12_FIT_AND_DEV08_ISSUER_29N.md'
lines=pair(p,'2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853','4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221')
print('administrative instructions')
for i,s in enumerate(lines,1):
    if s.startswith('```claims'): break
    print(i,s)
print('RESULT: PASS')
