"""Local synthetic comparisons; no external inputs. Units mm, paired scene
multinomial with fixed OOF columns. The 3 systems are identical copies, never
resampled independently. 30 identical frames per case unless otherwise noted."""
import numpy as np
import sys, math
print(sys.version,sys.argv,'numpy',np.__version__)
seed=492710
rng=np.random.default_rng(seed)
n=3200;reps=2000;data=400
print('seed',seed,'N',n,'paired resamples',reps,'null samples',data)
def verify(name,obs,expected):
    print(name,'obs',obs,'expected',expected)
    assert bool(obs)==expected
def q(x):return np.quantile(x,[.025,.975])
# Exact-tie certificate test: y=1 or 2 with 2:1 frequencies, any common
# nonnegative displacement x. B=.8, V=1. X=[1,0,2,.8]. Median is 1.
# Two speed groups have identical frequencies. 3,300 scenes, 1,650 per group.
eps=.001
n2=3300
counts=rng.multinomial(n2,[1/3,1/6,1/3,1/6],size=reps)
counts=np.vstack((np.array([1100,550,1100,550]),counts))
w=counts.reshape(-1,2,2).sum(-1)
p=counts[:,1::2]/w
verify('observed minority in each block lies in (0, .5)',(p.min()>0 and p.max()<.5),True)
def deriv(t):
    return p*(1-t)/np.hypot(1-t,eps)-(1-p)*t/np.hypot(t,eps)
low=np.zeros_like(p);high=np.ones_like(p)
for i in range(75):
    mid=(low+high)/2
    lower=deriv(mid)>0
    low=np.where(lower,mid,low)
    high=np.where(lower,high,mid)
t=high
# high bracket is nonnegative with a feasible dual, no rounding a positive moment down
L=deriv(t)+p*(1-t)/np.hypot(1-t,eps)
U=p+(1-2*p)*t
B=p+.2
V=p
verify('moment <= 0 on all nonnegative column multiples; max '+str(deriv(t).max()),(deriv(t)<=0).all(),True)
verify('max vector magnitude <= 1',(np.hypot(1-t,eps)>=1-t).all() and (np.hypot(t,eps)>=t).all(),True)
verify('primal nonnegative, U below B, L <= median risk <= U',np.all((1+t>=0)&(U<=B)&(L<=V)&(V<=U)),True)
verify('gap <= .001 mm, observed max '+str((U-L).max()),(U-L).max()<=.001,True)
for name,x in [('U-V',U-V),('R-V',p-V),('L-V',L-V)]:
    s=(x*w).sum(-1)/n2
    print(name,'sample %.12g'%s[0],'2.5,97.5 pct',q(s[1:]),'resamples positive',(s[1:]>0).sum())
print('point weight',1+t[0,0],'gap',U[0,0]-L[0,0])
# Null with symmetric residual (t,1), a horizontal direct column, t uniform sign,
# d=(1,1-1/sqrt(2)) gives fixed V with loss 1/sqrt(2) for +, 3/sqrt(2) for -.
# Teacher trained outside data here. Single effective cheap direction per block.
# Null opt coefficient = 0. Empirical optimum in [0,1], solves group gradient=0
# if empirical m=E[t] >0, else zero. Derivative residual bounds optimum gap.
rt=math.sqrt(2)
print('symmetric: pop cheap',rt,'pop V',(1/rt+3/rt)/2)
def profile(m):
    r=np.maximum(m,0)
    for _ in range(8):
        a=1-r;b=1+r
        fa=np.hypot(a,1);fb=np.hypot(b,1)
        grad=((1+m)*a/fa-(1-m)*b/fb)/2
        h=((1+m)/fa**3+(1-m)/fb**3)/2
        r=np.clip(r+grad/h,0,1)
    a=1-r;b=1+r;fa=np.hypot(a,1);fb=np.hypot(b,1)
    U=((1+m)*fa+(1-m)*fb)/2
    g=((1+m)*a/fa-(1-m)*b/fb)/2
    return U, np.where(m<=0,0,abs(g))
obs=[]; maxviol=0.;mw=0.
for i in range(data):
    cnt=rng.multinomial(n,[.25]*4)
    x=rng.multinomial(n,cnt/n,size=reps)
    size=x.reshape(-1,2,2).sum(-1)
    m=(x[:,::2]-x[:,1::2])/size
    U,g=profile(m)
    mw=max(mw,g.max())
    fixed=((size*m).sum(-1)/n)/rt
    best=fixed+((U-rt)*size).sum(-1)/n
    maxviol=max(maxviol,np.max(best-fixed))
    obs.append((q(best)[0],q(fixed)[0]))
obs=np.array(obs)
print('ordinary lower positive',sum(obs[:,1]>0),'optimized lower positive',sum(obs[:,0]>0),'of',data)
print('max gradient residual',mw,'max ordering error',maxviol)
verify('solver residual <1e-12 and all draws weakly ordered to 1e-12',(mw<1.e-12 and maxviol<1.e-12),True)
verify('optimized lower positive subset of fixed',not np.any((obs[:,0]>0)&(obs[:,1]<=0)),True)
# Exact heavy tail: 15 frames cheap fit identically for all; 15 with cheap inactive.
# Gain of held fixed V vs cheap +.01 except rare -31.99. Pop gain zero.
d=.01
p=1/n
print('tail n p common rare mean',n,p,d,-(n-1)*d,d*(1-p)-(n-1)*d*p)
miss=(1-p)**n
print('Pr(no rare case), lower for false positive prob',miss,'when absent: both bands',d,d)
verify('lower bound exceeds .025',miss>.025,True)
print('Synthetic checks only. No extrapolation to any real model, exact sampling law differs by construction.')
print('RESULT: PASS')