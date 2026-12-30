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
 "8971": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/j/DUTY_30J.md",
  "62f6cad82a25dd20a23e3a23b609d2622593a31ba782581fe3ea6f7dab2bdd89"
 ],
 "8972": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/j/CLAIMS_DUTY_30J.txt",
  "9017a0e20ab2c04e779e07bdb1ea360665aa086970f2d8f9daa0edc619bfd2e2"
 ],
 "8978": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/PRELAUNCH_CL1330.md",
  "7c33b79c56e4b3b6e6f1a55db73fb61aa1d702534e2aaa59e0e3ba57d317ada6"
 ],
 "8979": [
  "cl1330_keyan10/wf/REQUEST_WF241_CUDA.md",
  "d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93"
 ],
 "8980": [
  "cl1330_keyan10/wf/OWNER_WF241.md",
  "a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22"
 ],
 "9600": [
  "cl_mainline_coord_resume_20261226/takeover/P09_ATTACH_30J.md",
  "3164032fd3a14633d8c5cec22d68f1a6b771cf01a5b0cbed16328506e37ac499"
 ],
 "9601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_ATTACH_30J.txt",
  "485a0308c85fb4e9e73b23847756602b4b0dbbd5c4c1b9a8a7d1fb67b6b8a272"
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

verified(9600,9601)
duty=verified(8971,8972)
old,ask,answer=map(raw,(8978,8979,8980))
for target,i,markers in [
    (ask,5,('原端执行','科研（10）保管桌面记录')),
    (ask,7,('原 Wayformer 执行端','主线总表独审','不得替负责人作科学裁定')),
    (answer,1,('科研（10）','主线总表独审及原执行端','仅限开发集盲拟合')),
    (old,5,('no production invocation','This record grants nothing')),
    (old,29,('PC custodian owns','execution side handles')),
    (duty,10,('主线统筹','CL812','Wayformer')),
    (duty,12,('CL812','CL1001','草稿')),
    (duty,13,('尚未证实','持有','control.granted','control.unlock')),
    (duty,14,('旧号','reserve_batch'))]:
    ck('admin line '+str(i)+' '+str(markers),all(s in target[i-1] for s in markers),True)
for n in (65,66,67,119,120,121,122,123,124):
    l=old[n-1] if n<=len(old) else ''
    m=re.match(r'^(C\d+)\s*\|\s*(\w+)',l)
    roles=['cl812','cl1001','cl1330','cl1302','cl1206','keyan10','desktop','issuer','issue','authority','receipt','unlock','review','prelog','source','sign','manifest','binding','draft','owner','ticket','controlled','custodian','operator','projection']
    print('administrative citation at',n,m.groups() if m else '(no claim)',[s for s in roles if s in l.lower()])
print('Historical metadata only. Original package members, signatures and control materials never requested.')
print('RESULT: PASS')
