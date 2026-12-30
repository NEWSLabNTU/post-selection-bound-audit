from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
ref={
 "3205": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/HANDOFF_LINK_29H.md",
  "ee7c8f9c1a56a561d0971d531c69a8b563b3e7ba251042e7a4b331213c144c33"
 ],
 "3206": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/CLAIMS_HANDOFF_LINK_29H.txt",
  "cc19321f52422d26484dd4cd3fd705a3ca71901c51cfbb8320c423a44d87280f"
 ],
 "3258": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_worlds.txt",
  "1436e21fdc3d3be23efc3526413a951c9ec6cceac81abee76ff8dd3d60f92ef4"
 ],
 "3265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_chain.txt",
  "c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9"
 ],
 "3283": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_ab_i.txt",
  "5ec1f8e566943b6360c1c098f0451c701c7a1e43db6dd10deae89ab040d3811c"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3361": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/records/verify_packets_r2.txt",
  "039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import ast
root=T/'cl1329_keyan11'
b=root/'mechanism_common_r16_synth_1228'
p=root/'primary_29a'
def log(i,f):
    data=f.read_bytes()
    print('mapped',i,f.relative_to(T).as_posix(),hashlib.sha256(data).hexdigest())
    return data.decode('utf-8-sig').splitlines()
for n,(folder,stem) in enumerate(((b,'R16_READBACK_28B'),(b/'student_28c','STUDENT_28C'),(p,'P12_29A'),(p/'shared','SHARED_29A'),(p/'block_29g','BLOCK_29G'),(p/'plane_29d_r2','PLANE_29D_r2'))):
    i=3450+n*2
    f=folder/('HANDOFF_'+stem+'.md')
    h=f.with_name('CLAIMS_'+f.stem+'.txt')
    ck('adjacent '+h.name,h.is_file(),True)
    rr=log(i+1,h)
    ck('tail',rr[-1],'RESULT: PASS')
    ck('draft',rr[1],'draft sha256 after fill: '+hashlib.sha256(f.read_bytes()).hexdigest())
    for j,s in enumerate(log(i,f),1): print(i,j,s)
for i,f in enumerate((b/'accept16.py',b/'account16.py',b/'oracle16.py',b/'student_28c/check28c.py'),3462):
    for j,s in enumerate(log(i,f),1):print(i,j,s)
for j,s in enumerate(doc(3205),1):print(3205,j,s)
for i in (3258,3265,3283,3325,3361):
    lines=raw(i)
    print('prior',i,len(lines),lines[-3:])
print('RESULT: PASS')
