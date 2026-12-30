"""Offline adapter delta. All new transport and order inputs are synthetic."""
from pathlib import Path
from hashlib import sha256
from types import ModuleType
import sys
import json
import time
import copy

D = Path(__file__).resolve().parent
Q4 = (D.parents[2] / 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n' /
      'next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4')


def h(b): return sha256(b).hexdigest()


def need(c):
    if not c:
        raise AssertionError('fixture')


def checked(p,pin):
    b=p.read_bytes()
    need(h(b)==pin and p.resolve()==p)
    print(p.name,pin)
    return b


def load(p,pin):
    m=ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(checked(p,pin),str(p),'exec',dont_inherit=True),m.__dict__)
    return m


need(sys.version_info[:2]==(3,12) and sys.flags.isolated and sys.dont_write_bytecode)
checked(Path(__file__).resolve(),sys.argv[1])
checked(D/'nd_frame_29q5_plan.txt','9a9b471c7e15a3b37106f9e5f755b36beedbb6b046c413f1de6c67b8930d0ffa')
checked(Q4/'CALL_Q4.txt','16545d1d1fba43d4a5818198f614fcd3534029bf300f60a47bcb35275e490d5b')
Q=load(Q4/'issue_q4.py','6b23774ce231c5e56b7938df918b4a5075b3dc145a120a1d7b80401d4a2b77d7')
F=load(D/'nd_frame_29q5.py','89ae06581636fdd046d6827da81a153c2abb91b8164c58dd9c20dc2c8f8d3fc7')
B=F.B
prior=B.frame12860()
sample=json.loads(prior.stdout)
sample['frame']['sample']['end_ns'] += 1
sample['frame']['sample']['usable_bytes'] -= 4096
sample['frame']['home']['free_bytes'] -= 8192
sample['frame']['home']['free_inodes'] -= 4
for key in ('free','account_candidate'):
    sample['quota'][key][0] -= 8192
    sample['quota'][key][1] -= 4
fiction=h(b'unit test only, no issued evidence')
start=time.time_ns()
end=start+600*10**9


def fixture(data,**changes):
    out=B.receiver.wire(data)
    meta=dict(host='10.4.42.241',n=999999998,rc=0,request_sha256=B.receiver.REQUEST,
              stdout_sha256=h(out),stderr_sha256=h(b''),synthetic=True)
    raw=B.receiver.wire(meta)
    args=dict(number=meta['n'],stdout=out,stderr=b'',meta_raw=raw,wrapper_rc=0,
              stdout_pin=h(out),meta_pin=h(raw),end=end,scope_evidence=fiction,
              limits={k:(None,None) for k in B.finite.ROLES})
    return {**args,**changes}


def opening(frame):
    return Q.open_plan(B,frame,attempt='SYNTHETIC-ONLY',admitted_ns=start,
                       evidence=fiction,additional=())


frame,cmp=F.receive(**fixture(sample))
need(type(frame) is B.Frame and (cmp['delta_usable_bytes'],cmp['delta_free_bytes'],
     cmp['delta_free_inodes'])==(-4096,-8192,-4) and cmp['external']=='UNKNOWN')
p,q=opening(frame)
need(q['cpu']==23 and q['row'][3:]==(frame.sampled_ns,end))
print('synthetic replacement compared with #12860 and Q4.open_plan OK')
M=1<<20
rows=dict(other_control=(32*M,0,64,0),other_private=(16*M,0,18,0))
# Cost fields and evidence flags fabricated only for this isolated fixture.
decision=Q.choose(B,p,q,rows=rows,directory_and_metadata_bytes=M,max_decimal_digits=4300,
                  owner_costs_checked=True,deployment_bound=True,observer_bound=True)
terms,_=Q.handover(B,p,decision,B.reservation(p))
task=terms['chosen'][0]
need('rss_limit' not in task and B.desk.U.b.Need(**task).rss_limit==32<<30)
try:
    Q.check_terms(q,terms)
except KeyError as err:
    need(err.args==('rss_limit',))
    print('UNRESOLVED Q4 consumer defect confirmed: check_terms KeyError rss_limit')
    print('asdict excludes property. Need(**task).rss_limit verified at 32 GiB')
else:
    raise AssertionError('Unexpected behavior with pinned Q4')


def reject(name,subject,**kwargs):
    try:
        subject(**kwargs)
    except ValueError as exc:
        print('rejected',name,str(exc))
    else:
        raise AssertionError(name)


for key,value in [('number',12860),('stdout_pin','0'*64),('meta_pin','a'*64),
                  ('stderr',b'!'),('wrapper_rc',False),('end',start-1),
                  ('end',float(end)),('scope_evidence',''),('limits',{})]:
    reject(key,F.receive,**fixture(sample,**{key:value}))
args=fixture(sample)
raw=args['stdout']+b'\n'
meta=json.loads(args['meta_raw'])
meta['stdout_sha256']=h(raw)
m=B.receiver.wire(meta)
reject('newline',F.receive,**fixture(sample,stdout=raw,stdout_pin=h(raw),meta_raw=m,meta_pin=h(m)))
for issue in ('unit','placement','masked','same-generation'):
    patch=copy.deepcopy(sample)
    if issue=='unit':patch['unit']=0
    if issue=='placement':patch['frame']['placement']=fiction
    if issue=='masked':
        patch['quota'].update(status=['active','unknown','unknown'],account_candidate=[None,None])
    if issue=='same-generation':patch['frame']['sample']['end_ns']=prior.sampled_ns
    reject(issue,F.receive,**fixture(patch))
limits={k:(None,None) for k in B.finite.ROLES}
limits['policy']=(300*M,1000)
restricted,_=F.receive(**fixture(sample,limits=limits))
reject('known cap',opening,frame=restricted)
print('15 rejection cases. No new real frame, reservation, debit, installation or station use.')
print('RESULT: adapter PASS. DOWNSTREAM Q4 check_terms HOLD')
