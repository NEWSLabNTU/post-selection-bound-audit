"""Exact upper enclosure for real-valued ADE differences of stored binary coordinates.
The output is rational mm; it is not a bound on a different scorer's floating point roundoff.
"""
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict
import numpy as np
SEEDS=(20261006,20261007,20261008)
UNIT=10**9  # ticks/mm. Upward round only for the certificate, not for decisions.
def check(x):
    if not x:raise ValueError("bound invalid")
def ticks(x,y):
    # Ceiling of the Euclidean distance per frame in ticks. Scale from m.
    d=[]
    for a,b in zip(x,y):
        t=[F(float(i))-F(float(j)) for i,j in zip(a,b)]
        r=(t[0]**2+t[1]**2)*(1000*UNIT)**2
        d.append(0 if not r else isqrt((r.numerator-1)//r.denominator)+1)
    return tuple(d)
def mean(xs):
    return sum(xs,F(0))/len(xs)
def certificate(expected,pairs,emit):
    # expected = independently bound ordered (window, recording, vehicle_day) entries
    # pairs = one ordered iterable (system,window,release_A,release_B) for one comparison
    check(len(expected)==4817==len({k for k,r,d in expected}))
    check(len({(r,d) for k,r,d in expected})==len({r for k,r,d in expected}))
    it=iter(pairs)
    ans={}
    for s in SEEDS:
        cells=defaultdict(lambda:defaultdict(list))
        for key,rec,day in expected:
            system,k,x,y=next(it)
            check((system,k)==(s,key) and set(x)==set(y)=={'N6','S',2,3,5})
            check(all(a.shape==(30,2) and a.dtype==np.float64 and np.isfinite(a).all()
                      for a in [*x.values(),*y.values()]))
            d={a:ticks(x[a],y[a]) for a in x}
            emit(s,key,d)
            for base in ('N6','S'):
                for arm in (2,3,5):
                    # Both within-version contrasts exactly cancel when arms coincide.
                    same=np.array_equal(x[base],x[arm]) and np.array_equal(y[base],y[arm])
                    v=F(0) if same else F(sum(d[base])+sum(d[arm]),30*UNIT)
                    cells[base,arm,day][rec].append(v)
        for base in ('N6','S'):
            for arm in (2,3,5):
                ans[s,base,arm]=mean([mean([mean(a) for a in c.values()])
                    for (b,j,day),c in cells.items() if (b,j)==(base,arm)])
    check(next(it,None) is None)
    for b in ('N6','S'):
        for k in (2,3,5):
            ans['mean',b,k]=mean([ans[s,b,k] for s in SEEDS])
    return ans
