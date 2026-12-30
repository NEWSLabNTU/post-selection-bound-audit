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
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8618": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/run_ab_a24_29q.py",
  "acd36196dcbe4d69b2516a12ec582937820da3b0c5a66e76bdfa064591105e73"
 ],
 "8619": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/run_a24_joint_q5.py",
  "f4ad5ac80c72fbdf623309589c1412ed3d8ea795cb4940b584e59a6fbffb94e6"
 ],
 "8651": [
  "cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md",
  "e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3"
 ],
 "8701": [
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 "8704": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/wf_cells_q5.py",
  "9987e811c5689eacb412a8019cc63685cbf48626b85cabc1909611e78daf6f43"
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

a=cites(raw(8651))
ck('A24 module cross-reference',a[3988],ref['8701'])
ck('NDPNet ordinary projector',Path(a[5410][0]).name,'site_nd_v2.py')
install(8706,a[5410])
for i in (8701,8704,8618,8619,8530,8511,8706):
    for n,s in enumerate(raw(i),1):
        show=bool(re.search(r'^(class |def |from |import )|^ +def |return ',s))
        if i==8706:
            show=bool(re.search(r'^(def |class )|slots|outside|actions|S_abstain|N6_abstain|^ +return |action_ade',s))
        if i==8701:show=show or bool(re.search(r'columns|top1|greedy|scope\.|effective|original|error_mm|role|expected|support|selection',s))
        if i==8704:show=show or bool(re.search(r'b7|Held|physical|window|lookup\(|selection|error_mm|actions',s))
        if i==8619:show=show or bool(re.search('whole|columns|truth|purpose|member|forward',s))
        if i==8618:show=show or bool(re.search('top1_ade|INDEX|products_sha|SHA256SUMS|STATUS',s))
        if i==8530:show=25<=n<=36 or n>=435
        if i==8511:show=show or 'increment' in s or 'base=' in s
        if s.strip() and show:
            print('line',i,n,clean(s)[:230])
for n,s in enumerate(verified(7824,7825),1):
    if s.startswith(chr(96)*3+'claims'):break
    if re.search('increment|prior|base=|incomplete|pending|source and|验收|缺|已有|核定',s):
        print('base',7824,n,clean(s)[:430])
print('RESULT: PASS')
