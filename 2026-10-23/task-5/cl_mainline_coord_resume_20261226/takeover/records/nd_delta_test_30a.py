"""P12 ND #12873 ND-only rebind. Administrative delta only."""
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
read(D/'nd_delta_plan_30a.txt','0c4c56f6d4d807a3d2d18bf24549a7a9765ad8f77d23e22530bd3ded5b33892c')
print('self',sys.argv[1])
print('plan 0c4c56f6d4d807a3d2d18bf24549a7a9765ad8f77d23e22530bd3ded5b33892c')
old=[read(D/'nd_book_29q5_12866_live.py','49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181')]
for k,former,prev,now in [('nd_frame_30a','nd_frame_29q5_12866_live','b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858','6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63'),
                         ('nd_issue_30a','nd_issue_q5_12866_live','fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2','4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7')]:
    raw=read(D/(k+'.py'),now)
    assert raw.replace(b'ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e',b'49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181').replace(b'nd_book_30a.py',b'nd_book_29q5_12866_live.py')==read(D/(former+'.py'),prev)
F=mdl('nd_frame_30a',read(D/'nd_frame_30a.py','6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63'))
Q=mdl('nd_issue_30a',read(D/'nd_issue_30a.py','4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7'))
B=F.B
M,G=1<<20,1<<30
assert F.BOOK==D/'nd_book_30a.py' and F.BOOK_PIN==Q.PINS['B']=='ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e'
assert sum(r[1]-r[2] for r in B._base)==12*G and B.CPU==23 and B.WRITE==(192*M,384)
dt=mdl('dt_book_30a',read(D/'dt_book_30a.py','a32c880d453b714b4c5d29ebdecaeebe242c3188af4ac8312f198721d27ecc82'))
assert dt.ref not in {r[0] for r in B._base}
registered=json.loads(read(D/'dt_reservation_30a.json','8d764cb8d4dfa94c7f5d72195ae816b701a78f1b71c8397e2686df0e0aa7f5b6'))
print('ND only; DT exited, former quote for disk comparison only.')
home=T/'cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241'
out=read(home/'stdout.txt',dt.OUT)
err=read(home/'stderr.txt',h(b''))
meta=read(home/'meta.json',dt.META)
read(dt.S/'HANDOFF_P12_29Q5_r2.md',dt.SCOPE)
assert read(dt.S/'CLAIMS_HANDOFF_P12_29Q5_r2.txt',dt.ACK).splitlines()[-1]==b'RESULT: PASS'
def frame(cap):
    return F.receive(number=12873,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,
                     stdout_pin=dt.OUT,meta_pin=dt.META,end=dt.end,scope_evidence=dt.SCOPE,
                     limits={k:(cap if k=='policy' else (None,None)) for k in B.finite.ROLES})[0]
def quote(f,extra=()):
    return Q.open_plan(B,f,attempt='synthetic-12873-live-delta-only',admitted_ns=time.time_ns(),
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
print('PASS synthetic 30A open_plan/choose at exact policy ceiling 400MiB/1088 nodes. Outstanding 208MiB/704 nodes. ND CPU23 192MiB/384 nodes. External UNKNOWN.')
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
print('RESULT: PASS - synthetic only. No debit, authority, private files, live ledger mutation, launch or network.')
