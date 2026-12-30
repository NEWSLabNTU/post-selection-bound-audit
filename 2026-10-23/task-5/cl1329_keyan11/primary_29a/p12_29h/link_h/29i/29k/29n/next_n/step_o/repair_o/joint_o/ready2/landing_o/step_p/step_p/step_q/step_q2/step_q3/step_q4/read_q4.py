from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[18]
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
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "1606": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "7309": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
  "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "7542": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/HANDOFF_ND_JOINT_R2.md",
  "fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544"
 ],
 "7543": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/CLAIMS_HANDOFF_ND_JOINT_R2.txt",
  "05860b9a539ac03be1747a705a2b5ee85ece216bc6453aab0cccd027eeac081f"
 ],
 "7544": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/CALL_R2.txt",
  "2617a6fc4c0225db5944cca096322700cbd79941bde5c6d11bbd325869a92a11"
 ],
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7596": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.txt",
  "f5ec4a4660136c58e7a7f23ee513488fca85bbaf80b6274f6818baeb556323ef"
 ],
 "7597": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_plan.txt",
  "7922af28edfe4befbfe7f96e9c158454a6ed1e808ecdc278858491367dbe8bcc"
 ],
 "7616": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/HANDOFF_Q3.md",
  "499fd6399e381d31a4ec3420a7549c5bf1655f8285af08632acdc1dd356046e7"
 ],
 "7617": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CLAIMS_HANDOFF_Q3.txt",
  "551d10cf9fe419c4e0a68a3cde380f821cd189f60518c886cb170a6615cbcabb"
 ],
 "7618": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CALL_Q3.txt",
  "7e687af5fea688d03a67d8744b424336a56956ec39d94eb1801a052f977e6b03"
 ],
 "7619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "7620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (7542,7616):
    pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(i+1)][1])
for i in ref:
    if i in ('7543','7616','7617'): continue
    for n,s in enumerate(raw(i),1):
        if i in ('7542','7544','7595','7596','7597','7310','1606','1575','7309','6714'): print(i,n,s)
print('RESULT: PASS')
