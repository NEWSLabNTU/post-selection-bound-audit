"""Independent local-only verification of the remote receipt, commit and one new file and all four older blobs. No second push or fetch."""
from pathlib import Path
import json,hashlib,subprocess
from datetime import datetime
D=Path(__file__).resolve().parent
T=D.parent
L=T/'cl1330_keyan10/wf/approval22/timestamp_final_pc01'
G=T/'cl141_timestamp_repo/repo'
C=L/'clone_final_01'
H=lambda b:hashlib.sha256(b).hexdigest()
def read(p,h):
 b=p.read_bytes()
 assert H(b)==h,p.name
 return b
def git(root,*arg):
 return subprocess.check_output(['git','--no-optional-locks','--no-replace-objects','-C',str(root),*arg],timeout=20)
def s(root,*arg):return git(root,*arg).decode().strip()
base='5c74e345095d0bb36a3beab1b0944e7a9f93b20e'
head='064787b1eb976a07a8b02df8370834a5ac2ace45'
url='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
name='PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md'
dest='CL1330_Wayformer_nuPlan_7b_final_addendum_v1/'
pin='873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a'
p=read(D/name,pin)
files={dest+name:p}
assert len(p)==3316
grant=read(D/'WF7B_FINAL_PRIVATE_REGISTRATION_20261222_r2.md','35f391731a10e08ffd0a38a137a9c5fa901006be043f0dccdcbcf848a7e1e749')
proof=read(D/'CLAIMS_WF7B_FINAL_PRIVATE_REGISTRATION_20261222_r2.txt','14f0992c02e73b62b021624b85fa40b9f7f800f2cf2c7a1b0463d4206876c046')
assert proof.strip().endswith(b'RESULT: PASS') and H(grant).encode() in proof
a=read(D/'OWNER_WF7B_FINAL_ADDENDUM_20261222.json','3b16577dc23587c7945456e1f25aabb02bd29a2ea9477032d97880126a0dcf3d')
owner=json.loads(a)['item']
assert owner['id']=='01a29c4b-e60f-7ca0-bfe3-08c13b59b32d' and owner['content'][0]['text'].strip().splitlines()[-1]=='批准原会话写这一页最后增补，并推到同一私有登记仓库（只登记，不含接标签）'
assert H(a).encode() in grant and all(H(b).encode() in grant for b in files.values())
log=read(L/'registration_final_01.txt','90151ed4679b530eaaf8c498dccdd8feaf5c00d9b513bdde52e624b4576e7159').decode().splitlines()
def event(phrase):
 ts,=[line.split()[0] for line in log if (' '+phrase) in line]
 return datetime.fromisoformat(ts)
assert len([l for l in log if ' ANONYMOUS_HTTP 401 GitHub request id present' in l])==2 and not any(' HOLD' in x for x in log)
assert H((L/'register_final.py').read_bytes()) in log[0] and any(' AUTH '+H(grant)+' ' in z for z in log)
assert G.resolve()!=C.resolve() and G.resolve()==G and C.resolve()==C and not (C/'.git/objects/info/alternates').exists()
for root in (G,C):
 assert s(root,'rev-parse','HEAD')==s(root,'rev-parse','refs/remotes/origin/main')==head
 assert s(root,'remote','get-url','--all','origin')==url
 assert s(root,'show','-s','--format=%P',head)==base
 assert s(root,'diff-tree','-r','--no-commit-id','--no-renames','--name-status',base,head).splitlines()==sorted('A\t'+k for k in files)
 assert s(root,'ls-tree','-r','--name-only',head,'--',dest).splitlines()==sorted(files)
 for k,b in files.items():
  assert git(root,'cat-file','blob',head+':'+k)==b==(L/'staging'/k).read_bytes()
  assert s(root,'ls-tree',head,'--',k).startswith('100644 blob ')
 prior='CL1330_Wayformer_nuPlan_7b_supplement_v2/'
 expected={'PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md':'d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438','SHA256SUMS':'da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65'}
 for old,sha in expected.items():
  assert H(git(root,'cat-file','blob',head+':'+prior+old))==sha==H(git(root,'cat-file','blob',base+':'+prior+old))
 prior='CL1330_Wayformer_nuPlan_7b_calibration_cosine_v1/'
 expected={'PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md':'e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10','SHA256SUMS':'5b3bd30a808a9a5aa08cf7c944bca13956e536a7b4bbfe070138fd0241361ba6'}
 for old,sha in expected.items():
  assert H(git(root,'cat-file','blob',head+':'+prior+old))==sha==H(git(root,'cat-file','blob',base+':'+prior+old))
 assert s(root,'rev-parse',head+'^{tree}')=='0f4f9460d02dcd18c170f5417db32de73cd0db56'
 print('EXACT',root.name,head,base,s(root,'rev-parse',head+'^{tree}'))
assert not s(G,'status','--porcelain','--untracked-files=all')
def action(n):
 q=T/'cl131_post_seed2_tools/phase_b/ssh_log'/f'{n}_10.4.42.241'
 m=json.loads((q/'meta.json').read_bytes())
 assert m['n']==n and m['rc']==0 and read(q/'stderr.txt',m['stderr_sha256'])==b''
 c=json.loads(read(q/'stdout.txt',m['stdout_sha256']))
 assert c['status']=='STARTED'
 return datetime.fromisoformat(m['start']),datetime.fromisoformat(m['end']),c
t1,t2,i=action(10448)
t3,t4,j=action(10455)
assert all(i[v]==j[v] for v in ('began','access','issue','order','placement','spent'))
a1=datetime.fromisoformat(json.loads(read(D/'WF7B_PREINPUT_SEAL_20261222.json','ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'))['analysis_sealed_at'])
a2=datetime.fromisoformat(json.loads(read(D/'WF7B_JOINT_SEAL_20261222.json','c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5'))['sealed_at'])
c=datetime.fromisoformat(s(C,'show','-s','--format=%cI',head))
times=[a1,a2,t1,t2,t3,t4,event('AUTH '+H(grant)),c,event('PUSH_BEGIN '+head),event('PUSH_RETURN '+head),event('REMOTE '+url+' refs/heads/main '+head),event('INDEPENDENT_CLONE_PASS '+head)]
assert all(t<u for t,u in zip(times,times[1:]))
for k,b in files.items():print(k,len(b),H(b))
for label,t in zip('primary joint build_start_call build_return status_call status_return auth commit push_begin push_return remote_seen independent_clone'.split(),times):
 print(label,t.isoformat())
print('PASS. One path 100644. All four earlier v1 and v2 files unchanged. Receipt only. No scoring or retention authority.',datetime.now().astimezone().isoformat())
