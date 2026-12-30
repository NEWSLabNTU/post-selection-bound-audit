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
 "8277": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md",
  "9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"
 ],
 "8278": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_A04_29Q7.txt",
  "8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff"
 ],
 "8511": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py",
  "7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"
 ],
 "8521": [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 "8522": [
  "cl1329_keyan11/range_a04_28d_distance/summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 "8523": [
  "cl1329_keyan11/range_a04_28e/counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8543": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8706": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "9005": [
  "cl1329_keyan11/aux_30g/records/sources_g.txt",
  "bcad47a6d5650bc400f0be496f2f92b1ea69ebdedcab2f5155892a1a25fd5712"
 ],
 "9012": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "9014": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "9016": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "9028": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "9029": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "9030": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "9034": [
  "cl1329_keyan11/aux_30g/records/authority_g.txt",
  "1f2d7f45970be38416fd6388ba6b226c149bcf36b73b30c87ab7f62456359fa8"
 ],
 "9041": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/site_ab.py",
  "22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50"
 ],
 "9042": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "9043": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "9046": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/intake_q7.py",
  "531c3d3e302e03a93b5e28ea5591b878b97a9cc43b7ea8893b14702a93f79566"
 ],
 "9048": [
  "cl1329_keyan11/aux_30g/records/edges_g.txt",
  "fd3a5f0af8572d9dc2cdee748b04549614b3721b305614a482ac736a05185d7c"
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

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

import ast
for i,j,k,subs in [(8277,8548,9049,{11:8511,21:8521,24:8524,30:8530,43:8543}),(7824,8511,9050,{17:8521,18:8522,19:8523,20:8524,26:8530})]:
    src=cites(verified(i,i+1))
    file=T/ref[str(j)][0]
    cands=[(q,fp,h) for q,(fp,h) in src.items() if Path(fp).name=='sources.txt' and (T/fp).parent.parent==file.parent]
    print('sources by original API',j,[(q,Path(fp).name) for q,fp,h in cands])
    code=raw(j)
    pins={v.value for v in ast.walk(ast.parse('\n'.join(code))) if isinstance(v,ast.Constant) and isinstance(v.value,str) and re.fullmatch('[0-9a-f]{64}',v.value)}
    mf=file.parent/'records'/'sources.txt'
    ck('software manifest exists '+str(j),mf.is_file(),True)
    b=mf.read_bytes()
    digest=hashlib.sha256(b).hexdigest()
    ck('sha fixed in software '+str(j),digest in pins,True)
    print('manifest receipt lines',[(q,h==digest) for q,fp,h in cands])
    install(k,[mf.relative_to(T).as_posix(),digest])
    lines=b.decode('utf8').splitlines()
    for m,v in subs.items():
        f,h=lines[m-1].split()
        ck('source location '+str(m),Path(f).as_posix(),Path(ref[str(v)][0]).as_posix())
        ck('module hash '+str(m),h==ref[str(v)][1],True)
        raw(v)
    if i==8277:print('C45 role',Path(src[45][0]).name,'not the records/sources.txt lookup')
for i,lo,hi in [(9046,1,65),(9029,94,162),(9030,98,152),(9041,218,255),(9042,262,308),(9043,1,70),(9014,191,215),(8706,201,232),(8521,23,60),(8530,75,104),(8524,1,16)]:
    view(i,'',lo,hi)
for i in (9012,):
    z=cites(raw(i))
    for k,j in [(795,9014),(854,9029),(855,9016),(888,9028)]:
        ck('28G original program '+str(k),Path(z[k][0]).as_posix()==Path(ref[str(j)][0]).as_posix() and z[k][1]==ref[str(j)][1],True)
for i in (9005,9034,9048):
    ck('prior original result '+str(i),raw(i)[-1],'exit observed 0 expected 0')
print('RESULT: PASS')
