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
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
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

import re,ast,json
from pathlib import PurePosixPath
root=T/'cl1329_keyan11/ndp_s5_port'
sources=['build_pkg5_01.py','nl04/code/source5.py','nl04/code/site_entry.py','nl04/code/site_custody.py','nl04/code/entry5.py']
def render(s):
    s=re.sub(r'(?:[A-Za-z]:[\\/]|/(?:home|opt|mnt|root|scratch|data|tmp|var|srv)/)\S+|\b[0-9a-f]{32,}\b','<held>',s)
    return re.sub(r'(?i)(?:[\w.\-]+[\\/]){2,}[\w./\\\-]+','<bound>',s)[:240]
def show(p,s):
    for n,l in enumerate(s,1):
        if re.search(r'(?i)cl1268|parent30|ledger_refs|[^\w]refs_sha|REF_SHA|cl1257_main|[^\w]refs[.\[]|source5|import .*site_entry|tree.*code|code.*tree',l):
            print('logic',p,n,render(l))
        elif re.search(r'(?i)handoff|handover|takeover|deliver_.+md|deployment|nl04|241|installer|install_root',l):
            print('index',p,n,re.findall(r'(?i)\b(?:\w*(?:handoff|handover|takeover|deliver|install|deploy)\w*(?:\.md)?|nl04|241)\b',l))
for sub in sources:
    p=root/sub
    b=p.read_bytes()
    print('ordinary',sub,hashlib.sha256(b).hexdigest())
    show(p.name,b.decode('utf-8-sig').splitlines())
src=raw(7896)
data=raw(7888)
print('current handover parent pointer',[(n,l.split(' | ')[0],l.split(' | ')[-1]==ref['7896'][1]) for n,l in enumerate(data,1) if 'parent30.py' in l])
for i in [7926,1249,7786]:
    a=raw(i)
    print('name matches',i,[(n,[k for k in ('ledger_refs.json','ref_blob','parent30.py','reference_n.py','landing_pin.py') if k in l]) for n,l in enumerate(a,1) if any(k in l for k in ('ledger_refs.json','ref_blob','parent30.py','reference_n.py','landing_pin.py'))])
print('Scope only held original CL1268 ordinary location and software assembly; no objects/receipt logs, no dynamic execution.')
print('RESULT: PASS')
