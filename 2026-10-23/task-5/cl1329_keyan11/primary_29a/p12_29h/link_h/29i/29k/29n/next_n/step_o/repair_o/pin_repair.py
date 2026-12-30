from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[9]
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
 "4507": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/admission_o.py",
  "a08f1e2988ab38b8cdad2d01934a92d59b0ab0c7781fa46ee97a3b51f8ce2ea4"
 ],
 "4508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_a_first.txt",
  "0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb"
 ],
 "4511": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_diag_a.txt",
  "997bc77517349c6553dec36fd40e7e38fe51a53aeb09791f46b071b9fe947d8d"
 ],
 "4526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/writer_repair_o.js",
  "61d10b2a1fd91030c0453968f3971e4ab1d1b1ae1c6ac6e36fa3dd5e7a712491"
 ],
 "4532": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/first.txt",
  "0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb"
 ],
 "4533": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/diagnostic.txt",
  "997bc77517349c6553dec36fd40e7e38fe51a53aeb09791f46b071b9fe947d8d"
 ],
 "4534": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/PRECHECK_SCOPE.txt",
  "28e9842afdbeb3f66c8f24ea15d43661676bfd712febe1cc00853b5af37c86c4"
 ],
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
from difflib import unified_diff
raw(4526)
raw(4534)
orig,now=raw(4507),raw(4535)
for before,after in ((4508,4532),(4511,4533)):
    raw(before)
    raw(after)
    ck('same as original '+str(before),ref[str(after)][1],ref[str(before)][1])
delta='\n'.join(unified_diff(orig,now,fromfile='preflight/admission_o.py',tofile='repair_o/preflight_o.py',lineterm=''))+'\n'
print(delta)
with (R/'candidate.diff').open('xb') as f:f.write(delta.encode())
ck('saved diff',(R/'candidate.diff').read_bytes()==delta.encode(),True)
print('candidate.diff',hashlib.sha256(delta.encode()).hexdigest())
for i in (4507,4526,4535,4534):raw(i)
print('RESULT: PASS')
