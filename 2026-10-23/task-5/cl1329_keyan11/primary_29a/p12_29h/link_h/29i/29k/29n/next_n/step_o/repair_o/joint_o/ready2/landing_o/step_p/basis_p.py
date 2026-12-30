from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[13]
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
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ],
 "7004": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/HANDOFF_BOUND.md",
  "0f19a35ab0f14792c9e8fd3d235b429750eb93799f29f479ef8db67c72f6d440"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "7019": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_ORIGINAL_KIT_29O.md",
  "f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3"
 ],
 "7026": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/CLAIMS_HANDOFF_ND_KIT_r2.txt",
  "8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45"
 ],
 "7029": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/CLAIMS_HANDOFF_BOUND.txt",
  "36e3c296db5d76eb832846a07d4cb27b32eeeb8daa6efc8f448365ac2c233663"
 ],
 "7037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt",
  "8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (7012,7013,7014,7015):raw(i)
for i,j in ((7001,7026),(7004,7029),(7019,7037)):
    lines=pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])
    for n,l in enumerate(lines,1):
        if i!=7004 or any(k in l for k in ('[C4598]','C4598 |','C6282 |','C6614 |','C6677 |')):print(i,n,l)
print('RESULT: PASS')
