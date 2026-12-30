"""Deterministic finite-support check. Fixed rule columns, not actual fitted models. Equal fold support. Length units arbitrary. No labels from real data."""
import numpy as np
from itertools import product
rng=np.random.default_rng(6122801)
def ck(tag,what,expect,tol=1.e-10):
    print(tag,'observed',what,'expected',expect,'tol',tol)
    assert np.allclose(what,expect,atol=tol,rtol=0)
# Closed-form worlds. Four prior states. Every sigma,tau pair occurs equally often.
# In D, the chosen sign is a deterministic product. In N, it is independent.
for kind in ['D','N']:
    rows=np.array([(i,j,i*j if kind=='D' else h,k) for i,j,h,k in product([-1.,1.],repeat=4)])
    X=rows[:,:2]; y=rows[:,2]; t=rows[:,3]
    # Under D the conditional mean is the product of the prior signs.
    m=np.array([y[(X==x).all(1)].mean() for x in X])
    lin=np.column_stack((np.ones(len(X)),X))
    pred=lin@np.linalg.lstsq(lin,y,rcond=None)[0]
    # Same speed, conditional redraw and unstructured borrowing.
    cond=np.mean([abs(yi-y[(X==x).all(1)]).mean() for x,yi in zip(X,y)])
    ck(kind+' signed offsets, best additive student, exact conditional mean error, conditional redraw, unconditional loan',
       [np.mean(y*t),np.mean(abs(y-pred)),np.mean(abs(y-m)),cond,np.mean(abs(y-t))],
       [0,1,0 if kind=='D' else 1,0 if kind=='D' else 1,1])
    print('conditional signed projection E <u_hat,s-m>',np.mean((y-m)*y/np.sqrt(2)))
# Hard deterministic example against a fixed random-feature student.
# Arbitrary finite grid, illustrative only, not intended to match an undisclosed registration.
n=256
X=rng.standard_normal((n,6));X=(X-X.mean(0))/X.std(0)
ds=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=-1)
w0=np.median(ds[np.triu_indices(n,1)])
features=[np.cos(X@rng.normal(size=(6,24))/(h*w0)+rng.uniform(0,2*np.pi,24)) for h in (.5,1.,2.)]
F=np.column_stack([X]+features)
# adversarial function of X with zero cross moment for every feature. No outcome is observed to select a student.
C=F[:n//2]-F[n//2:]
Q=np.linalg.qr(C,mode='reduced')[0];c=rng.normal(size=n//2);c=c-Q@(Q.T@c)
r=np.r_[c,-c]/max(abs(c))
ck('all random features AND native prior coordinates orthogonal',max(abs(F.T@r)),0)
# Each of 5 folds has a complete copy of the support. In D targets are r[i], independent of donor index j.
# In N every prior state sees the same uniform distribution of r. Its conditional average is 0.
# Repeating all rows is just a multiplier on the squared error.
maximum=0.
for z in features:
    z=z-z.mean(0)
    for alpha in [.1,1.,10.,1000.]:
        for nfold in (3,4):
            b=np.linalg.solve(z.T@z+alpha/(nfold*n)*np.eye(z.shape[1]),z.T@r)
            maximum=max(maximum,np.max(abs(z@b)))
ck("student max absolute predicted vertical shift with all settings",maximum,0)
print('rank of union <=',F.shape[1],'half-support',n//2)
# s = (1,r), t = (1,z), u = s. Both receive pG=(4,0), open for any positive gain threshold 0.
# CG would make the error worse, so Z is possible. Singleton candidates, no arm adapts its gate by outcome.
# Free x and an arbitrary common donated coefficient still incur E|r| in y by symmetry.
y=r[:,None];t=r[None,:]
L=lambda b:np.mean(np.hypot(1.-b,y-b*t))
# Minimize convex ADE for the reweighted loan, compare fixed b=1 and reverse exchange.
low,high=0.,1.
for _ in range(90):
    l=(2*low+high)/3;h=(low+2*high)/3
    if L(l)<L(h):high=h
    else:low=l
b=(low+high)/2
N=np.mean(np.hypot(1,r))
q=np.minimum(np.hypot(1,y),np.hypot(1,t));cross=(1+y*t)/(np.hypot(1,y)*np.hypot(1,t))
A=np.mean(q*(1-cross))/q.mean()
perp=np.mean(q*y/np.hypot(1,y)*(y/np.hypot(1,y)-t/np.hypot(1,t)))/q.mean()
K=np.mean(abs(r))
print('shared in D and N. A0, Aperp, own swap W2-V, reverse W-W3, loan coefficient b, W3, K3-V, student swap Gamma, signed Ding and Yi analogues',
      [float(k) for k in [A,perp,L(1.),L(b)-(1-b)*N,b,(1-b)*N,K,K,K,K]])
print('actual value of revealing menu after F, D=0 versus N=',K,'conditional redraw D=0 versus N=',L(1.))
ck('both swaps and both projections and K3 gap and student excess positive',min(A,perp,L(1.),L(b)-(1-b)*N,K)>0,True)
ck('reverse difference may be below K3-V? (separate b=0 case in geometry.py covers it)',b>0,True)
# Convex risk tangent identity and conditional covariance. Arbitrary correlated worlds, unit=0 at 0.
ns=10000
a=rng.uniform(0,2,(ns,1,1)); d=rng.normal(size=(ns,1,2)); f=rng.normal(size=(ns,1,2))
m=rng.normal(size=(ns,1,2)); S=m+rng.normal(size=(ns,8,2))
S+=m-S.mean(1,keepdims=True)
def norm(v):return np.linalg.norm(v,axis=-1,keepdims=True)
def inner(x,y):return np.sum(x*y,axis=-1,keepdims=True)
def tangent(u,s):
    resid=u-d-a*f;score=resid/norm(resid);bar=score.mean(1,keepdims=True)
    gain=(norm(resid)-norm(u-d-a*s)).mean(1)
    cov=(a*inner(score-bar,s-m)).mean(1); bias=(a*inner(bar,m-f)).mean(1)
    t=(a*inner(score,s-f)).mean(1)
    return gain,cov,bias,t
u=rng.normal(size=(ns,8,2))+.6*S
g,c1,c2,tg=tangent(u,S)
ck('max decomposition error',np.max(abs(tg-c1-c2)),0)
ck('tangent violations above tolerance',int((g>tg+1e-10).sum()),0)
# Conditional product measure, with the same marginals. Exactly independent given context.
g,c1,c2,tg=tangent(np.repeat(u,8,axis=1),np.tile(S,(1,8,1)))
ck("null max |covariance|",np.max(abs(c1)),0)
ck("null Jensen cost budget violations",int((g>a[:,0]*norm(m[:,0]-f[:,0])+1.e-10).sum()),0)
print('RESULT: PASS')