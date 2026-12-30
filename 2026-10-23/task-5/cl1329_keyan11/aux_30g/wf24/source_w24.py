from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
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
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "8651": [
  "cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md",
  "e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3"
 ],
 "8652": [
  "cl1329_keyan11/aux_29m_a24/CLAIMS_HANDOFF_A24_M.txt",
  "01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77"
 ],
 "8701": [
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 "9028": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "9029": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "9039": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "9040": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
 ],
 "9042": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "9043": [
  "cl1328_wf_origin/aux_29l/site_only/wf_site_l.py",
  "5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008"
 ],
 "9202": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 "9203": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "9204": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/HANDOFF_WF_A24_29P.md",
  "8763bfa11dcdb90f77cd5fa9c222a15196948e0f73118f28e01a57c3c3e8386f"
 ],
 "9206": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/HANDOFF_WF_29Q.md",
  "0bf624b7fc7faa0ffae10cb0dbdeea969d7a90727d77e046fc17330f3fe4a147"
 ],
 "9207": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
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

q5=cites(verified(7822,7823))
for k,i,j in [(9204,7181,7182),(9206,7578,7579),(9207,7698,7699)]:
    ck('previous note binding '+str(k),q5[i]==ref[str(k)],True)
    install(k+6,q5[j])
    verified(k,k+6)
p=cites(raw(9204))
q=cites(raw(9206))
m=cites(verified(8651,8652))
for k in (5311,7153,7159,7105,7158,7161,7140,7141,7142,7146,7102,7104):
    if k in p:print('pointer only',k,Path(p[k][0]).name)
for k,i in [(7140,9202),(7142,9203),(5441,9042),(5639,9043)]:
    ck('same P software '+str(k),p[k][1]==ref[str(i)][1],True)
for i,k in [(9213,7141),(9214,7146),(9215,7158),(9216,7161),(9217,7105),(9218,7104),(9219,7102)]: install(i,p[k])
for i,k in [(9220,1611),(9221,1624),(9222,1630),(9223,1938)]:install(i,m[k])
print('is existing cells',m[1624][1]==ref['9029'][1])
for i in (9218,9219):
    desc(i,raw(i),lambda l:'写端' in l or '纯' in l or '混存' in l or '独立' in l or '原位' in l)
view(9202,'',1,134)
view(9203,'',51,93)
view(9213,'',58,79)
view(9214,'',41,63)
view(9215,r'^def |WF_|commit|tree|pin|ledger|anchor|reader')
view(9216,r'^def |WF_|commit|tree|pin|ledger|header|shard|ordinal|\.npz|INDEX|HEADER|actions|payload|physical|read_bytes')
view(9217,r'^def .*wf|WF_F|WF_ROOT|WF_LEDGER|^def .*physical|\.npz|shard_sha256|z\[9\]|z\[11\]|wf_path|vehicle_day|F\[s\]|[a-zA-Z]+_ref',1,795)
for i in (9220,9221,9028,9042,9043):
    view(i,r'^def .*wf|WF_ROOT|WF_LEDGER|REDUCED|\.npz|shard_sha256|z\[9\]|z\[11\]|wf_path|vehicle_day|def _project|def source|def score|def consume|def binding|def collect|def narrow|^def select|^def .*source')
view(9222,r'^def |reps|npz|replace|top1')
view(9223,r'^def |reps|npz|replace|top1')
view(8701,r'^def |columns|positions|physical|Wayformer|first|actions')
print('RESULT: PASS')
