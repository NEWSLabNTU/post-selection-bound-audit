from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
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
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7596": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.txt",
  "f5ec4a4660136c58e7a7f23ee513488fca85bbaf80b6274f6818baeb556323ef"
 ],
 "7628": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.py",
  "91e7e44fff26dcfe6c3dfff6580e93cb6f92d7ec084459e02d7becf95a655ecf"
 ],
 "7670": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/HANDOFF_Q4.md",
  "c9d22143b72f302f81621681873ec95c55d5d160ed2594c2b3b6d94539a9eb17"
 ],
 "7671": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_Q4.txt",
  "dbcef21392bfba60a21c6ce26cda88b56ba4218ba0a072ee02d89a3851ce1b8f"
 ],
 "7672": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CALL_Q4.txt",
  "16545d1d1fba43d4a5818198f614fcd3534029bf300f60a47bcb35275e490d5b"
 ],
 "7673": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/issue_q4.py",
  "6b23774ce231c5e56b7938df918b4a5075b3dc145a120a1d7b80401d4a2b77d7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import shutil,sys
pair(T/ref['7670'][0],ref['7670'][1],ref['7671'][1])
raw(7672)
for i in (7673,7595,7628,7596):
    for n,s in enumerate(raw(i),1):
        if i==7628 or i==7673 and 163<=n<=178 or i==7595 and (45<=n<=59 or 251<=n<=270) or i==7596 and n<=8:
            print(i,n,s)
print('python',sys.version,sys.executable,shutil.which('py'),shutil.which('python3.12'))
print('RESULT: PASS')
