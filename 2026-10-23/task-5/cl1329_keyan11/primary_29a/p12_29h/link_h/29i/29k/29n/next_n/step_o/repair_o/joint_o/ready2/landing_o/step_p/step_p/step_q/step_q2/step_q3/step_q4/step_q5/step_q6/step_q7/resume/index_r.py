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
 "1249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ISSUER_INTERFACE.json",
  "00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121"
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
 "7308": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7889": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
 ],
 "7925": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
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
import re,json
def terms(l):
    return [k for k in ('CL1268','ledger_refs.json','ref_blob','REF_SHA','reference_n','reference_sha','reference','landing_pin','receipt','锁','首读','本机','行政','绑定','原域') if k.casefold() in l.casefold()]
def render(l):
    s=re.sub(r'[A-Za-z]:[\\/]\S+|/(?:mnt|home|root|data|srv|tmp|opt)/[^\s]+','<path>',l)
    s=re.sub(r'[a-f0-9]{32,}', '<pin>',s)
    return s[:240]
def limited(i,n,l):
    t=terms(l)
    if not t:return
    if i==7888 and ' | ' in l:
        p=l.split(' | ')[2].replace(chr(92),'/')
        print('claim index',n,l.split(' | ')[0],Path(p).name if p.endswith(('.md','.py','.txt')) else 'other',t)
    elif i in (7888,1249,5278,7926,7925): print('field',i,n,t)
    elif i in (4852,709,1555,7786,7406,7308):print('code',i,n,render(l))
for i in [7888,4852,1249,709,1555,7786,7787,7926,7925,5278,7406,7308]:
    li=verified(7888,7889) if i==7888 else raw(i)
    for n,l in enumerate(li,1):
        limited(i,n,l)
        if i==7888 and ' | sha | ' in l:
            k,_,name,h=l.split(' | ')
            if name.lower().endswith(('.py','.md')) and ('1268' in name.lower() or 'ref' in name.lower() or 'receipt' in name.lower() or 'handoff' in name.lower()):
                print('public pointer',n,k,name.split(chr(92))[-1])
        if i==7926 and l.startswith('software\t') and any(k in l.lower() for k in ('1268','refs','issuer','owner','keeper','bridge','first_use')):print('software slot',n,l.split('\t')[2].split('/')[-1])
    if i==1249:
        a=json.loads('\n'.join(li))
        print('admin field tokens',[(('ledger_refs.json' in x),len(x.split('/'))>1) for x in a['administrative_bytes']])
base=T/'cl1329_keyan11'
print('Administrative name filter, own top level only: CL1268 and handoff pointers. No content follows.')
for p in base.iterdir():
    if re.match(r'(?i)^(?:((?:cl)?1268|.*_1268|.*cl1268)(?:_|$)|HANDOVER|HANDOFF|TAKEOVER|REPORT_TOTAL)',p.name) and not re.search('(?i)private|protected|sealed|holdout|restricted|label|truth|secret|confidential',p.name):
        if p.suffix.lower() in ('','.md'):print('own index',p.name)
print('Scope: no business paths or members opened, no content from referenced software. No receipt traced outside named current administrative handoff.')
print('RESULT: PASS')
