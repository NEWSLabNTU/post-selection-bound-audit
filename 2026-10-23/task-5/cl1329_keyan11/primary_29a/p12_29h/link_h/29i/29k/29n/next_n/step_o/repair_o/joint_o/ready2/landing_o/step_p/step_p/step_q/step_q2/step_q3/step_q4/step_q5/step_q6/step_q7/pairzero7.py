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
 "5248": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/zero_q7.txt",
  "20a0d9480bd5be6d52339e78578fce9d2bcae6fbd7ceea3f68a065fe96698d3c"
 ],
 "5252": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/bookzero7.txt",
  "bebdac8e43718adaf1367e6c6aa7178b2ed2a2a352af7aa427c7c5e60b72a2d3"
 ],
 "5261": [
  "cl_mainline_coord_resume_20261226/takeover/ND_TWO_BYTES_29Q7.md",
  "70b613aa07fa3ff39f68102b1f68d9b0d23225ddef08d8e6929a04ec4ace2156"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_TWO_BYTES_29Q7.txt",
  "b42696868548f590e88d0c93a72e0ced583cda7561a59e19ec9fba7774edc274"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
d=pair(T/ref['5261'][0],ref['5261'][1],ref['5262'][1])
for i in (5252,5248):ck('previous zero '+str(i),raw(i)[-1],'exit observed 0 expected 0')
for n,l in enumerate(d,1):print(n,l)
print('RESULT: PASS')
