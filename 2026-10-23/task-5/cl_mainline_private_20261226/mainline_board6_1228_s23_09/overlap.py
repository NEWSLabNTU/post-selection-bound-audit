"""Analytical caption check, Python stdlib only. Run python -B -u overlap.py.
No inputs, simulation or evaluation data. Assumes a full product of distinct
outgoing-incoming pairs, uniformly sampled without replacement."""
from fractions import Fraction as F
from math import comb
from collections import defaultdict
import sys

def exact(groups,size,k):
    m=groups*size
    z=comb(m,k)
    unique=groups*(1-F(comb(m-size,k),z))
    any_repeat=1-F(comb(groups,k)*size**k,z)
    return unique,any_repeat

def counts(groups,size,k):
    # Count ordered samples directly, by number of occupied groups.
    a={0:1}
    for j in range(k):
        b=defaultdict(int)
        for u,w in a.items():
            if u*size>j:
                b[u]+=w*(u*size-j)
            if u<groups:
                b[u+1]+=w*(groups-u)*size
        a=b
    return F(sum(u*w for u,w in a.items()),sum(a.values())),1-F(a.get(k,0),sum(a.values()))

print(sys.version)
print("Uniform subsets from a rectangular menu, only illustrative boundary counts. E = expected distinct agents, P = probability of at least one repeated agent.")
n=0
for slots in (31,14):
    for total in (32,44,65):
        outside=total-slots
        for k in (1,3,7,15):
            for label,g,s in [('in',outside,slots),('out',slots,outside)]:
                observed=counts(g,s,k)
                expected=exact(g,s,k)
                n+=1
                print("K=%d N=%d m=%d k=%d %s E,P observed=%.9f,%.9f expected=%.9f,%.9f exact_equal=%s"%(slots,total,outside,k,label,*observed,*expected,observed==expected))
                assert observed==expected
            if k==15:
                p=F(slots-1,slots*outside-1)
                p2=counts(outside,slots,2)[1]
                print("K=%d N=%d m=%d specified two share incoming observed=%.9f expected=%.9f"%(slots,total,outside,p2,p))
                assert p==p2
print("occupancy cases observed",n,"expected 48")
assert n==48
print("PASS")
