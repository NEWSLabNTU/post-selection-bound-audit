"""Local decision boundaries only. No loader or production code."""
from pathlib import Path
from types import SimpleNamespace
from auxiliary import SEEDS,SEARCH,decide,SECOND,THIRD,curve
raw=(Path(__file__).resolve().parents[2]/'cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md').read_bytes()
gate=dict.fromkeys(SEEDS,True)
r=dict.fromkeys(SEEDS,.35)
q={(s,k):(.5,.7) for s in SEEDS for k in SEARCH}
n={(s,k):(.8,.9) for s in SEEDS for k in ('S','Sprime')}
def call(b=q,c=n,v=gate,a=r,g=gate):
    return decide(raw,g,b,v,a,r,c)
assert call()[0][0]=='numbers' and call()[1][0]=='W290'
only={k:((.51,.8) if k[1]=='N1b' else val) for k,val in q.items()}
assert '31L all-object' in call(only)[0][1][0] and '31-larger' in call(only)[0][1][1]
assert call(dict(list(only.items())[1:]))[0][0]=='numbers_missing'
assert call(dict.fromkeys(q,(0,.2)))[0][0]=='low'
assert call(c=dict.fromkeys(n,(.5,.8)))[1][0]=='W294'
assert call(c=dict.fromkeys(n,(0,.2)))[1][0]=='W298'
assert call(c={(SEEDS[0],'S'):(-.2,0)})[1][0]=='numbers_missing'
w={(s,k):(None,-.01) for s,k in reversed(list(n)[1:4])}
tag,words=call(c=w)[1]
assert tag=='investigate_negative' and len(words)==3
assert '20261006' in words[0] and '20261007' in words[1] and 'S has' in words[1]
assert call(c=w,a={})[1][0]=='investigate_prerequisite'
missing={**gate,SEEDS[0]:False}
assert call(c=w,v=missing)[1][0]=='investigate_prerequisite'
assert all(z[0]=='not_applicable' for z in call(g=missing))
def record(stage,fields):
    return SimpleNamespace(seed=SEEDS[0],stage=stage,support='c'*64,summary=dict.fromkeys(fields,None))
a,b=record(2,SECOND),record(3,THIRD)
assert len(curve(SEEDS[0],'c'*64,a,b))==8
b.summary['N1',100]=None
try:curve(SEEDS[0],'c'*64,a,b)
except ValueError:pass
else:raise AssertionError('duplicate 100 mm')
print('PASS local summary branch boundaries only. No #9/#10 estimates, qualification, figures or data access.')
