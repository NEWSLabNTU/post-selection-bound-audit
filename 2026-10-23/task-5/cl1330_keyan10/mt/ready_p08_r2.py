"""Research 10. One fresh original 241 handoff, no polling, SSH, ticket or launch.
Only the original operator may present this input, after verifying no new commitment
and confirming that lending the slot does not affect K6 or the next T1 handoff.
"""
import hashlib,json,sys,time
from pathlib import Path
from datetime import datetime

G=2**30
D=Path(__file__).resolve().parent
T=D.parents[1]
M=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt/training'
NATIVE='4179462c6ff7d083edadaf883d007c51747dd7af488dbf05de39e2cc6264e86a'
BASELINE='ca979cbf294a9203af156f0c912e88b68c2395b8ba6efcd2e9f7b88f1f863e10'
RULES={8:('share_p08.py','e82019b1d406af57728cd50855334f0f47e1ddbaa7bc4c570515dbb8fb20e254'),
       6:('share_p08_6g.py','b9433ec8974b5510855be6106a1d31a67b89009f3fc2aadd422d01229107c8b6')}
def need(v):
    if not v:raise ValueError('inconsistent handoff')
def exact(p,pin):
    data=p.read_bytes()
    need(hashlib.sha256(data).hexdigest()==pin)
    return data
def terms(lines):
    a,=[x.split() for x in lines if x.startswith('admit ')]
    need(a[::2]==['admit','ram','credit','net','room_after_8'])
    ram,credit,net,after=map(int,a[3::2])
    need(0<=credit<=70*G and net==ram+credit-94*G and after==net-8*G)
    gpu,=[x for x in lines if x.startswith('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f,')]
    free=int(gpu.split(',')[2].split()[0])
    k=next(i for i,l in enumerate(lines) if l.split()[:3]==['r','b','swpd'])
    need(all(len(s.split())==len(lines[k].split()) for s in lines[k+2:k+5]))
    samples=[dict(zip(lines[k].split(),map(int,l.split()))) for l in lines[k+2:k+5]]
    need(len(samples)==3)
    c,=[l.split() for l in lines if l.startswith('affinity ')]
    need(c[2]=='quota_effective')
    cap=min(float(c[1]),float(c[3]))
    available=cap*sum(s['id'] for s in samples)/300
    disk,=[l.split() for l in lines if l.startswith('statvfs ')]
    need(disk[3:]==['write_traverse','True'])
    enough=(net>=6*G and free>=4096 and available>=2 and
        not all(s['si']+s['so']>0 for s in samples) and int(disk[1])>=G and int(disk[2])>100)
    return (8 if net>=8*G else 6) if enough else None
def run(n,pin):
    need(n.isdecimal() and int(n)>10226)
    parent=T/'cl131_post_seed2_tools/phase_b/ssh_log'
    folder=parent/(n+'_10.4.42.241')
    meta=json.loads((folder/'meta.json').read_bytes())
    need((meta['n'],meta['host'],meta['rc'],meta['request_sha256'],meta['stdout_sha256'])==
         (int(n),'10.4.42.241',0,NATIVE,pin))
    need(0<=time.time()-datetime.fromisoformat(meta['end']).timestamp()<=240)
    exact(M/'handoff_c07.sh',NATIVE)
    rows=exact(folder/'stdout.txt',pin).decode().splitlines()
    previous=exact(parent/'10225_10.4.42.241/stdout.txt',BASELINE).decode().splitlines()[1]
    need(rows[1]==previous and json.loads(previous)['closed']=='c149b15adcb138e8eef48f6d30ce7502df47fe989b7f66c6a714aa6321a9241d')
    need(not any((M/file).exists() for file in ('p08.grant.json','p08.priority.json','issue_p08.sh')))
    plan=terms(rows)
    if plan is None:
        print('DEFERRED_NO_ISSUE')
        return
    name,h=RULES[plan]
    src=exact(D/name,h)
    print('PLAN_GIB',plan)
    exec(compile(src,name,'exec'),{'__file__':str(D/name),'__name__':'__main__'})
if __name__=='__main__':
    run(*sys.argv[1:])
