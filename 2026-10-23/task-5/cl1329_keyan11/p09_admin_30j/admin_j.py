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
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "8914": [
  "cl_mainline_coord_resume_20261226/takeover/SOURCE_DUTY_30J.md",
  "a950685b98fda44b12f6eef6aa21142e1f5f363fe80179ab92120f2956e82820"
 ],
 "8915": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_SOURCE_DUTY_30J.txt",
  "0ebc16090fc188e880a33549e467c3245fbca7435a89cb8983a05d1a17564692"
 ],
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
 "9527": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CONFIRM_J.md",
  "76127508fc0c0856d340b851087c8d78809261caa6a2124c3f6b82ad3c54af7a"
 ],
 "9528": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/CLAIMS_CONFIRM_J.txt",
  "de9a6ad8e5c1e3899f24c5aebba6ac212e33c9dacae544632beebf6310d121b0"
 ],
 "9529": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/j09/records/gate09.txt",
  "5ae994ba8436486013e615789ec011e83f9bd5ca7546ced13a8f9c4a40c7a632"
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

doc=verified(9600,9601)

raw(7012)
a={}
for row in raw(7013):
    if row.strip() and row.split()[0] in ('research-core','research-analysis'):
        name,h=row.split()
        read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
        print('version',name,h)
        a[name]=h
ck('both skills',sorted(a),['research-analysis','research-core'])

for i in (7012,7013,7014,7015,8971,8972,8978,8979,8980,8914,8915):ck('order '+str(i),cites(doc).get(i)==ref[str(i)],True)
ck('own item',('第三项' in doc[7] and '仅从自己既存普通行政登记' in doc[7]),True)
ck('no launch',('不接站' in doc[8]),True)
verified(9527,9528)
ck('first duty complete',raw(9529)[-1],'exit observed 0 expected 0')
prev=verified(8914,8915)
host=verified(8971,8972)
def admin(n,rows):
    for j,l in enumerate(rows,1):
        if l.startswith(chr(96)*3+'claims'):break
        if n==8971 and not re.search('科研|持有|原批|授权|签发|解锁|开发',l):continue
        if not l.strip() or l.startswith(('    ','| sha ','C89')):continue
        y=clean(l)
        y=re.sub(r'(?i)\b[0-9a-f]{8}-(?:[0-9a-f-]+)\b|(?:[A-Za-z0-9_./\\-]*[/\\])[A-Za-z0-9_./\\-]+|[A-Za-z0-9_@.\-]{24,}|[0-9]{10,}|[A-Za-z0-9_@.\-]+@[a-z0-9.]+','<withheld>',y)
        print('admin',n,j,y[:330])
for i in (8978,8979,8980):admin(i,raw(i))
admin(8971,host)
print('No secret, old issuance package, real member, session transfer, fresh control or activation requested.')
print('RESULT: PASS')
