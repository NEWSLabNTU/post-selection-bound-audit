"""Standalone paper counterexample, no model data. One scalar per 2D frame along the first axis."""
from fractions import Fraction as Q
from statistics import mean
import sys
print(sys.version,sys.argv,'Synthetic only: two windows, two 15-frame blocks. Both gates on, one allowed swap. Units arbitrary.')
def check(label,observed,expected):
    print(label,observed,'expected',expected,flush=True)
    if observed!=expected: raise RuntimeError(label)
u=tuple([9]*15+[11]*15+[11]*15+[9]*15)
z=(10,)*60
a=tuple([3]*15+[2]*15+[2]*15+[3]*15)
b=tuple([2]*15+[3]*15+[3]*15+[2]*15)
def L(x): return Q(sum(map(abs,x)),len(x))
def sub(r,s): return tuple(i-j for i,j in zip(r,s))
def aim(r,x): return Q(sum(((i>0)-(i<0))*j for i,j in zip(r,x)),len(x))
def stats(r,x):
    D=L(r)-L(sub(r,x))
    G=aim(r,x)
    return G,G-D,D,L(x)
v=sub(u,z)
check('same signed movement distribution at each horizon',all(sorted(a[j::30])==sorted(b[j::30]) for j in range(30)),True)
for name,x,slope,peak in [('A',a,Q(-1,2),Q(0)),('B',b,Q(1,2),Q(1,6))]:
    print('WORLD',name)
    def f(t): return L(v)-L(sub(v,[t*y for y in x]))
    for j in (0,30):
        st=slice(j,j+30)
        check('S: aim cost gain movement',stats(u[st],x[st]),(Q(5,2),0,Q(5,2),Q(5,2)))
        check('CG: aim cost gain movement',stats(u[st],z[st]),(10,1,9,10))
        check('prior correlation, S score, q=qmin, H_C, H_at_CG',
              (aim(u[st],(1,)*30),L(z[st])-L(sub(z[st],x[st])),L(sub(z[st],x[st])),max(0,stats(u[st],x[st])[2]),max(0,stats(v[st],x[st])[2])),(1,Q(5,2),Q(15,2),Q(5,2),0))
    check('full step',f(1),Q(-3,2))
    check('initial slope',aim(v,x),slope)
    check('right difference at 1/12',12*f(Q(1,12)),slope)
    check('reverse endpoint slope',aim(sub(v,x),tuple(-t for t in x)),Q(5,2))
    knots=sorted({Q(0),Q(1)} | {Q(r,d) for r,d in zip(v,x) if d and 0<Q(r,d)<1})
    check('knots',knots,[0,Q(1,3) if name=='B' else Q(1,2),1])
    print('exact endpoint and kink scores',[(str(t),str(f(t))) for t in knots])
    check('best gain, exact by linearity between knots',max(map(f,knots)),peak)
    check('same fixed third-step gain',f(Q(1,3)),slope/3)
    check('slope envelope',max(Q(0),slope*(f(1)+L(x))/(slope+L(x))),peak)
print('RESULT: PASS')