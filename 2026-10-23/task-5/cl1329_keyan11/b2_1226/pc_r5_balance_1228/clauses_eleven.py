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
doc=pair(A/'DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.md','e191fa3415f7b67c1842886eed551623ff5762696c7c3ddcf7ecfac1c41bdd7d','e051d5dc78d6316e8c2a2d7af952ec0c71315c382fbf5e50c57e65f363add1d5')
b={int(l.split(' | ')[0][1:]):(T/l.split(' | ')[2][3:],l.split(' | ')[3]) for l in doc if ' | sha | ' in l}
for k,ix in [(1804,list(range(59,76))+[88,89,90,91,99]),(2793,[41,43,45,47])]:
    v=read(*b[k])
    for i in ix: print(k,i,v[i-1] if i<=len(v) else 'end')
