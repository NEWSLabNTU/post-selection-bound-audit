"""ADE sees frame marginals but not temporal coupling. Exact finite populations of 201 trajectories and same-action test.
No model data or random draws. python -B -u marginal.py. Synthetic mm."""
from math import dist,fsum,hypot,isclose
from collections import Counter
from statistics import mean
import sys
print(sys.version)
def L(t,d):return mean(dist(x,y) for x,y in zip(t,d))
def J(t,d):return mean(L(x,d) for x in t)
def scores(t,M):return [J(t,d) for d in M]
def agree(a,b):return isclose(a,b,abs_tol=1e-12)
def choice(xs):return min(range(len(xs)),key=xs.__getitem__)
m=((2.,2.),(2.,2.))*15
def x(a,b):return ((2.+a,2.),(2.+b,2.))*15
def y(a,b):return ((2.+a,2.),(2.,2.+b))*15
M=[x(.9,.5),x(.2,1.),x(.2,-.7),x(-1.,-1.),x(0.,.72),y(1.,1.)]
F=[x(1.,1.)]*80+[x(-1.,-1.)]*80+[m]*41
U=[x(1.,-1.)]*80+[x(-1.,1.)]*80+[m]*41
for t in range(30): assert Counter(i[t] for i in F)==Counter(i[t] for i in U)
def covariance(t):return mean((a[0][0]-2)*(a[1][0]-2) for a in t)
print('cross moment F and U, centered',covariance(F),covariance(U))
print('F risks',scores(F,M),'U risks',scores(U,M),'choices',choice(scores(F,M)),choice(scores(U,M)))
print('full mixture differs by at most',max(abs(a-b) for a,b in zip(scores(U,M),scores(U+F,M))),'expected 0')
assert scores(U,M)==scores(F,M)
# A shape signal on frame marginals despite common center. One offset dimension is enough.
def res_cost(t,d):
    def remainder(o,p,h):
        r=(p[0]-o[0],p[1]-o[1]);delta=(h[0]-o[0],h[1]-o[1])
        g=(r[0]*delta[0]+r[1]*delta[1])/hypot(*r) if hypot(*r)>0 else 0.
        B=dist(p,h)-hypot(*r)+g
        upper=min(2*hypot(*delta),hypot(*delta)**2/(2*hypot(*r))) if hypot(*r)>0 else 2*hypot(*delta)
        assert -1.e-12<=B<=upper+1.e-12
        return B
    return mean(mean(remainder(o,p,h) for o,p,h in zip(m,z,d)) for z in t)
A0=[x(1.,0.)]*80+[x(-1.,0.)]*80+[m]*41
A1=[x(0.,1.)]*80+[x(0.,-1.)]*80+[m]*41
M=[x(.5,0.),x(0.,.6)]
for name,t in [('X',A0),('Y',A1),('global',A0+A1)]:
    extra=[J(t,d)-J(t,m) for d in M]
    b=[res_cost(t,d) for d in M]
    print(name,'J minus minimum',extra,'actual remainder averages',b,'chosen',choice(extra),'expected equal costs')
    for a,c in zip(extra,b):assert agree(a,c)
print('Across two equally weighted groups the gain from local over common ranking is',(J(A1,M[0])-J(A1,M[1]))/2)
def sq(t,d):return mean(mean(dist(p,h)**2 for p,h in zip(z,d)) for z in t)
for t in [A0,A1,A0+A1]:
    sqex=[sq(t,d)-sq(t,m) for d in M]
    print('squared distance: framewise means also coincide here',sqex,'chosen',choice(sqex))
    assert agree(sqex[0],.5**2/2) and agree(sqex[1],.6**2/2)
print('PASS 30 frames 201 per group, comparison of expectations, not sample forecasts.')