from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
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
 "5247": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/zero_q7.py",
  "ab9bcae05f8837ea980bf6bdf0c2207120cd7c5720b0f5d30af19c753d314590"
 ],
 "5248": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/zero_q7.txt",
  "20a0d9480bd5be6d52339e78578fce9d2bcae6fbd7ceea3f68a065fe96698d3c"
 ],
 "5249": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "5250": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_29Q7.txt",
  "896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
d=pair(T/ref['5249'][0],ref['5249'][1],ref['5250'][1])
raw(5247)
log=raw(5248)
ck('scope zero finished',log[-1],'exit observed 0 expected 0')
for n,l in enumerate(d,1):print(n,l)
print('RESULT: PASS')
