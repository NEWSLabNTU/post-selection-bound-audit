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
 "5260": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/shape7.txt",
  "35e995993699394313d9b68a2058f0a09bf30c8c76f649dfd8d87a93d6c235b4"
 ],
 "5296": [
  "cl1329_keyan11/ndp_t1_prelaunch/RELEASE_NDP_T1_FINAL03_20261224.md",
  "2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0"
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
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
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

import re,json,ast
def mask(x):
    return re.sub(r'(?i)(?:[A-Za-z]:[\\/]|/(?:mnt|home|root|tmp|data|srv|opt|scratch)/)\S+|\b[a-f0-9]{30,}\b','<held>',x)
def public_admin(s):
    return [w for w in re.findall(r'(?i)\b[\w.\-]+\.(?:md|py|tsv|sh)\b|(?:cl\d+|ndp_s5_port|nl04|code|tree)\b',s) if not re.search(r'(?i)claim|secret|private|label|seal|log|truth|raw|refuse|reject',w)]
for i in (5296,7888,7926,7788,1249,5254,5260):
    for n,s in enumerate(raw(i),1):
        if (i==5296 and (n in [115,159,168] or 'ndp_s5_port' in s)) or re.search(r'(?i)\b(?:cl1268|ledger_refs|parent30|entry5|source5|build_pkg5|site_entry|site_custody|ref_blob|reference_path|refs_sha|REF_SHA)\b',s):
            print('held pointers',i,n,public_admin(s),bool('241' in s),bool('ledger_refs' in s))
        if i==5296 and ' | sha | ' in s and ('ndp_s5_port' in s or 'ndp_t1' in s) and re.search(r'(?i)(?:source5|entry5|build_pkg5|site_entry|site_custody|release|readme|pack|bind|assemble|bundle).*\.py',s):
            print('ordinary lock',n,public_admin(s),s.split(' | ')[-1][:64])
        if i==1249 and 'administrative_bytes' in s:print('administrative_bytes',n,public_admin(s))
print('prior record shape',[(k,type(v).__name__) for k,v in json.loads('\n'.join(raw(7919))).items()])
root=T/'cl1329_keyan11'
for base in (root,root/'ndp_s5_port/nl04',root/'ndp_t1_prelaunch',root/'ndp_t1'):
    for f in base.iterdir():
        if f.suffix.lower() not in ('.md','.tsv','.py'):continue
        if re.search(r'(?i)priv|holdout|label|seal|truth|reject|restricted|stop|refuse|claim|error|secret|receipt|^raw|_raw|draft|failed|denied|reject|supersed|_log|_old|_result|cache|_score|_data',f.name):continue
        if re.search(r'(?i)(1268|deploy|prep|install|stage|master|administr|request|dispatch|links|src|evidence|engine|task|register|software|pack|bundle|import|issue|bind|entry|parent|source|attach|build)',f.name):
            print('possible administrative list',base.name,f.name)
print('RESULT: PASS')
