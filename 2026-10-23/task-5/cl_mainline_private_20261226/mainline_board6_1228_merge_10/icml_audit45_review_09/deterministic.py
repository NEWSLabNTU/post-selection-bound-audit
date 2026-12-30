"""Exact 1-D example embedded in 2-D, repeated over frames. No fitting.
The prior p=4 and kappa=1 are held fixed to isolate ranking. Every donor has a unique speed.
A noiseless step function supplies all donor and evaluation outcomes.
Compare two legal menus while holding the complete residual construction fixed.
Invocation: python -B -u deterministic.py, standard library only."""
from fractions import Fraction as F
from statistics import median
import sys
print(sys.version)
def mean(z):
    z=list(z);return sum(z,F(0))/len(z)
# Integer speed units are 0.0005. Query speed is 3.
def location(v):return -1 if v<2000 else (0 if v<6000 else 1)
pool=[2*t for t in range(201)]+[4000-2*t for t in range(201)]+[7999+2*t for t in range(201)]
query=6000
p=4;u=p+location(query)
def nb(v,j):
    return sorted(pool,key=lambda w:(abs(w-v),w))[:201][::j]
def vals(v,j):return [location(w) for w in nb(v,j)]
def square(menu,skip):
    h=[location(v)-median(vals(v,skip)) for v in pool]
    ell=vals(query,skip)
    res={'E':[e-median(h) for e in h], 'L':[e-median(ell) for e in ell]}
    c=[p+median([location(w) for w in pool]),p+median(ell)]
    print('expected medians',4,5,'observed',c,'donor location subtraction error expected 0 observed',max(map(abs,h)))
    print('expected counts for locations 0 and 1',[(100,101),(0,101)][skip-1],'observed',ell.count(0),ell.count(1))
    assert c==[4,5] and not any(h) and (ell.count(0),ell.count(1))==[(100,101),(0,101)][skip-1]
    gains={}
    for k,r in res.items():
        for i,m in enumerate(c):
            cost=lambda d:mean(abs(m+t-d) for t in r)
            ca,cb=map(cost,menu)
            assert ca!=cb and cost(0)>min(ca,cb)
            j=int(cb<ca)
            gains[k+str(i)]=abs(u)-abs(u-menu[j])
            print('law/center',k,i,'predicted costs',ca,cb,'gate pass expected True observed',cost(0)>min(ca,cb),'action',menu[j],'realized gain',gains[k+str(i)])
    a,b,h,k=[gains[s] for s in ['E0','E1','L0','L1']]
    out=b-a,k-h,h-a,k-b,k-h-b+a
    assert out[1]-out[0]==out[3]-out[2]==out[4]
    return out
allg=[]
for y in (4,5):
    menu=[y-F(3,4),y+F(1,10)]
    print('held-out exact u=5, menu',*menu)
    target=(0,F(17,20),-F(17,20),0,F(17,20)) if y==4 else (F(13,20),0,0,-F(13,20),-F(13,20))
    for skip in (1,2):
        out=square(menu,skip)
        ref=target if skip==1 else (target[0],target[0],0,0,0)
        print('CE CL H0 H1 gammaEL expected',*ref,'observed',*out)
        assert out==ref
        if skip==1:allg.append(out[4])
z=13*[allg[0]]+17*[allg[1]]
print('fixed mixture of menus expected signed 0 mean abs 221/300 observed',mean(z),mean(map(abs,z)))
assert mean(z)==0 and mean(map(abs,z))==F(221,300)
print('All checks on 603 donors and two menu variants at fixed centre forecasts passed. No claims about real targets or the learned gate.')