"""P12 ND #12866 live DT reservation rebind. Administrative delta only."""
import sys, time
from pathlib import Path
from hashlib import sha256
from types import ModuleType
import json
D=Path(__file__).resolve().parent
T=D.parents[2]
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode
assert sys.version_info[:2]==(3,12)
def h(x):return sha256(x).hexdigest()
def read(path,pin):
    b=path.read_bytes()
    assert path.resolve(strict=True)==path and h(b)==pin, path.name
    return b
def mdl(name,src):
    m=ModuleType(name)
    m.__file__=str(D/(name+'.py'))
    exec(compile(src,m.__file__,'exec',dont_inherit=True),m.__dict__)
    return m
assert len(sys.argv)==2
read(Path(__file__).resolve(),sys.argv[1])
read(D/'nd_rebind_12866_live_plan.txt','50c98e7635fd088618c21079f733ce8924b0d35e4dcf2f24bb95c75aeebedcaf')
print('self',sys.argv[1])
print('plan 50c98e7635fd088618c21079f733ce8924b0d35e4dcf2f24bb95c75aeebedcaf')
pins=(
('nd_book_29q5_12866','8b87a49a6220768b0fbcceb8d9148752f1c154039e87d3b205f87d2f97f0dae3','49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181'),
('nd_frame_29q5_12866','e7b2adcae945c5c910211f9069109594ca4dd330c6a669124baf3a8ec0ec09fd','b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858'),
('nd_issue_q5_12866','d0f9e09f883acbe78e54b28efc66b451937e471faba513ce72dfee00cd651298','fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2'))
old=[read(D/(name+'.py'),a) for name,a,b in pins]
live=[read(D/(name+'_live.py'),b) for name,a,b in pins]
for name,a,b in pins:print(name+'_live.py',b)
first=live[0].index(b'# DT Q05 ref')
last=live[0].index(b'\n',live[0].index(b'_base = dt.other'))
restored=live[0][:first]+b'_base = dt.other + ((dt.ref, TREE, 0, 64*M, 64),)'+live[0][last:]
assert restored.replace(b'booked=((desk.DT, DT_REF, 22),)',b'booked=((desk.DT, dt.ref, 22),)')==old[0]
assert live[0].count(b'booked=((desk.DT, DT_REF, 22),)')==1
for i in (1,2):
    reversion=live[i].replace(h(live[0]).encode(),h(old[0]).encode())
    assert reversion.replace(b'nd_book_29q5_12866_live.py',b'nd_book_29q5_12866.py')==old[i]
print('Exact delta: one DT row and CPU22 ref, frame filename/pin, issue pin. Other bytes unchanged.')
dt=mdl('dt_book_29q5',read(D/'dt_book_29q5.py','24d17f3e2024e1573f0744f1abea7fbd53fbb1526dfa3c049363b31fd127a15f'))
registered=json.loads(read(D/'dt_reservation_29q5.json','f9c458aa8874decdadc0b01a0d69866926988e39813492b5970a9ed04ab617d1'))
assert json.loads(json.dumps(dt.reservation()))==registered
F=mdl('nd_frame_29q5_12866_live',live[1])
Q=mdl('nd_issue_q5_12866_live',live[2])
B=F.B
M,G=1<<20,1<<30
assert F.BOOK==D/'nd_book_29q5_12866_live.py' and F.BOOK_PIN==Q.PINS['B']==h(live[0])
assert B.DT_REF==registered['ref']==dt.ref and dt.ref!=B.dt.ref and registered['cpu']==22
assert B.CPU==23 and B._base[:-1]==dt.old.other==B.dt.other and len(B._base)==3
assert dt.extra==(16*M,512) and dt.budget==(64*M,64) and dt.peer==B.WRITE==(192*M,384)
assert B._base[-1]==(registered['ref'],registered['resources']['allocated_bytes'],0,80*M,576)
assert sum(r[1]-r[2] for r in B._base)==48*G
assert dt.nd not in {r[0] for r in B._base} and B.dt.ref not in {r[0] for r in B._base}
print('DT Q05 independent projection equals prior registration; CPU22 reserved. 3 prior rows 48GiB. DT disk 64+16 MiB and 64+512 nodes once.')
home=T/'cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241'
out=read(home/'stdout.txt',dt.OUT)
err=read(home/'stderr.txt',h(b''))
meta=read(home/'meta.json',dt.META)
read(dt.S/'HANDOFF_P12_29Q5_r2.md',dt.SCOPE)
assert read(dt.S/'CLAIMS_HANDOFF_P12_29Q5_r2.txt',dt.ACK).splitlines()[-1]==b'RESULT: PASS'
def frame(cap):
    return F.receive(number=12866,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,
                     stdout_pin=dt.OUT,meta_pin=dt.META,end=dt.end,scope_evidence=dt.SCOPE,
                     limits={k:(cap if k=='policy' else (None,None)) for k in B.finite.ROLES})[0]
def quote(f,extra=()):
    return Q.open_plan(B,f,attempt='synthetic-12866-live-delta-only',admitted_ns=time.time_ns(),
                       evidence=h(b'synthetic-only-not-an-actual-ledger'),additional=extra)
f=frame((400*M,1088))
plan,charge=quote(f)
assert charge['cpu']==23 and charge['placement']==registered['placement']
assert charge['resources']['commitments']==[list(v[:3]) for v in B._base]
result=Q.choose(B,plan,charge,rows=dict(other_control=(1<<25,0,32,0),other_private=(1<<24,0,18,0)),
                directory_and_metadata_bytes=1<<20,max_decimal_digits=4300,
                owner_costs_checked=True,deployment_bound=True,observer_bound=True)
assert result.outstanding==(208*M,704) and result.usable==B.WRITE and result.external=='UNKNOWN'
assert result.choice[2]=={B.CELL:charge}
assert charge['resources']['free_bytes']==registered['resources']['free_bytes']+128*M
print('PASS synthetic Q5 open_plan/choose at exact policy ceiling 400MiB/1088 nodes. Outstanding 208MiB/704 nodes. ND CPU23 192MiB/384 nodes. External UNKNOWN.')
def reject(call,expected):
    try:call()
    except ValueError as exc:
        assert exc.args==(expected,),exc
        print('PASS reject',expected)
    else:raise AssertionError('accepted '+expected)
reject(lambda:Q.code(old[0],'B'),'q4-binding')
reject(lambda:quote(f,(B._base[-1],)),'duplicate commitment')
reject(lambda:quote(frame((400*M-1,1088))),'disk ceiling')
reject(lambda:quote(frame((400*M,1087))),'disk ceiling')
for name,a,b in pins:
    read(D/(name+'.py'),a)
    read(D/(name+'_live.py'),b)
print('RESULT: PASS - synthetic only. No debit, authority, private files, live ledger mutation, launch or network.')
