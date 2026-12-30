from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "6533": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "6534": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "6720": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/PLAN_LINKS.md",
  "082eb12dbba3d55c2126f163513dc8b727a6339002a3a4e61da760c9c64b41a3"
 ],
 "6745": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "6746": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/records/room_pc.post",
  "9b143d9d740df06f47adea876ea171c0d9ad35115f27d7f64e2488a6ea577ee0"
 ],
 "6747": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/startup_room.py",
  "9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae"
 ],
 "6748": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/verify_room.py",
  "f455d82347c533b778e357b6237fd248bb2165b1dcbc184e0210ff138818e55d"
 ],
 "6752": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_LANDING_PORT_29O.md",
  "e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f"
 ],
 "6753": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_LANDING_PORT_29O.txt",
  "47c183e670a46a58fadd64a25cf0156cd554f4673e1ffa50b6c4a026749384ad"
 ],
 "6754": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/landing_o/HANDOFF_FIRST_USE.md",
  "8a296ebc388a60bb3a8741d545592869c8a88edbd68df4a9d8d2cd77c8c1f0db"
 ],
 "6755": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/landing_o/CLAIMS_HANDOFF_FIRST_USE.txt",
  "6e15adbf405472cac89233bb43607c4e283f321d85e1fb7e1b70a13c5abd5a4e"
 ],
 "6756": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/landing_o/first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "6757": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/landing_o/records/check_l.txt",
  "22ec146943e6b3c97d23fc87df82d043aa8de3b53ba6fbeb3bf177cc1f27b6a3"
 ],
 "6758": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_ND_ORIGINAL_KIT_29O.md",
  "f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3"
 ],
 "6759": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt",
  "8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483"
 ],
 "6760": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/CONTROL_READY_DT_29O.md",
  "05dccc0cb5237c920d19cb45b875ee04ead8d36a1bd838d73e5f0a0827792f80"
 ],
 "6761": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/CLAIMS_CONTROL_READY_DT_29O.txt",
  "13eef6a8da47ae1a5765f852a87ba8a1a0d24dae5c107850cfd76fa0fa783ae8"
 ],
 "6762": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/delivery_actions29o.json",
  "4b62042dff5e7e68d72a475c59171f499850784f4e575237b5f20d3b728b862a"
 ],
 "6763": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/HANDOFF_DEV08_LINKS_R2.md",
  "bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"
 ],
 "6764": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/CLAIMS_HANDOFF_DEV08_LINKS_R2.txt",
  "a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071"
 ],
 "6765": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/PLAN_LINKS.md",
  "4e4a67c249b56a1e7c4b683f2c31e24900ea76113f5eea5b0328e7beb0238f04"
 ],
 "6766": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/records/only_C207.diff",
  "d17b79c90936c35dc6156ce3d2d14848743e46af7ecd89fc30ba5e04f469854f"
 ],
 "6767": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/HANDOFF_BOUND.md",
  "0f19a35ab0f14792c9e8fd3d235b429750eb93799f29f479ef8db67c72f6d440"
 ],
 "6768": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/CLAIMS_HANDOFF_BOUND.txt",
  "36e3c296db5d76eb832846a07d4cb27b32eeeb8daa6efc8f448365ac2c233663"
 ],
 "6769": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/reserve_o.py",
  "d04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328"
 ],
 "6770": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/ALLOCATION_O.txt",
  "8cec0c203180113e8a1c6424280cebe5e1e97e44cc9f06429ae08965a1398df3"
 ],
 "6771": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\records\\bind_receipt.txt",
  "9a1fc8cff47b69755dadd14fa12671961f8ce64e359d76050d8d0eaab5ea36dc"
 ],
 "6772": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\records\\check_links.txt",
  "767a38a49332c46bf064c473a7eeda1821ee145c2acb045028384f5d5ec585a7"
 ],
 "6773": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\repair_o\\joint_o\\ready2\\landing_o\\records\\check_bound.txt",
  "a21ee26ff5484b05b96c96ab77163a4af0b48a4810761ee9f822aae1dfbd5604"
 ],
 "6774": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CLAIMS_PLAN_LINKS.txt",
  "c3539e80e01cb0be1b44725a5603508b4bc59d30be9b63b89ee9c572ac99d296"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [6533,6752,6754,6758,6760,6763,6767]:pair(j)
lines=v[6774].strip().splitlines()
check("new plan",lines[1],"draft sha256 after fill: "+pins['6765'][1])
check("valid",lines[-1],"RESULT: PASS")
only=lambda i:[s for s in v[i].splitlines() if s.startswith("C207 | sha | ")]
check("one C207",len(only(6765)),1)
check("reference source",only(6765),only(6533))
check("no other change",[s for s in v[6765].splitlines() if s not in only(6765)]==v[6720].splitlines(),True)
for src,refs in [(6754,[6756,6757]),(6760,[6745,6746,6747,6748]),(6763,[6765,6766,6771,6772,6774]),(6767,[6769,6770,6773])]:
    for j in refs:check("pin "+str(j),pins[str(j)][1] in v[src],True)
for i,e in [(6757,'RESULT: PASS'),(6771,'STATIC CONTACT PASS'),(6772,'INCREMENTAL LINKS PASS'),(6773,'exit observed 0 expected 0')]:
    check('exit '+str(i),v[i].strip().splitlines()[-1],e)
check('retain failure','exit observed=1 expected=0' in v[6746],True)
for role,o in json.loads(v[6762]).items():
    check(role,pins['6758' if role=='auxnd' else '6752'][1] in o['prompt'] and bool(json.loads(o['result'])['turnId']),True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
