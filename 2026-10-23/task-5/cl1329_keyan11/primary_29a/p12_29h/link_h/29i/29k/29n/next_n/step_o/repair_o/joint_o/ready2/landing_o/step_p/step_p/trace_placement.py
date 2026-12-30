from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[14]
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
 "1227": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/issuer_candidate.py",
  "4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23"
 ],
 "1321": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/install_ready/observer.py",
  "68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4730": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/bridge_p.py",
  "97c952ffd1d303495207507ab034809926de0112a5cd6a5f0f73bdf21ff91052"
 ],
 "4744": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/BRIDGE_PORT.txt",
  "1034254870b6c812c19a88f536ea0bb9e39b5663002d2cef41d80c9978f09841"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/keeper_n.py",
  "a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "6696": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/HANDOFF_ND_READY2.md",
  "0983a3ae023033d7871246f6ca70226d66064eac10b703b57389f602a29eb412"
 ],
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ],
 "7019": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_ORIGINAL_KIT_29O.md",
  "f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3"
 ],
 "7025": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "7026": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/CLAIMS_HANDOFF_ND_KIT_r2.txt",
  "8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45"
 ],
 "7057": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "7104": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/OBSERVER_PORT_P.txt",
  "6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast
def show(k,lines):
    print('UNIT',k,ref[k][0].split('/')[-1],len(lines))
    if ref[k][0].endswith('.py'):
        a=ast.parse('\n'.join(lines))
        print('callpoints',k,[(n.lineno,ast.unparse(n.func)) for n in ast.walk(a) if isinstance(n,ast.Call) and any(v in ast.unparse(n.func).lower() for v in ('open','close','snapshot','audit','counts','reserve','wait','enter','observer','usage','read','grant','publish','retain','birth'))])
    for no,l in enumerate(lines,1):
        if k in ('7019','7025','7057') and not ('科研（十一）' in l or 'NDPNet' in l or '保管' in l or '观察' in l or '计数' in l):continue
        if k=='7026':continue
        print(k,no,l)
pair(T/ref['7001'][0],ref['7001'][1],ref['7026'][1])
for k in ref:show(k,raw(k))
print('RESULT: PASS')
