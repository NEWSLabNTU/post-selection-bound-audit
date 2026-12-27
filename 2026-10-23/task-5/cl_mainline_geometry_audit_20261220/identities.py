"""Synthetic geometry and aggregate arithmetic only. No model and no external data."""
from math import fsum, hypot, isclose
from itertools import product
from statistics import mean, median
from pathlib import Path
import hashlib
def same(x,y):
    assert isclose(x,y,rel_tol=2.e-11,abs_tol=2.e-11),(x,y)
def out(*args):print(' '.join(f'{x:.12f}' if isinstance(x,float) else str(x) for x in args))
print('self',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
R=[(1.,0.),(1.,0.),(-1.,3.),(-1.,-3.),(0.,1.),(0.,-1.)]
assert all(sorted(z)==sorted(-v for v in z) and mean(z)==median(z)==0 for z in zip(*R))
b=[mean(p[i]/hypot(*p) for p in R) for i in range(2)]
delta=mean(hypot(x,y)-hypot(x-.5,y) for x,y in R)
assert delta>0
out('symmetric coordinate marginals, zero mean and unique zero coord median: b, gain when moving left .5',*b,delta)
same(delta,(1+2*(10**.5-11.25**.5)+2*(1-1.25**.5))/6)
def split(r,d):
    x,y=r; u,v=d
    R=hypot(x,y); a=hypot(u,v)
    plus=hypot(x+u,y+v); minus=hypot(x-u,y-v)
    g=-(x*u+y*v)/R if R else 0.
    o=(minus-plus)/2; k=(plus+minus)/2-R
    same(R-plus,o-k); same(R-minus,-o-k)
    if plus+minus:same(o,g*(2*R/(plus+minus)))
    assert abs(o)+k<=a+1.e-10 and k>=-1.e-10 and R-plus<=g+1.e-10
    return R-plus,a,g,g-R+plus,o,k
pairs=list(product([-2.,-1.,-.5,0.,.5,1.,2.],repeat=2))
for e,d in product(pairs,repeat=2):split(e,d)
out('framewise checks',len(pairs)**2)
for a in [(-1.,.5),(-1.5,0.),(-1.9,-1.9),(-1.,-1.)]:
    out(a,'G d g g-G O K',*map(mean,zip(*(split((1.,0.),(v,0.)) for v in a))))
# Change the conditional odds of a positive residual.
# Conditional mean action gains vs origin for Y=-1/1, predictions 0, +/-1.
for tag in (0,1):
    q=.75 if tag else .5
    out('gain if P(+1)',q,'action +1',q*1+(1-q)*(-1))
# Weighted design with unequal weights. Analytic independent assignment vs pairing excluding self.
w=[.9,.1];d=[1.,10.]
actual=sum(a*b for a,b in zip(w,d))
donor=sum(w[i]*w[j]*d[j] for i in range(2) for j in range(2))
same(actual,donor)
out('matched weighted dose -> independent resampling -> swap without self',actual,donor,w[0]*d[1]+w[1]*d[0])
# Linear growth of optimal radial gain followed by saturation when amplitude cap is hit.
for c in [.2,.7,1.,1.4,3.]:
    out('projected length and best on cheap grid',c,max((c-abs(c-s),s) for s in [.05,.1,.2,.3,.5,.75,1.]))
# Pooled inequality check.
vS=6.3238356444; vN=2.5296724103; mS=45.8964200137; ln=38.8296552667
out('thinning excess at 2/3, all pooled vs unmodified N',vS*2/3-vN)
out('pooled threshold for 2x vs N, weight upper with 2x',2*vN/vS,ln/mS)
out('pooled .82 expected gain, movement',.82*vS,.82*mS)
out('same gain-efficiency iff M(N6) is',vN*mS/vS)
out('sample net gain per mm S',vS/mS)
print('PASS')
