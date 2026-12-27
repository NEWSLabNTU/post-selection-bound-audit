"""Synthetic deductions independent of the submitted optimizer. No imports from research code.
A frame is 2d. Values in mm. Randomized checks are constructed with an exact optimum via KKT."""
import numpy as np
from math import sqrt,hypot
def L(X):return np.linalg.norm(X,axis=-1).mean()
def inner(X,Y):return np.sum(X*Y,axis=-1).mean()
def R(e,h):
    a=np.linalg.norm(e,axis=-1); b=np.linalg.norm(h,axis=-1)
    v=2*b.copy()
    nz=a>0
    v[nz]=np.minimum(v[nz],b[nz]**2/(2*a[nz]))
    return v.mean()
B=sqrt(5); V=sqrt(1.25); best=sqrt(2); per=1.; P=.5/sqrt(2)
print('25 analytic expected 1.11803 = .82185 + .29618; .35355; -.11803')
print('observed B,V,alpha,B-B1,B1-V,aim,B5-V',B,V,B-V,B-best,best-V,P,per-V)
print('26 d=0: target opponent allowed =0, omitted gives sqrt(2)-1',0,best-1)
print('27 draw both copies of first window: same optimum 1. Return means depend on arbitrary beta of base. Expected w=(2,beta,0) b>=0 all feasible')
for beta in [0.,.1,1.,10.]:
    e1=1.;e2=hypot(2+2*beta,1)
    print('beta / fit / on draw gap / full gap',beta,e1,e1-V,(e1+e2)*.5-V)
print('28 unsmoothed median optimum=1, mean fit=4/3, third tripled=2',1,4/3,2)
# K1 can constrain even with X1 signed, xV equal to one of its fold-dependent extra nonnegative columns.
u=np.array([[2.,1.],[0.,1.]])
x=np.array([[1.,0.],[1.,0.]])
xv=np.array([[0.,0.],[2.,0.]])
z=(u-x)/sqrt(2.)
for d in [np.zeros((2,2)),np.array([[2.,0.],[-2.,0.]])]:
    r=u-xv-d
    print('xV=base, cone, signed moments target 0; polar <=0',inner(z,x),inner(z,xv))
    print('aim, alignment cost, constraint slack, net, improvement holding xV',inner(z,d),L(r)-inner(z,r),-inner(z,xv),L(u-x)-L(r),L(u-xv)-L(r))
    assert abs((inner(z,d)-(L(r)-inner(z,r))+inner(z,xv))-(L(u-x)-L(r)))<1e-12
# Feasible lower vs optimum; nonunique certificate in zero frames
print('at u=(1,0), K=vertical, xV=0, d=(.5,0), z=(.9995,0) feasible dual: true net,L-V,aim,gap',.5,.9995-.5,.9995*.5,1-.9995)
for c in [-1.,0.,1.]:
    U=np.array([[1.,0.],[0.,0.],[2.,0.]])
    X=np.array([[1.,0.],[0.,0.],[0.,0.]])
    D=np.array([[0.,0.],[1.,0.],[1.5,0.]])
    Z=np.array([[0.,0.],[c,0.],[1.,0.]])
    print('optimal zero-frame c, dual, primal, net, aim',c,inner(Z,U),L(U-X),L(U-X)-L(U-X-D),inner(Z,D))
# Generate X (signed), b (active nonnegative), xv (inactive nonnegative) in span of each fold's X.
rnd=np.random.default_rng(261227)
worst=np.full(7,-np.inf);post=0;strict=0
for k in range(10000):
    f=5;n=6;m=f*n
    Z=rnd.normal(size=(m,2));Z/=np.linalg.norm(Z,axis=1,keepdims=True)
    X=rnd.normal(size=(m,2,3))*10
    X-=Z[:,:,None]*(Z[:,:,None]*X).sum(axis=1).mean(axis=0)
    a=(Z[:,:,None]*X).sum(axis=1).reshape(f,n,3).mean(axis=1)
    def de(v):return np.einsum('ijk,ik->ij',X,np.repeat(v,n,axis=0))
    wb=rnd.uniform(2,4,(f,3));wb-=a*(a*wb).sum()/np.square(a).sum()
    wb+=np.max(abs(wb))+1
    wv=wb-a/(1+np.max(abs(a)))
    b=de(wb); xv=de(wv); xstar=(X@rnd.normal(size=3))+b*rnd.random()
    e=Z*rnd.uniform(.01,20,(m,1))
    if k%2==0:e[0]=0
    U=xstar+e
    dv=Z*rnd.uniform(-4,8)+rnd.normal(size=(m,2))
    d=dv if k%2 else xstar-xv+.25*e
    h=xv+d-xstar
    r=U-xv-d
    p=inner(Z,d); slack=-inner(Z,xv); net=L(e)-L(r)
    cost=L(r)-inner(Z,r); rem=R(e,h)
    worst=np.maximum(worst,[abs(inner(Z,U)-L(e)),abs(inner(Z,b)),inner(Z,xv),abs(net-(p-slack-cost)),net-p, cost-rem, p-slack-rem-net])
    post+=net>0;strict+=slack>1e-7
print('10000 mixed K1 trials with legitimate K5 embedding: signed, active and inactive columns; 5000 have a zero frame')
print('maxima target <=1e-9: abs primal-dual, abs active, inactive moment, identity error, upper violation, remainder violation, lower violation',worst)
print('positive net',post,'strict slack',strict)
assert worst.max()<1.e-9
print('PASS algebra and constructed exact KKT checks only')