"""Check a fixed library of outer and inner prediction inputs. No real fit, label or menu is read.
30 repeated Euclidean frames. A has true y=1 and direct G=(0,1), Z has true y=0 and pG=(0,.1) pre-gate.
N always abstains. All non-CG arms at the input to stacking are x-axis moves.
At every x weight, the optimal coefficient on CG is 1. Thus the objective reduces to absolute error in x.
Within a block, a nonnegative slope can be solved exactly over sorted breakpoints using rational arithmetic."""
import numpy as np
from fractions import Fraction as F
def ck(label,y,v):
    print(label,'observed',y,'expected',v);assert y==v
def total(rows,coef,j):
    return sum(abs(u[i]-coef*x[j][i]) for i in rows)
def fit(rows,j):
    candidates=sorted({F(0)}|{u[i]/x[j][i] for i in rows})
    vals=[total(rows,a,j) for a in candidates]
    best=min(vals)
    i=vals.index(best)
    assert vals.count(best)==1 and vals[0]-best > F(1,10**6)
    return candidates[i],tuple(zip(candidates,vals))
fold=[]; s=[]; t=[]; still=[]
for f in range(5):
    for i in range(13):
        fold.append(f);still.append(i==12)
        a,b=(F(1),F(1)) if still[-1] else ((F(1+i%2),F(2-i%2)) if f<2 else (F(1,4),F(1,4)))
        s.append(a);t.append(b)
u=s[:]; x=(s,t); coefs=[]
for f in range(5):
    idx=[i for i,h in enumerate(fold) if f!=h]
    a,_=fit(idx,0);b,details=fit(idx,1)
    print('fold',f,'W objective at all breakpoints',details)
    coefs.append((a,b))
ck('held-fold own and donor multipliers',coefs,[(1,1)]*2+[(1,F(1,2))]*3)
Z=[i for i,flag in enumerate(still) if flag]
ck('raw S=T on Z',[s[i]-t[i] for i in Z],[0]*5)
v=[s[i]*coefs[fold[i]][0] for i in Z]
w=[t[i]*coefs[fold[i]][1] for i in Z]
ck('V on Z',v,[1]*5);ck('W on Z',w,[1,1,F(1,2),F(1,2),F(1,2)])
z=[-F(3,4)]*2+[F(1)]*3 # x-directed dual; automatically orthogonal to the CG correction column
ck('polar W column dot',sum(a*b for a,b in zip(w,z)),0)
direct=F(5,65); mixed=sum(abs(1-b) for b in w)/65; certified=sum(z)/65
ck('R2Z, W-V on Z, R3Z primal, R3Z dual',[direct,mixed,mixed,certified],[F(1,13)]+[F(3,130)]*3)
ck('if raw T available with coefficient one',sum(abs(1-t[i]) for i in Z),0)
ck('scale mismatch charge',min(sum(abs(1-k*b) for b in w) for k in [0,1,2])/65,certified)
# Ten distinct synthetic copies of each scene. Same n=650, same supports, scale weights frozen.
# The multiplicity of A does not affect this Z statement, so use the exact multinomial projection.
p,q,_=np.random.default_rng(51173).multinomial(650,[2/65,3/65,60/65],2000).T
# Min at lambda=1 or 2. y adjustment zero. On primal 1 dual z=(-q/(2p),1); on primal 2 (-1,2p/q).
d=np.minimum(q,2*p)  # twice the gap summed over Z
dual=[]; dots=[]
for a,b in zip(p.tolist(),q.tolist()):
    if not a or not b:za,zb=F(0),F(0)
    elif b<=2*a:za,zb=-F(b,2*a),F(1)
    else:za,zb=-F(1),F(2*a,b)
    assert abs(za)<=1 and abs(zb)<=1
    dots.append(za*a+zb*b/2)
    dual.append(2*(a*za+b*zb))
ck('nonzero polar residuals exact',sum(x!=0 for x in dots),0)
ck('primal-dual disagreements across draws',sum(x!=y for x,y in zip(dual,d.tolist())),0)
ck('number certified positive R3Z',int(sum(d>0)),2000)
print('q025 (zero extended) observed',np.quantile(d/1300,.025),'expected > 0')
print('Scale-only example. No actual arm outcomes. No claim about optimizer rank with real input.')
print('RESULT: PASS')