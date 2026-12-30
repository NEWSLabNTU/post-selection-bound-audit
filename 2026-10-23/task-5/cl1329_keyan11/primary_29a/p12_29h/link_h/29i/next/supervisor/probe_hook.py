from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3390": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "3409": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/audit_child.py",
  "140be58b6d9c200181addf94e0b60dd782b417c756464dceb30be81300dec9b9"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for n in (3390,3404,3409,3319):raw(n)
import supervise_p12 as s
real=s.meter.after_wait
seen=[]
def once(report,code):
    seen.append(code)
    return real(report,code)
s.meter.after_wait=once
r=s.supervise('Wayformer',D/'audit_child.py')
print('First receipt',r)
ck('late admin output blocked by WF_WRITE after owner returned',r['worker_exit'],73)
ck('no usable stage forwarded',r['stages'],{})
ck('terminal',r['terminal'],'incomplete')
ck('one waited exit',seen,[73])
for n in (3390,3404,3409,3319):raw(n)
print('RESULT: PASS')
