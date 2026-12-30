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
 "1249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5266": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/gate_q7.py",
  "1dda7e98456da849c296736dc45c5dcdecd351412d22b78bbc4c79ca120912e9"
 ],
 "5276": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/audit7.py",
  "5eb661ae8ccc838ad4a9831bd4c61dbb765b977c384a514ef57cd077e0e1010a"
 ],
 "5279": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_Q7.md",
  "fcf9ebc0e08a9b19d65a321ffa4c18bf1ef6bfd552ed62e7f4e641ed31acf6d0"
 ],
 "5285": [
  "cl1329_keyan11/REPORT_TOTAL_KEYAN11_20261221.md",
  "90771f918118cf7be1aaa396a1963f2995a6ec4ea894ce9df1e5bad84ef39529"
 ],
 "7788": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/RECEIPT_ND_SIDE3_Q5.md",
  "f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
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
import re
t=T/'cl1329_keyan11/TAKEOVER_KEYAN11_20261218.md'
print('prior handoff name',t.name)
def clues(li,key):
    for n,s in enumerate(li,1):
        if not re.search('(?i)1268|ledger_refs[.]json',s):continue
        tokens=re.findall(r'(?i)(?:cl1268[A-Za-z0-9_.-]*|(?:HANDOFF|HANDOVER|TAKEOVER|DELIVERY|REPORT|CLAIMS|DISPATCH|CHECK|BRIEF)[A-Za-z0-9_\-.]*\.(?:md|txt))',s)
        print('pointer',key,n,'1268' in s,'ledger_refs.json' in s,[x for x in tokens if not re.search('(?i)private|restricted|sealed|truth|secret|label',x)])
print('own handoff',hashlib.sha256(t.read_bytes()).hexdigest())
clues(t.read_text(encoding='utf-8-sig').splitlines(),'takeover')
clues(raw(5285),5285)
for i in (7888,1249,7788,5279):clues(raw(i),i)
for n,l in enumerate(raw(7888),1):
    if 17<=n<=20:
        print('current',n,re.sub(r'(?i)[a-f0-9]{32,}|(?:[A-Z]:[\\/]|/home/|/root/|/mnt/)\S+','<held>',l)[:460])
for i in (5265,5266,5276,3479):
    for n,s in enumerate(raw(i),1):
        if i==5276 and n>25 and not s.startswith('import json,re'):continue
        print('software',i,n,s)
for i in (7912,7913,7914,7918):
    for n,s in enumerate(raw(i),1):
        if any(k in s for k in ('12866','_placement(', 'admitted_ns=', 'F.B','BOOK_PIN','_current(', 'open_plan','end=int','attempt=')):
            print('old link',i,n,re.sub(r'[a-f0-9]{64}|(?:[A-Za-z0-9_]+\b[/\\])+\S+','<pinned>',s)[:220])
raw(7919)
print('Scope: CL1268 administrative pointer only. No history of receipts, no referenced member or new station reads. Old software printed for revision only.')
print('RESULT: PASS')
