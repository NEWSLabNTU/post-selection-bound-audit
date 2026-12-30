"""Exact finite distributions and independent envelope check for r4. No real examples.
Run python -B -u <folder>/median.py. All trajectory dimensions are averaged at the end."""
import numpy as np
from fractions import Fraction as F
from math import comb,fsum
import sys
print(sys.version,np.__version__)
J=201
# Empirical median at 0, with 101 exactly equal and 100 at 2.
h=1
c=F(101*1+100*1-100*2,J)
rzero=F(101,J)
rbal=F(101,J)*(1-F(100,101))
print('point mass example actual c, zero convention, balanced, expected 1/201 101/201 1/201 observed',c,rzero,rbal)
assert c==rbal and rzero>c
# The cost certificate is exact for a balanced supporting vector, not a zero derivative in all directions.
# Synthesize known exact medians at origin per frame by antipodal pairs, triads, and points with excess mass.
rng=np.random.default_rng(122904)
print('seed',122904,'201 hypotheses per sample, 7 frames, 5 legal whole actions')
def norm(a):return np.linalg.norm(a,axis=-1)
def one(t,h):
    n=norm(t); s=t/np.maximum(1e-30,n)[...,None]
    zero=n==0
    # equal share of missing subgradient over the atom
    repair=-s.sum(0)/np.maximum(1,zero.sum(0))[:,None]
    z=s+zero[...,None]*repair[None]
    act=h[:,None]
    q=norm(h).mean(-1)
    v=norm(t[None]-act)-n[None]
    B=v+(act*z[None]).sum(-1)
    ub=np.minimum(2*norm(act),norm(act)**2/(2*np.maximum(n[None],1e-30)))
    val=v.mean(axis=(1,2));c=val.min();r=n.mean()
    for_gate=val[q.argmin()]
    b=for_gate-c
    assert np.max(abs(z.mean(0)))<1e-12 and np.max(norm(z))<=1+1e-12
    return [np.max(abs(val-B.mean(axis=(1,2)))),np.max(-B),np.max(B-ub),max(0.,q.min()-2*r)-c,max(-b,c+b-min(q.min(),ub.mean(axis=(1,2))[q.argmin()]))]
values=[]
for i in range(3000):
    h=rng.normal(size=(5,7,2))
    if i%3==0:
        t=rng.normal(size=(100,7,2))
        t=np.concatenate([t,-t*rng.uniform(.1,2.,size=(100,7,1)),np.zeros((1,7,2))])
    elif i%3==1:
        t=np.concatenate([np.zeros((101,7,2)),rng.normal(size=(100,7,2))+2])
    else:
        a=rng.uniform(-np.pi,np.pi,size=(67,7,1))+np.arange(3)*2*np.pi/3
        t=np.stack([np.cos(a),np.sin(a)],axis=-1).transpose(0,2,1,3).reshape(201,7,2)*rng.uniform(.1,2.,(201,7,1))
    values.append(one(t,h))
m=np.maximum(np.max(values,0),0)
print('observed 3000 batches max abs identity, negative remainder, above envelope, c low, c+b high or b negative. expected <=1e-11',m)
assert np.max(m)<1e-11
# A fixed posterior can be misspecified. Even at exact median, ADE *does not* use posterior temporal coupling.
# A toy squared-distance check for equal geometric medians versus equal means.
d=np.array([0.0,1.0])
A=np.repeat([0.,2.],[101,100]);B=-A
print('at equal geometric medians, squared risk can differ if means differ.')
for t in [A,B]:
    print('median, mean, squared losses, winner',np.median(t),t.mean(),((d[:,None]-t)**2).mean(1),np.argmin(((d[:,None]-t)**2).mean(1)))
# Scale comparison for a reported count, not a test of data from overlapping folds.
p=.025
tail=1-fsum(comb(73,k)*p**k*(1.-p)**(73-k) for k in range(3))
print('Independent null benchmark only: k=3 n=73 fraction',3/73,'expected count',73*p,'P(K>=3)',tail)
print('PASS')
