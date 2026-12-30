"""Independent finite 2-D check of the centered projection and matched-scenario bracket.
Tiny rational direction distributions, including q=Y atoms. Standard math lengths.
No model predictions or target data."""
from itertools import product
from math import hypot,sqrt
from fractions import Fraction as F
import sys
print(sys.version)
def sub(x,z):return (x[0]-z[0],x[1]-z[1])
def norm(x):return hypot(*x)
def direction(x):
    n=norm(x)
    return tuple(t/n for t in x) if n else (0.,0.)
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def mean(p,x):return sum(u*v for u,v in zip(p,x))
def bary(p,x):return tuple(mean(p,v) for v in zip(*x))
probs=[(.2,.3,.5),(.25,.25,.5),(.4,.2,.4)]
menus=[[(0,0),(1,0),(-1,1)],[(0,0),(3,1),(1,-3),(-2,-1)],[(0,0),(1,1)]]
outcomes=[[(0,0),(-1,2),(1,1)],[(-3,0),(0,0),(3,0)],[(1,1),(1,-1),(2,-1)]]
def verify():
    failures=0; cases=0; eq=0; err=0.; hits=0; centered=0
    for p,A,Y,q in product(probs,menus,outcomes,[(0,0),(1,1),(2,0)]):
        G=[[norm(sub(y,q))-norm(sub(y,a)) for y in Y] for a in A]
        V=[mean(p,values) for values in G]
        Z=[direction(sub(y,q)) for y in Y]
        b=bary(p,Z)
        variance=sum(w*dot(sub(z,b),sub(z,b)) for z,w in zip(Z,p))
        R=max(norm(sub(a,q)) for a in A)
        h=lambda z:max(dot(z,sub(a,q)) for a in A)
        hits+=int(q in Y)
        centered+=int(norm(b)<1e-10)
        prev=float('inf')
        for m in range(1,5):
            U,L,W=0.,0.,0.
            for panel in product(range(len(p)),repeat=m):
                mass=1.
                for i in panel:mass*=p[i]
                w=[panel.count(i)/m for i in range(len(p))]
                vals=[mean(w,g) for g in G]
                winner=max(range(len(A)),key=vals.__getitem__)
                U+=mass*vals[winner]
                L+=mass*V[winner]
                W+=mass*h(bary(w,Z))
            ceiling=h(b)+R*sqrt(variance/m)
            delta=max(L-max(V),max(V)-U,U-prev,U-W,W-ceiling)
            eq+=int(abs(W-ceiling)<=1e-10)
            err=max(err,delta)
            failures+=int(delta>1e-10)
            cases+=1
            prev=U
    print('finite cases observed',cases,'expected 324')
    print('zero residual laws observed',hits,'expected positive. Zero mean direction laws observed',centered,'expected positive')
    print('max numerical overrun observed',err,'expected <=1e-10')
    print('violations observed',failures,'expected 0')
    print('equality instances last bound',eq)
    assert cases==324 and hits>0 and centered>0 and failures==0
verify()
print('RESULT: PASS')
