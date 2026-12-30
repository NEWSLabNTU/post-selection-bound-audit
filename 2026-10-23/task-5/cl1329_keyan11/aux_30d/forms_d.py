from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "7824": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/HANDOFF_A04_29Q5.md",
  "0bb4bb663395b53d1513dea2fdefd5e53d9cb0bf22bd5b9a3373f6560899e06d"
 ],
 "7825": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/CLAIMS_HANDOFF_A04_29Q5.txt",
  "f3354b58def6a37137cd65ce8ee8d99d1356cf739df2a267397ac92c13017497"
 ],
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8516": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/ports_q4.py",
  "eb1604a665870f1b7ff81c9f7d08fc7422b774a7793c32ff365b29b05906c2ec"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8531": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "8532": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "8533": [
  "cl1328_wf_origin/range_a04_28h/HANDOFF_A04_WF_WOMD_28H.md",
  "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
 ],
 "8534": [
  "cl1328_wf_origin/range_a04_28h/CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
  "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
 ],
 "8535": [
  "cl1331_wf_nuplan_142/range_a04_28h/HANDOFF_NW_A04_28H.md",
  "32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837"
 ],
 "8536": [
  "cl1331_wf_nuplan_142/range_a04_28h/CLAIMS_HANDOFF_NW_A04_28H.txt",
  "3518990535b7b69e121418a6ffb3cfb5d52423b3870755370628ac6c3b136a1b"
 ],
 "8537": [
  "cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md",
  "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
 ],
 "8538": [
  "cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt",
  "f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"
 ],
 "8539": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/HANDOFF_MT_29L.md",
  "27def9dd918df87b97b8833d1a57c0e6293d6af50137342372e234e12096df2d"
 ],
 "8540": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/CLAIMS_HANDOFF_MT_29L.txt",
  "e0a2dd1c7f5680a8a151207279ae258ff58e6cb7df32ff013d4f93447e67ec90"
 ],
 "8541": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/HANDOFF_DENSE_A04_29L.md",
  "bd8b2c63545d038c8fd3bf3451c680c0166e7328a19e0999297bf4074d0f55de"
 ],
 "8542": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/CLAIMS_HANDOFF_DENSE_A04_29L.txt",
  "8e37608b57f4e3a3cc56c057ba53223a6fab7c22302b9c7879990b155b6a28d1"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8618": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/run_ab_a24_29q.py",
  "acd36196dcbe4d69b2516a12ec582937820da3b0c5a66e76bdfa064591105e73"
 ],
 "8619": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/run_a24_joint_q5.py",
  "f4ad5ac80c72fbdf623309589c1412ed3d8ea795cb4940b584e59a6fbffb94e6"
 ],
 "8621": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/a24_custody_q7.py",
  "4bb6c35609f2acf1c7b155c207042e1dca0e78262b6412bfbf6d8187684bc33f"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

p=T/'cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md'
for i,f in [(8651,p),(8652,p.with_name('CLAIMS_'+p.stem+'.txt'))]:
    ck('local '+f.name,f.is_file(),True)
    install(i,[f.relative_to(T).as_posix(),hashlib.sha256(f.read_bytes()).hexdigest()])
d=verified(8651,8652)
desc(8651,d,lambda l:l[:1]!='#' and ('[C' in l or 'def ' in l or 'import ' in l))
for i in range(8531,8543,2):
    a=verified(i,i+1)
    for n,s in enumerate(a,1):
        if s.startswith(chr(96)*3+'claims'):break
        if re.search('(?i)gap|missing|缺|unverified|unresolved|原域|support|cannot|未获|待核|不足|已有|\\b[Ii]ntake\\b|\\b[Rr]esult\\b|\\.inputs\\(',s):
            print('role',i,n,clean(s)[:430])
for n,l in enumerate(verified(7822,7823),1):
    if 16<=n<=23:print('wf',n,clean(l))
for k in (3988,7410,7509,7751,7752):install(8700+{3988:1,7410:2,7509:3,7751:4,7752:5}[k],cites(raw(7822))[k])
for i in (8511,8516,8524,8530,8543,8548,8618,8619,8621):
    for n,l in enumerate(raw(i),1):
        if l and (i in (8548,8621) or re.search(r'^\s*(class |def |@property)|^\w+\s*=\s*[(\[]',l)):
            print('interface',i,n,clean(l))
print('RESULT: PASS')
