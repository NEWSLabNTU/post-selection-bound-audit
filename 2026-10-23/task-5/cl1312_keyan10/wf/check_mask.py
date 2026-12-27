"""PC interface regression only. No worker execution or data/control access."""
from pathlib import Path
import sys
from itertools import product
from types import SimpleNamespace as NS
import numpy as np
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parents[1]/'cl1311_keyan10/reading/r2')]
import paper_r2 as paper, same_pass as r2
S=paper.SEEDS
N=paper.N
ids=tuple(range(N))
roster=NS(ids=ids,source=ids,eligibility=(ids,9))
def summary(ps,ordered,errors,M):
    ok=tuple(k for k in S if ps[k].gate['pass'])
    means=[float(errors[k].mean()) for k in ok]
    ref=20261007 if 20261007 in ok else min(ok,default=None)
    delta=sum(means)/len(means)*.01 if len(ok)>1 else None
    val=(0.,-1.,1.)
    ep={k:dict(per=dict.fromkeys(ok,val),joint=val if delta else None,state='E') for k in ('W1','W2','W3','W4')}
    return dict(passers=ok,Delta=delta,m=(float(errors[ref].mean())*.01 if ok else None),endpoint=ep)
def decompose(ps,r,M,band):
    v=dict.fromkeys(r2.COLS,(0.,-1.,1.))
    return dict(per=dict.fromkeys(r['passers'],v),joint=v if r['Delta'] else None)
three=NS(dual=NS(COLUMNS=r2.COLS,summarize=decompose),SEEDS=S,compact=lambda result,n,e:result)
core=NS(independent=NS(compare_indices=lambda *a:None),joint=NS(summarize=summary,band=None))
for mask in product((False,True),repeat=3):
    ok=tuple(s for s,z in zip(S,mask) if z)
    seq=[]
    for s in S:
        f=paper.SeedSink(three,s,roster,0.)
        f.stage='observed';f.e=dict(n=5,E_m=2.)
        a=np.array([0])
        z=NS(gate={'pass':s in ok},stats=('pass',s),archive=('archive',s),W1=a,W2=a,W3=a,W4=a,placebo=({},))
        assert f.finish_in_seed_only(s,z,np.full(N,float(s%100)),dict(n=6,T_m=1.) if s in ok else None)
        assert (f.reduced[2] is not None)==(s in ok)
        seq.append(f.reduced)
    sink=[]
    result=paper.combine(r2,three,core,roster,None,NS(take_once=lambda *args:seq),
                         lambda m,k,rows:sink.append((k,len(rows))) is None)
    ref=S[1] if S[1] in ok else min(ok,default=S[1])
    assert result.threshold==(ok,sum(s%100 for s in ok)/len(ok)*.01 if len(ok)>=2 else None,ref,ref%100*.01)
    assert result.gates=={s:('pass' if s in ok else 'archive',s) for s in S}
    assert sink==[(ok,(len(ok)+int(len(ok)>1))*8)]
    if len(ok)>=2:assert result.internal['direction'][1][-1]=='same_at_least_half'
p={s:({'n':5,'E_m':2.},{'n':6,'T_m':1.}) for s in S}
p[S[0]]=({'n':4},{'n':6,'T_m':1.})
assert paper.direction_of(p)[1] is None
print('PASS 8 artificial pass masks, zero-pass archive reference 07, failure vector exclusion, one recipient, 0.5 equality and n=4 suppression. Mock stats only. No worker, scientific positive control or data.')
