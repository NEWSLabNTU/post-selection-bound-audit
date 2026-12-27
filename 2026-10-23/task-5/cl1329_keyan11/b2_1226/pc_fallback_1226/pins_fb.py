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
doc=pair(A/'DISPATCH_FALLBACK_PC_20261226.md','c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1','0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07')

r={}
for item in doc[23:43]:
    key,ty,f,h=item.split(' | ')
    p=T/f[3:]
    ck(key+' bound',hashlib.sha256(p.read_bytes()).hexdigest(),h)
    r[key]=(p,h)
for m,n in (('C01','C02'),('C09','C10'),('C11','C12')):
    data=r[n][0].read_text(encoding='utf-8-sig').splitlines()
    ck(n+' tail',data[-1],'RESULT: PASS')
    ck(n+' binding',data[1],'draft sha256 after fill: '+r[m][1])

for k in ('C01','C07','C06','C14','C15','C16'):
    for j,line in enumerate(r[k][0].read_text(encoding='utf-8-sig').splitlines(),1):
        if k=='C06' and not (j in (163,165,169) or line.startswith(('C150 |','C152 |','C156 |'))):continue
        if k!='C06' and line.startswith(chr(96)*3+'claims'):break
        print(k,j,line)
