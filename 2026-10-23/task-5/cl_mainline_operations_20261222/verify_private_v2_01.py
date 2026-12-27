"""Independent local-only verification of the remote receipt, commit and two blobs. No second push or fetch."""
from pathlib import Path
import json,hashlib,subprocess
from datetime import datetime
D=Path(__file__).resolve().parent
T=D.parent
L=T/'cl1330_keyan10/wf/approval22/timestamp_pc01'
G=T/'cl141_timestamp_repo/repo'
C=L/'clone_v2_01'
H=lambda b:hashlib.sha256(b).hexdigest()
def read(p,h):
 b=p.read_bytes()
 assert H(b)==h,p.name
 return b
def git(root,*arg):
 return subprocess.check_output(['git','--no-optional-locks','--no-replace-objects','-C',str(root),*arg],timeout=20)
def s(root,*arg):return git(root,*arg).decode().strip()
base='9d45bd3c5a91d261275ee6e5f0204dab41aec850'
head='e1cbf1856df7eab9a6ecfa604c0f2b9e1438cb6d'
url='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
name='PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md'
dest='CL1330_Wayformer_nuPlan_7b_supplement_v2/'
pin='d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438'
p=read(D/name,pin)
files={dest+name:p,dest+'SHA256SUMS':(pin+'  '+name+'\n').encode('ascii')}
assert len(p)==11706 and H(files[dest+'SHA256SUMS'])=='da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65'
grant=read(D/'WF7B_V2_PRIVATE_REGISTRATION_20261222_r2.md','48f23acb3351eca3333aba4f1466973eb5ecf44457913e84163077d11fea2377')
a=read(D/'OWNER_PUSH_WF7B_V2_20261222.json','1cbbbad75c226c215d674efe634a6c1072f964c3ca6edd7c56efbf37e5df03a7')
assert H(a).encode() in grant and all(H(b).encode() in grant for b in files.values())
log=read(L/'registration_v2_01.txt','c4f3c9c462a24e93826edb7a48ab652e31a80194af064283017eb1a3587c72d1').decode().splitlines()
def event(phrase):
 ts,=[line.split()[0] for line in log if (' '+phrase) in line]
 return datetime.fromisoformat(ts)
assert len([l for l in log if ' ANONYMOUS_HTTP 401 GitHub request id present' in l])==2 and not any(' HOLD' in x for x in log)
assert H((L/'register_v2.py').read_bytes()) in log[0] and H(grant) in log[1]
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
t3,t4,j=action(10451)
assert all(i[v]==j[v] for v in ('began','access','issue','order','placement','spent'))
a1=datetime.fromisoformat(json.loads(read(D/'WF7B_PREINPUT_SEAL_20261222.json','ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'))['analysis_sealed_at'])
a2=datetime.fromisoformat(json.loads(read(D/'WF7B_JOINT_SEAL_20261222.json','c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5'))['sealed_at'])
c=datetime.fromisoformat(s(C,'show','-s','--format=%cI',head))
times=[a1,a2,t1,t2,event('AUTH '+H(grant)),t3,t4,c,event('PUSH_BEGIN '+head),event('PUSH_RETURN '+head),event('REMOTE '+url+' refs/heads/main '+head),event('INDEPENDENT_CLONE_PASS '+head)]
assert all(t<u for t,u in zip(times,times[1:]))
for k,b in files.items():print(k,len(b),H(b))
for label,t in zip('primary joint build_start_call build_return auth status_call status_return commit push_begin push_return remote_seen independent_clone'.split(),times):
 print(label,t.isoformat())
print('PASS. Exact two paths, both 100644. Build authorization only. Not evidence of label access or execution of the analyses.',datetime.now().astimezone().isoformat())
