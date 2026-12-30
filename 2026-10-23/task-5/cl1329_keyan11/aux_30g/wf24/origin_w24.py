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
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "7706": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REAL_PORTS_29Q5.md",
  "3ea8123532f5cf9528d2010b80b9eefbd8d20db264bb5f6f20223a270d5370cf"
 ],
 "7707": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_REAL_PORTS_29Q5.txt",
  "25e936b5aa810aa01761ae56d266f2a6a748c5645c7022efad8402154c7b75fa"
 ],
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "8285": [
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q8.tsv",
  "c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d"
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
 "8702": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/wf_a24_p.py",
  "59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5"
 ],
 "8703": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/join_wf_q.py",
  "db24cfe3cca1bb0c1e5f49a95d6988fe9b92150220e76a4601c446fe3486afe6"
 ],
 "8704": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/wf_cells_q5.py",
  "9987e811c5689eacb412a8019cc63685cbf48626b85cabc1909611e78daf6f43"
 ],
 "8705": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/LOCK_Q5.tsv",
  "6a1375b9db383c4c80842f787835dbf39859e7281547de04a8d019606dd80fc0"
 ],
 "9022": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_WF01_29M.md",
  "4f291f2b82116e410c31dcb8603f7c6b51c3d7038084a0eca961c329048e3ecd"
 ],
 "9023": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_WF01_29M.txt",
  "fdf62bf1ae13d2aa4e8d1a22bf479a2323c5d91c23a2e9bdc0e4ca7e63628955"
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

f=cites(verified(7822,7823))
for a,b in [(3988,8701),(7410,8702),(7509,8703),(7751,8704),(7752,8705)]:
    ck('same ordinary '+str(a),f[a][1]==ref[str(b)][1],True)
    raw(b)
for i,k in [(9202,7140),(9203,7142),(9204,7181),(9205,7213),(9206,7578),(9207,7698)]:
    print('anchor',k,Path(f[k][0]).name)
    install(i,f[k])
for k in [5311,7182,7579,7699,7141,7143,7750]:
    if k in f:print('pointed kind',k,Path(f[k][0]).suffix)
for i in [9204,9206,9207]:
    rows=raw(i)
    desc(i,rows,lambda s:'A24' in s or any(word in s for word in ('分片','原序','Wayformer','无标签','预测','原岗','F ',' J','原件')))
    for k,(p,h) in cites(rows).items():
        if p.endswith(('.py','.sh','.md','.tsv')):print('sourced',i,k,Path(p).name)
desc(7706,verified(7706,7707),lambda s:'A24' in s or 'Wayformer' in s)
desc(9022,verified(9022,9023),lambda s:'REDUCED' in s)
desc(9039,verified(9039,9040),lambda s:'REDUCED' in s)
for i in (5117,5119):
    desc(i,raw(i),lambda s:'Wayformer' in s or 'A24' in s)
view(8285,'A24')
for i in (9205,8705):
    for n,s in enumerate(raw(i),1):print('manifest',i,n,clean(s))
for i in (8702,8703,8704):view(i)
print('RESULT: PASS')
