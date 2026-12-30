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
 "5254": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/provenance7.txt",
  "9f08f8ead22323d97cd341d6a2a9f41f0d058f2b9d48a7f17eef47e2f54f42ed"
 ],
 "5258": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/live_source7.txt",
  "519428d96639fc007ce569f24c40bb25ec0e57f2c8c5a3e3aee4d74de9281009"
 ],
 "5260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/shape7.txt",
  "35e995993699394313d9b68a2058f0a09bf30c8c76f649dfd8d87a93d6c235b4"
 ],
 "5296": [
  "cl1329_keyan11/ndp_t1_prelaunch/RELEASE_NDP_T1_FINAL03_20261224.md",
  "2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7788": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/RECEIPT_ND_SIDE3_Q5.md",
  "f765720a5b572ff3997443d91a6871c174ce73f6d829624949291476c9608170"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
base=T/'cl1329_keyan11'
def pointer(i,li):
    for n,l in enumerate(li,1):
        k=re.findall(r'(?i)cl1268|ledger_refs(?:[.]json)?|parent30[.]py|cl1257_main|[a-z0-9_]*[.]py\b|\bnl04\b|source5|ndp_s5_port|[a-z0-9_]*(?:deliver|handover|handoff|evidence)[a-z0-9_]*\.md',l)
        if any(re.search(r'(?i)cl1268|ledger_refs|parent30|cl1257_main|\bnl04\b|source5|ndp_s5_port',w) for w in k):
            print('CL1268 pointer',i,n,k[:8])
for i in (5296,7888,7926,1249,7787,5254,5258,5260,7788):pointer(i,raw(i))
for i in ['ndp_s5_port','ndp_s5_port/nl04','ndp_s5_port/nl04/code','ndp_t1/r6']:
    d=base/i
    if not d.is_dir(): continue
    for p in d.iterdir():
        if p.suffix.lower() in ('.py','.md','.tsv') and not re.search(r'(?i)priv|sealed|label|truth|secret|claim|reject|sensitive|receipt|unsafe|holdout|error|refus|stop|scored|raw|result|data|log|lock|deny|protect|restricted|rejected|deny|draft',p.name):
            print('own ordinary pointer',d.name,p.name)
print('Scope: own ordinary index and Q7 administration only. No execution of any located module.')
print('RESULT: PASS')
