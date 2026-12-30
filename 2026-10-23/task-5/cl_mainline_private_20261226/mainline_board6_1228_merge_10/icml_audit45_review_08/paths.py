"""R4: counterexample and arithmetic checks, deterministic synthetic trajectories only.
python -B -u <folder>/paths.py. No data or quoted summaries are used as targets.
A single frame is repeated for all evaluation instants. Euclidean norms averaged over frames.
The three donor speeds each have 201 identical errors; all centers unique."""
import sys
from math import dist,fsum,sqrt
from statistics import median
from fractions import Fraction as F
print(sys.version)
def avg(x):
    x=list(x)
    return fsum(x)/len(x)
p=4
def local_costs(a,targets):
    return avg(dist(a,(y,0)) for y in targets)
def test(J):
    # The three speeds differ, in each group the first J neighbors are its own point mass.
    donors=[x for x in [-1,0,1] for _ in range(201)]
    center=median(donors)
    aligned=[x-median([x]*J) for x in donors]
    common=[e-median(aligned) for e in aligned]
    raw=[e-center for e in donors]
    r0=p+center
    sums=[]
    print('J',J,'row details in each speed group. Q local; M nearest; N r4 common; P raw; O r3 common; N0 r4 common at raw center; M0 nearest at raw center')
    for x in (-1,0,1):
        m=p+x
        menu=[(m+1,0),(m,4/5)]
        sets=[[m]*J,[m],[m+v for v in common],[p+v for v in donors],[m+v for v in raw],[r0+v for v in common],[r0]]
        errs=[[local_costs(a,t) for a in menu] for t in sets]
        picks=[min(range(2),key=lambda i:v[i]) for v in errs]
        scores=[local_costs((0,0),t)-min(e) for t,e in zip(sets,errs)]
        gates=[int(z>0) for z in scores]
        actual=[m-dist((m,0),menu[k]) for k in picks]
        q,mi,n,b,o,n0,mi0=actual
        row=[n-mi,q-n,n-b,q-b,o-b,n-n0,n-o,mi-mi0,b-mi0]
        print('local, pooled centers',m,r0,'risks r4 and raw',errs[2:4],'choices',picks,'gates',gates,'T H K total raw-center recentered-center change-of-shape nearest-center pool-score',row)
        print('expect gates 1, exact telescoping errors 0 observed',gates,(q-n)+(n-b)-(q-b),(n-b)-(n-o)-(o-b),(n-b)-(n-mi)-(mi-mi0)+(b-mi0))
        assert all(gates) and abs((n-b)-(n-mi)-(mi-mi0)+(b-mi0))<1e-12
        if x==0:
            print('equal centers. expected local loss b=.8<1, pooled a=1<(2sqrt(1.64)+.8)/3 observed',errs[2],errs[3])
            print('expected R4 K=1/5 with zero pure changes at either fixed shape; observed',n-b,o-b,n-n0)
            assert abs(n-b-1/5)<1.e-12 and abs(o-b)+abs(n-n0)<1.e-12
        sums.append(row)
    results=list(map(avg,zip(*sums)))
    print('three-speed means T H K total raw-center recentered-center change-of-shape nearest-center pool-score',results)
    target=[0,0,2/15,2/15,-1/15,1/15,1/5,1/15,-1/15]
    print('expected',target,'observed max gap',max(abs(v-w) for v,w in zip(target,results)))
    assert max(abs(v-w) for v,w in zip(target,results))<1e-12
for J in (201,101):test(J)
print('Separate verification for an action change versus an action-rate change. Exact fractions.')
def gates(pred,real):
    menu=(2,8)
    def action(t):
        def risk(d): return sum(abs(y-d) for y in t)/F(len(t))
        d=min(menu,key=risk)
        return d,int(risk(0)>risk(d))
    p,ap=action(pred)
    terms=[]
    for x,y in zip(pred,real):
        q,a=action([x])
        g=lambda d:abs(y)-abs(y-d)
        h=F(a*(g(q)-g(p)));switch=F((a-ap)*g(p));full=F(a*g(q)-ap*g(p))
        bound=abs(a*q-ap*p)
        terms.append([h,switch,full,F(a*abs(q-p)),F(bound)])
        assert h+switch==full and abs(full)<=bound
    return [sum(k)/len(terms) for k in zip(*terms)]
for x,y,e in [([8,0,2],[F(26,5),2,2],[F(2,15),F(-2,3),F(-8,15)]),([4,0,2],[4,-2,2],[0,F(2,3),F(2,3)])]:
    vals=gates(x,y)
    print('expected within gate, act difference and policy total',e,'observed, followed by within-gate cap and actual policy cap',vals)
    assert vals[:3]==e
# F1 needs masking of c on closed windows, as does the predicted comparison score.
m=F(1); d=F(3); c=abs(m-d); gate=int(abs(m)>c)
print('closed action, m=1 d=3 threshold=0. expect c=2, A*c=0, actual same-mask contrast=0. observed',c,gate*c,gate*(abs(m-m)-c))
assert gate==0 and c==2
print('PASS')