"""Independent local-only verification of the remote receipt, commit and two blobs. No second push or fetch."""
from pathlib import Path
import json,hashlib,subprocess
from datetime import datetime
D=Path(__file__).resolve().parent
T=D.parent
L=T/'cl1330_keyan10/wf/approval22/timestamp_cal_pc01'
G=T/'cl141_timestamp_repo/repo'
C=L/'clone_cal_01'
H=lambda b:hashlib.sha256(b).hexdigest()
def read(p,h):
 b=p.read_bytes()
 assert H(b)==h,p.name
 return b
def git(root,*arg):
 return subprocess.check_output(['git','--no-optional-locks','--no-replace-objects','-C',str(root),*arg],timeout=20)
def s(root,*arg):return git(root,*arg).decode().strip()
base='e1cbf1856df7eab9a6ecfa604c0f2b9e1438cb6d'
head='5c74e345095d0bb36a3beab1b0944e7a9f93b20e'
url='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
name='PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md'
dest='CL1330_Wayformer_nuPlan_7b_calibration_cosine_v1/'
pin='e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10'
p=read(D/name,pin)
files={dest+name:p,dest+'SHA256SUMS':(pin+'  '+name+'\n').encode('ascii')}
assert len(p)==11146 and H(files[dest+'SHA256SUMS'])=='5b3bd30a808a9a5aa08cf7c944bca13956e536a7b4bbfe070138fd0241361ba6'
grant=read(D/'WF7B_CAL_PRIVATE_REGISTRATION_20261222.md','18679a985396eadfac5258e889cabd5782f13ad04392f0647787e648486e4be5')
a=read(D/'OWNER_PUSH_CAL_AND_K7_20261222.json','354cc8f7d35f5467182040dbc6cfc1c0167ddca6bdd0032c7082b1aa6f7a3bc6')
assert H(a).encode() in grant and all(H(b).encode() in grant for b in files.values())
log=read(L/'registration_cal_01.txt','1f3119ff105925941af82ad86e9bc70ae4499c30e37de2cbd10075b06938d483').decode().splitlines()
def event(phrase):
 ts,=[line.split()[0] for line in log if (' '+phrase) in line]
 return datetime.fromisoformat(ts)
assert len([l for l in log if ' ANONYMOUS_HTTP 401 GitHub request id present' in l])==2 and not any(' HOLD' in x for x in log)
assert H((L/'register_cal01.py').read_bytes()) in log[0] and any(' AUTH '+H(grant)+' ' in z for z in log)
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
 assert s(root,'rev-parse',head+'^{tree}')=='d6a5bdc9d4c925703d32023a03954a4a36914f1f'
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
t3,t4,j=action(10452)
assert all(i[v]==j[v] for v in ('began','access','issue','order','placement','spent'))
a1=datetime.fromisoformat(json.loads(read(D/'WF7B_PREINPUT_SEAL_20261222.json','ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'))['analysis_sealed_at'])
a2=datetime.fromisoformat(json.loads(read(D/'WF7B_JOINT_SEAL_20261222.json','c151a9971f0df85354d3e3b423f88a2dd6c817303eec895d00173b24ef2787c5'))['sealed_at'])
c=datetime.fromisoformat(s(C,'show','-s','--format=%cI',head))
times=[a1,a2,t1,t2,t3,t4,event('AUTH '+H(grant)),c,event('PUSH_BEGIN '+head),event('PUSH_RETURN '+head),event('REMOTE '+url+' refs/heads/main '+head),event('INDEPENDENT_CLONE_PASS '+head)]
assert all(t<u for t,u in zip(times,times[1:]))
for k,b in files.items():print(k,len(b),H(b))
for label,t in zip('primary joint build_start_call build_return status_call status_return auth commit push_begin push_return remote_seen independent_clone'.split(),times):
 print(label,t.isoformat())
print('PASS. Exact two paths, both 100644. Prior two v2 objects unchanged. Receipt only. No scoring or retention authority.',datetime.now().astimezone().isoformat())
