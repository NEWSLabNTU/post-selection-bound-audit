"""New contrasts only. Dummy in-memory scalar inputs. No original executable or data."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import paired_candidate as q
from types import SimpleNamespace as Obj
from collections import namedtuple
Day=namedtuple('Day','city identity vehicle date value')
seen=[]
def mean(series):
    return [r._replace(value=q.average([s[i].value for s in series])) for i,r in enumerate(series[0])]
sig=lambda rows:tuple((x.city,x.identity) for x in rows)
support=(('x','1'),('y','2'))
token=Obj(signature=support)
def call(rows,stat,binding,*,theta):
    assert binding is token and not theta
    seen.append(1)
    return tuple(x.value for x in rows)
day=Obj(Day=Day,signature=sig,validated=lambda rows:rows,shared_mean=mean,call=call)
# Day 1 has two recordings, lengths 2 and 1. Day 2 has no common choice.
rows=(('a','x','1','v','d','r'),('b','x','1','v','d','r'),('c','x','1','v','d','u'),('d','y','2','z','w','m'))
def mask(t):
    return dict(system=dict(requested=2,selected=t,available=4,shortfall=int(t is None)))
def before(t):
    m=dict(acted=(1,1,0,0))
    return q.before(rows,dict(S=m,N6=m,W_S=mask([0,2]),W_N6=mask(t)))
def data(i):
    return {key:{q.N:4,q.WS:1 if key in 'ac' else 4,q.WN:(9+i if key=='a' else 4)} for key in 'abcd'}
f={s:before([0,1]) for s in q.SEEDS}
loss={s:data(i) for i,s in enumerate(q.SEEDS)}
meta,out=q.same_pass(f,loss,day,None,{support:token},lambda v,theta:len(v))
assert meta[q.SEEDS[0]]['both']==dict(count=1,mass=.125)
assert out[q.INTERSECTION]['average']['day']==(2.25,0.0)
assert out[q.INTERSECTION]['average']['point']==1.125
assert out[q.DIRECT]['average']['point']==1.125 and len(seen)==8
for t in ([1,3],None):
    a,b=q.contributions(before(t),data(0))
    assert b[q.INTERSECTION] is None and b[q.DIRECT] is not None
m=data(0)
m['a'][q.WN]=None
assert q.contributions(f[q.SEEDS[0]],m)[1][q.INTERSECTION] is None
print("Synthetic paired arithmetic and binding OK. No real bands or labels.")
