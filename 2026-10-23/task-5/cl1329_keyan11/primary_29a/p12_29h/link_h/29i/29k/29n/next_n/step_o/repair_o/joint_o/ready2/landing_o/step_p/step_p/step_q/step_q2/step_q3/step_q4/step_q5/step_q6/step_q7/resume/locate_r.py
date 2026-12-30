from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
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
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5249": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "5261": [
  "cl_mainline_coord_resume_20261226/takeover/ND_TWO_BYTES_29Q7.md",
  "70b613aa07fa3ff39f68102b1f68d9b0d23225ddef08d8e6929a04ec4ace2156"
 ],
 "5276": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/audit7.py",
  "5eb661ae8ccc838ad4a9831bd4c61dbb765b977c384a514ef57cd077e0e1010a"
 ],
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ],
 "7129": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "7230": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/HANDOFF_ND_29Q.md",
  "33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2"
 ],
 "7542": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/HANDOFF_ND_JOINT_R2.md",
  "fab7ccba2516a2cf6439b954181b8c215a1a49dd97d2e4ebf76e956f54d47544"
 ],
 "7712": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/HANDOFF_ND_Q4.md",
  "b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995"
 ],
 "7887": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/build_stream.py",
  "f04105c92e1f0969778e2111db50e30077b86103360e52d620610f460bb67af3"
 ],
 "7890": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/HANDOFF_Q6.md",
  "bff0094201e1d3d85dc9676f21acb45458fb594133c4dcbc83f792afdfdb8346"
 ],
 "7892": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
 ],
 "7893": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/predict_ledger_r4.py",
  "0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8"
 ],
 "7894": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/cl1118_inputs/verify.py",
  "4bad2bdfb7bde81aa5c5cf4f021ce43f91c3118de0a65de587eed94fde6b2e54"
 ],
 "7895": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/cl1169_export/run.py",
  "d2aed61ded65a3c049f61ce308f63765acb5240e6a1519f0c5286264280f273b"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "7912": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q5_12866_live.py",
  "49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181"
 ],
 "7913": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866_live.py",
  "b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858"
 ],
 "7914": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_q5_12866_live.py",
  "fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2"
 ],
 "7918": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.py",
  "c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb"
 ],
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re, json
def mask(s):
    return re.sub(r'(?i)[a-f0-9]{32,}|[A-Za-z]:[\\/]\S+|/(?:home|mnt|data|root|opt|tmp|srv|scratch)/\S+|(?:[a-z0-9._]+[\\/]){2,}\S+','<held>',s)
for i in [7887,7893,7894,7895,7896,7892,7001,7129,7230,7542,7712,7890]:
    for n,s in enumerate(raw(i),1):
        if re.search(r'(?i)(?:1268|ledger_refs|refs_sha|ref_blob|ref_sha|ledger.ref\b)',s):
            print('software pointer',i,n,mask(s)[:360] if i in (7887,7893,7894,7895,7896) else re.findall(r'(?i)1268|ledger_refs|refs_sha|ref_blob|ref_sha|ledger.ref\b',s))
for i in [5245,5249,5261]:
    for n,s in enumerate(raw(i),1):
        if s.startswith(('\x60\x60\x60','C')) or ' | sha | ' in s:continue
        print('order',i,n,mask(s))
for i in [7912,7913,7914,7918]:
    for n,s in enumerate(raw(i),1):
        if ((i==7912 and (45<=n<=68 or 115<=n<=207)) or (i==7913 and n>=50) or (i==7914 and 33<=n<=72)
             or (i==7918 and n>=20)):print('public',i,n,mask(s))
a=json.loads('\n'.join(raw(7919)))
print('public fields',list(a),len(a.get('row',[])))
print('scan template')
for n,s in enumerate(raw(5276),1):
    if s.startswith('import json'):writing=True
    if globals().get('writing'):print('audit',s)
root=T/'cl1329_keyan11'
# Names of administrative pointers in the current scientist's own task. No recursion.
for base in (root, root/'ndp_s5_port',root/'ndp_s5_port/nl04',root/'ndp_s5_port/nl04/code'):
    if not base.is_dir():continue
    for p in base.iterdir():
        if not re.search('(?i)private|protected|sealed|holdout|restricted|label|truth|secret|claims|reject|refus|log|error',p.name) and (re.search('(?i)handoff|takeover|transfer|1268|ndp|handover|index|premis|manifest',p.name) and p.suffix.lower() in ('','.md','.tsv','.py')):
            print('own admin index',base.name,p.name)
print('RESULT: PASS')
