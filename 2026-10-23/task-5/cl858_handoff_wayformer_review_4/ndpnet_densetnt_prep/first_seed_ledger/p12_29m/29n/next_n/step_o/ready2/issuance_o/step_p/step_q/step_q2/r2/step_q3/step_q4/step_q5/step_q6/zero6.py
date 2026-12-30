from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[16]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def read(p,pin):
    raw=p.read_bytes()
    eq(p.name,h(raw),pin)
    return raw
def pair(p,q):
    text=q.read_text(encoding='utf-8-sig').splitlines()
    eq(q.name,text[-1],'RESULT: PASS')
    eq('filled',text[1],'draft sha256 after fill: '+h(p.read_bytes()))
def ref(p,i):
    r,=[l for l in p.read_text(encoding='utf-8-sig').splitlines() if l.startswith('C%d | sha | '%i)]
    _,_,name,pin=r.split(' | ')
    x=T/name[3:]
    read(x,pin)
    print(r)
    return x
import json
A=T/'cl_mainline_coord_resume_20261226/takeover'
a=A/'P12_REAL_ADMISSION_29Q6.md'
b=A/'CLAIMS_P12_REAL_ADMISSION_29Q6.txt'
read(b,'d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1')
read(a,'679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b')
pair(a,b)
p={i:ref(a,i) for i in (7012,7013,7014,7015,7788,7789,7787,7786,7749,7750,7751,7672,7554,7555,7296,7297,7715,7717,7752)}
for i in (7788,7749,7554,7296):pair(p[i],p[i+1])
read(D/'PLAN6.txt','4cacbfd73c1473d0e75de03a5dadb30f725b57e85c176a7dcfbe3845ee4d5c1d')
read(D/'stage6.ps1','98f250393d8749563dd863e7dbd1b935241dc9f53179236d65efef183752d2d6')
eq('stage',(D/'records/stage6.txt').read_text(encoding='utf8').splitlines()[-1],'RESULT: PASS')
m=p[7788]
q3=D.parents[2]
q4=D.parents[1]
r=q3.parent/'HANDOFF_ND_JOINT_R2.md'
read(r,'fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544')
z=q3/'records/zero3.txt'
read(z,'a03215c21b88226c71029b59e866561915fa2c2a52274ab5edd157816b9653fe')
src=dict(port=p[7786],issue=p[7752],owner=p[7717],first=ref(m,1555),pair=ref(m,709),
    issuer=ref(r,7405),U=ref(m,7310),P=ref(m,1606),M=ref(m,7406),
    bill=ref(r,1211),table=ref(z,5110),loader=ref(r,710),phase=q3/'phase.py',side=ref(p[7788],7712))
src['side']=ref(src['side'],8005)
for i in (1249,6714,1575,7308,1606,7595):ref(m,i)
read(src['phase'],'df542e45da8c18898dfd314c7f72ed2c6fe30e4d7dc5731a5a56aaa9ce79775b')
ref(z,3895)
out={k:[str(v.relative_to(T)),h(v.read_bytes())] for k,v in src.items()}
with (D/'ordinary.json').open('xb') as f:f.write(json.dumps(out,sort_keys=True,indent=1).encode())
print('ordinary',h((D/'ordinary.json').read_bytes()))
print('three helper bytes',sum(src[k].stat().st_size for k in ('U','P','M')))
print('RESULT: PASS')
