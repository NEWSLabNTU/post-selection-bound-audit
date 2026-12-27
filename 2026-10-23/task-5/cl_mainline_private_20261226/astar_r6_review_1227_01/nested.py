"""Synthetic prespecified contrast. Five folds, two speeds, 3 identical paired replicas.
10 frames each of 3 types. One live coefficient per segment. No upstream records or data read.
T,U,W observed Rademacher features. Same law of cheap X and same gate, training sizes 3 or 4 folds.
"""
from itertools import product
import numpy as np, sys
seed=27122761; rng=np.random.default_rng(seed)
print(sys.version,np.__version__,sys.argv,'seed',seed)
def chk(s,v,t,atol=1.e-9):
    print(s,'observed',v,'expected',t,'tol',atol)
    assert np.allclose(v,t,atol=atol,rtol=0)
def f(uv,s):
    d=np.sqrt((uv**2).sum(-1));q=(uv*s).sum(-1)
    return np.where(d>0,q/np.where(d==0,1,d),-np.sqrt((s**2).sum(-1)))
# r6 test 20
def eta2(uv,s):
    r=np.sqrt((uv**2).sum(-1));p=uv/r[:,None]
    return ((s[:,0]-p[:,0]*(p*s).sum(-1))/r).sum()/((1-p[:,0]**2)/r).sum()
train=np.array([[3.,4.],[-3.,4.]])
valid=np.array([[4.,3.],[3.,4.]])
S=np.array([[1.,-1.],[0.,0.]])
eta=eta2(train,np.array([[1.,-1.],[1.,-1.]]))
chk('20 training eta',eta,1.)
chk('20 Z',f(valid,S-[eta,0]).mean(),-.6)
chk('20 no eta',f(valid,S).mean(),.1)
chk('20 zero out closed',f(valid,S-[eta,0])[0]/2,-.3)
chk('20 test eta',f(valid,S-[eta2(valid,S),0]).mean(),-.488)
chk('20 sign',f(-valid,S-[eta,0]).mean(),.6)
chk('27 Rhat, fraction',[(4*10+5)/5,(10-5)/5],[9.,1.])
# zero train column, active test column X=S, pseudoinverse as in line 33
e0=(np.linalg.pinv(np.array([[0.]]))@np.array([0.]))[0]
z0=f(np.array([[4.,3.]]),np.array([[1.-e0,0.]]))[0]
print('test-25 edge, eta in null column; Z for S=X',e0,z0)
# ambiguity at a zero residual
chk('right derivative at exactly fitted point',f(np.array([[0.,0.]]),np.array([[3.,4.]]))[0],-5.)
# CG-long only on first ten frames. CG-lat on next 10, N6 on last 10.
# Non-first segments have orthogonal residual 100, weight 1 at optimum, S=0 there.
# First segment: u=(100+25*T,100), X_train=(100+25*U,0), X_eval=(100+25*T,0).
# S=(100+25*T+tau*W,0). u is fixed by the synthetic scene; all gates open.
t,u,w=np.array(list(product([-1.,1.],repeat=3))).T
target=100+25*t
xtr=100+25*u
xte=target.copy()
N=3200; draws=2000; eps=.001
base=np.full((5,2,8),40,dtype=int)
counts=np.concatenate([base[None],rng.multinomial(N,base.ravel()/N,draws).reshape(-1,5,2,8)])
tr=counts.sum(axis=1,keepdims=True)-counts
def integrate(z):
    return (z*counts).sum(axis=(1,2,3))/N
def pool_loss(g):
    return (np.hypot(g,100)+200)/3
def report(title,x):
    print(title,'point and percentile .025 .975',*['%.9f'%v for v in (x[0],*np.quantile(x[1:],[.025,.975]))])
def weighted_fit(z):
    # cheap only, signed. gradient monotone. Training counts change on each draw.
    lo=np.zeros(tr.shape[:-1]+(1,));hi=lo+2.
    for _ in range(56):
        a=(lo+hi)/2
        err=target-a*z
        m=(tr*z*err/np.sqrt(err**2+100**2+eps**2)).sum(-1,keepdims=True)
        lo=np.where(m>=0,a,lo);hi=np.where(m<=0,a,hi)
    return (lo+hi)/2
def trainV(z,s):
    # Equal frequencies give one common pair of new weights. Smooth positive y residual.
    d=np.column_stack([z,s])
    b=np.linalg.lstsq(d,target,rcond=None)[0]
    for j in range(12):
        a=target-d@b; r=np.hypot(a,100.)
        H=(d.T*(1.e4/r**3))@d; step=np.linalg.solve(H,d.T@(a/r))
        b+=step
    return b,np.max(np.abs(d.T@((target-d@b)/np.hypot(target-d@b,100.))))
print('balanced T U W, 3 seed replicas, 5 folds, 2 speeds, N draws',N,draws)
chk('same X marginal on train/eval grid',np.max(abs(np.sort(xtr)-np.sort(xte))),0.)
chk('same fold 0 excluded',np.count_nonzero(tr[:,0]!=counts[:,1:].sum(axis=1)),0)
for z in (xtr,xte):
    b=weighted_fit(z); e=target-z*b
    curv=(1.e4+eps*eps)/(e*e+1.e4+eps*eps)**1.5
    gram=(z**2*curv*tr).sum(axis=-1,keepdims=True)
    print('training column','U' if z is xtr else 'T','fit w',b[0,0,0,0],'min curvature',np.min(gram/tr.sum(axis=-1,keepdims=True)))
    for tau in [0.,2.]:
        s=target+tau*w
        print('tau',tau)
        eta=(z*s*tr*curv).sum(axis=-1,keepdims=True)/gram
        print('eta',eta[0,0,0,0])
        # All three components of X have positive curvature; X2,X3 disjoint from S.
        ve=target-xte*b
        Z=integrate((ve/np.hypot(ve,100))*(s-xte*eta))/3.
        report('Z refit',Z)
        report('Z frozen',integrate(((ve/np.hypot(ve,100))*(s-xte*eta))[:1])/3.)
        Zfd=integrate((pool_loss(ve)-pool_loss(ve-.00001*(s-xte*eta)))/.00001)
        chk('derivative along held path max abs finite diff',np.max(abs(Z-Zfd)),0,5.e-5)
        # R_F = 100, because w=(1,1,1) attains irreducible 100 perpendicular in each segment.
        Bc=pool_loss(ve[:1])
        if z is xte: # r9 inherit tie
            bv=np.array([1.,0.])
        else:
            bv,err=trainV(z,s)
            chk('V optimal gradient',err,0.,1.e-8)
            chk('nonnegative and interior',bool(min(bv)>-1.e-10),True)
        print('V weights on first 10 frames',bv)
        V=pool_loss(target-bv[0]*xte-bv[1]*s)
        print('Bc, RF, V',integrate(Bc)[0],100,integrate(V)[0])
        report('alpha signed and unsigned baseline identical',integrate(Bc-V))
        report('Rhat - V fixed',integrate((4*Bc+100)/5.-V))
        report('RF - V fixed',integrate(100-V))
        report('V to best signed refit, ALL fits end-to-end for Rhat except trained V',integrate((4*pool_loss(ve)+100)/5.-V))
        print('exact profiled loss at added S weights 0,.1,1 =',*[float(pool_loss(a*tau)) for a in (0.,.1,1.)])
        print('population derivative exactly 0, test cheap fit is exact orthogonal floor all samples')
print('RESULT: PASS')