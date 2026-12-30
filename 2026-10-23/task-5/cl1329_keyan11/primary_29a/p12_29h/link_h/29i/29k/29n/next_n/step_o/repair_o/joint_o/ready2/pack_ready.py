from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[11]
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
ref={
 "4571": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "4594": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/SCOPE_READY2.txt",
  "6cf9abd2be4ed185d388126df51d271a4f86926f6dccf2bebdbf2a9f0d09c79c"
 ],
 "4595": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/loader_body.py",
  "34f8a31718e8c95ae59bb6e365dad4427f5a8f7e87f33642c7e8db7cf6dbf7bb"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import base64
raw(4594)
bill=raw(4571)
raw(4595)
body=(D/'loader_body.py').read_bytes()
pins=[]
sources=[]
for n,i in enumerate((6282,6281,6294),1):
    raw(i)
    path,h=ref[str(i)]
    ck('bill '+str(i),bill[n].split('\t'),['outside_worker_package',path,h])
    b=(T/path).read_bytes()
    ck('source at assembly',hashlib.sha256(b).hexdigest(),h)
    pins.append((path,len(b),h))
    sources.append(base64.b64encode(b).decode('ascii'))
image=body+b'\n_BILL='+repr(tuple(pins)).encode('ascii')+b'\n_MEMBERS='+repr(tuple(sources)).encode('ascii')+b'\n'
out=D/'parent_inproc.py'
with out.open('xb') as f:f.write(image)
ck('image readback',out.read_bytes()==image,True)
for k in ref:raw(k)
print('source bytes',sum(k[1] for k in pins),'controller image bytes',len(image))
print('image SHA256',hashlib.sha256(image).hexdigest())
print('RESULT: PASS')
