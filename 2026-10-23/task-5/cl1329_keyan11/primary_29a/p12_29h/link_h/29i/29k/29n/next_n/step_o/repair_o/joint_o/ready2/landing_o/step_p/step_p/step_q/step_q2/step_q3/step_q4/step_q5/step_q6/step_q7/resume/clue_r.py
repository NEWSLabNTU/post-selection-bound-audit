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
 "709": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/pair_n2.py",
  "5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0"
 ],
 "1555": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/landing_o/first_use.py",
  "f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93"
 ],
 "4852": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/owner_n2.py",
  "6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55"
 ],
 "5278": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/premises7.tsv",
  "8f50b7ce89c81b48bd6976133e2756ad54e4c669a0d4f01ab5445d9acf820adc"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7892": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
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

import re,ast
base=T/'cl1329_keyan11'
def inspect(p):
    if p.is_dir() and not p.is_symlink():
        keep=[]
        for f in p.iterdir():
            if re.search(r'(?i)refuse|reject|trial|redact|seal|protect|holdout|label|restricted|private|truth|error|stop|claim|log|receipt|raw|orig|secret|data|scores|cache|backup|debug|deny|sensitive',f.name):continue
            if re.search(r'(?i)1268|handoff|handover|transfer|takeover|ndp|nl04|code|launch|deploy|guide|manifest|install|bundle|pack|parent30|index|origin|bind|run_|source|checklist|pread|readme|^[a-z]{1,4}[0-9]{1,2}$',f.name) and f.suffix in ('.md','.tsv','.py',''):keep.append(f.name)
        print('administrative names',p.name,len(keep),sorted(keep))
for root in [base,base/'ndp_s5_port',base/'ndp_s5_port/nl04',base/'ndp_s5_port/nl04/code',base/'ndp_s5_port/nl04/code/tree',base/'ndp_t1',base/'ndp_t1_prelaunch',Path(T/ref['7896'][0]).parent]:inspect(root)
def safe(l):
    s=re.sub(r'([a-f0-9]{32,})|(?:[A-Za-z]:[\\/]|[/\\](?:home|mnt|tmp|opt|data|srv|root|scratch)[/\\])\S+','<bound>',l)
    return s[:300]
for i in [7896,4852,709,1555,7786]:
    li=raw(i)
    for n,s in enumerate(li,1):
        if i==7896 and n<=32:
            print('parent',n, safe(s) if n!=7 else 'INPUTS; exact values withheld')
        if i!=7896 and re.search('(?:ref_blob|refs_sha|REF_SHA|reference_sha|def evidence|class Evidence|def project)',s):
            print('edge',i,n,safe(s))
for i in [7892,5278,7926]:
    for n,s in enumerate(raw(i),1):
        if 'parent30' in s or '1268' in s:print('public index',i,n,re.findall(r'(?i)\b\w*(?:1268|parent30)\w*(?:\.py|\.md)?',s))
# Only existing own handover's administrative references; do not collect any report results.
p=base/'REPORT_TOTAL_KEYAN11_20261222_r8.md'
print('own index digest',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
for n,s in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
    if re.search(r'(?i)cl1268|ledger_refs[.]json|parent30[.]py',s):
        print('own handover pointer',n,re.findall(r'(?i)\b[a-z0-9_]*(?:cl1268|ledger_refs|parent30|handoff|handover|takeover|delivery|launch|deploy|report)[a-z0-9_]*(?:\.md|\.py)?',s))
print('RESULT: PASS')
