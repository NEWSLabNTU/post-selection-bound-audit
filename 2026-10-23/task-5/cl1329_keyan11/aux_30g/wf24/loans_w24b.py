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
 "8842": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "8843": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "9028": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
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
 ],
 "9210": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/CLAIMS_HANDOFF_WF_A24_29P.txt",
  "40faa54c2a599a55bc64d19a730423a64fe671ea0408e1737cc9c552b27a7e6c"
 ],
 "9211": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_SEPARATE_CELLS_29C.txt",
  "884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38"
 ],
 "9212": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/CLAIMS_HANDOFF_WF_29Q.txt",
  "34060afa2c2774474a4b515ba32d3c7bea3337998f2cd7fe0c18b8c01f188136"
 ],
 "9216": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "9217": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "9218": [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 "9219": [
  "cl1328_wf_origin/aux_29l_envelope/HANDOFF_WF01_ENVELOPE.md",
  "0f86f6fdac5abb669838958e11adfbb13480d7b2516844067750c35f4c54a870"
 ],
 "9220": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "9221": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "9231": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "9232": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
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
p=cites(verified(9204,9210))
verified(9206,9212);verified(9207,9211)
roles=cites(verified(9039,9040))
for i,k in [(9218,5512),(9219,5630),(9042,5635),(9043,5639)]:
    ck('same wf01 '+str(k),roles[k][1]==ref[str(i)][1],True)
install(9233,roles[5513])
install(9234,p[7103])
if 5631 in roles:ck('same receipt',roles[5631]==p[7103],True)
s=cites(verified(9218,9233));a=cites(verified(9219,9234))
for i,k in [(9235,5310),(9236,5313),(9237,5316)]:install(i,s[k])
for i in (9235,9236,9237):
    view(i,r'^def |^class |^\s*(?:for |if |with |print\()|\.py|\.json|\.zip|wfledger|\.sh')
for i in (9231,9232,8842,8843):
    view(i,r'^def |^class |^    def |\.npz|INDEX|shard|action.*(slot|candidate)|pred_type|read_bytes|domain|RANGE|\.arrays\(')
view(9216,'',93,145)
view(9217,'',714,762)
view(9217,'',358,375)
view(9220,'',469,490)
view(9221,'',163,183)
view(9043,'',205,247)
view(9042,r'(^def |^class |^    def |\.rows\(|error|record|draw|b7|REDUCED|original|consume|expected|source_pin)')
view(9028,r'^def |WF_ROOT|\.rows|inputs|receipt|marker|rr\s*=|sizes')
view(8701,'',60,81)
lock=raw(8705)[1:]
ck('q5 lock count',len(lock),13)
for i in (8701,8702,8703,8704):
    p,h=ref[str(i)]
    ck('ordinary fixed endpoint '+str(i),[(l.split('\t')[1].replace(chr(92),'/'),l.split('\t')[-1]) for l in lock if h in l]==[(p.replace(chr(92),'/'),h)],True)
def fn(i,k):
    rows=raw(i)
    f=next(f for f in ast.parse('\n'.join(rows)).body if isinstance(f,ast.FunctionDef) and f.name==k)
    return f
def dump(i,k):
    return ast.dump(fn(i,k),include_attributes=False)
print('resolver source AST same wf01 job_g_wf',dump(9042,'wf_path')==dump(9028,'wf_path'))
print('resolver source AST same deep job_g_wf',dump(9217,'wf_path')==dump(9028,'wf_path'))
def literals(i):
    return {a.targets[0].id:a.value for a in ast.parse('\n'.join(raw(i))).body if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name)}
def strings(i):
    return [a.value for a in ast.walk(ast.parse('\n'.join(raw(i)))) if isinstance(a,ast.Constant) and type(a.value) is str]
root=ast.literal_eval(literals(9217)['WF_ROOT'])
for i in (9028,9042):
    print('same bound WF root literal',i,root in strings(i))
print('result signature',ast.dump(fn(8704,'wayformer').args,include_attributes=False))
print('RESULT: PASS')
