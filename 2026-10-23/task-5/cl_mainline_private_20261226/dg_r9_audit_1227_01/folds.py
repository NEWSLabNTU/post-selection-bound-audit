"""One signed speed block; repeat identically across seeds. 5 outer folds, two equally frequent row types per fold; 30 identical times. All targets/residuals and covariates are synthetic. Bisection solves the exact, unsmoothed ADE."""
import numpy as np
import sys
print(sys.version,sys.argv,'numpy',np.__version__)
seed=272027; n=3250; draws=2000
print('seed, rows, resamples',seed,n,draws)
rng=np.random.default_rng(seed)
h=.1;e=.05
sign=np.array([-1.,1.])
t=1+e*sign
a=np.array([1.,1.,1.,1.5,1.5])
def check(k,x,y,tol=1e-11):
    print(k,'observed',x,'expected',y,'atol',tol)
    assert np.allclose(x,y,rtol=0,atol=tol)
# Multinomial on the 10 exact scene types is identical in law to resampling rows and grouping after the resample.
counts=np.vstack((np.full((1,10),n//10),rng.multinomial(n,np.ones(10)/10,size=draws))).reshape(draws+1,5,2)
check('each resample has n units',int(counts.sum((1,2)).min()),n)
c=counts/n
mass=np.stack([c[:,:3,:].sum(1),c[:,3:,:].sum(1)],axis=1)
def bisection(m,x,y):
    # independent scalar convex blocks. z = c*x at each row, loss hypot(y-z,h). Bracket and shrink.
    lo=np.zeros(m.shape[:-1])
    hi=np.full(m.shape[:-1],2.)
    for _ in range(52):
        b=(lo+hi)/2
        residual=b[...,None]*x-y
        score=(m*x*residual/np.hypot(h,residual)).sum(-1)
        lo=np.where(score<0,b,lo)
        hi=np.where(score<0,hi,b)
    b=(lo+hi)/2
    return b,(m*np.hypot(h,b[...,None]*x-y)).sum(-1)
def risk(p):
    return (mass*np.hypot(h,p-t)).sum((1,2))
mult=np.array([1.,1.5])
fl=mass.reshape(draws+1,4)
r0coef,r0=bisection(fl,np.repeat(mult,2),np.tile(t,2))
# S: the two fitted amplitudes lie in a cone  z1<=z2<=1.5*z1. Interior or either boundary.
zz,_=bisection(mass,np.ones(2),t)
unconstrained=risk(zz[...,None])
feasible=(zz[:,1]>=zz[:,0])&(zz[:,1]<=1.5*zz[:,0])
_,s_only=bisection(mass.sum(1),np.ones(2),t)
r1=np.minimum(np.minimum(r0,s_only),np.where(feasible,unconstrained,np.inf))
# Donor: per-sign amplitudes satisfy q_minus<=q_plus<=q_minus*1.05/.95.
qq,_=bisection(mass.swapaxes(1,2),mult,t[:,None])
feasible=(qq[:,0]<=qq[:,1])&(qq[:,1]*t[0]<=qq[:,0]*t[1])
unconstrained=risk(qq[:,None,:]*mult[:,None])
_,d_only=bisection(fl,(mult[:,None]*t).reshape(-1),np.tile(t,2))
rd=np.minimum(np.minimum(r0,d_only),np.where(feasible,unconstrained,np.inf))
# Separate by fold: donor hits horizontal target, base or own can only fit a constant within fold.
_,r0f=bisection(c,np.ones(2),t)
r0f=r0f.sum(-1); r1f=r0f.copy();rdf=np.full(draws+1,h)
# Each training fold has both signs in equal counts. Within an outer fit a is common even on training rows.
B=V=float(np.hypot(h,e));D=h
nominal0=(np.hypot(h,.2+e)+np.hypot(h,.2-e))/2
nominalD=np.hypot(h,.2*t).mean()
check('pooled base coefficient at original weights',r0coef[0],.8)
check('original R0 R1 RD',[r0[0],r1[0],rd[0]],[nominal0,V,nominalD])
check('original R0f R1f RDf',[r0f[0],r1f[0],rdf[0]],[B,V,D])
print('B V D_oof, Jia, Ji',B,V,D,B-V,D-V)
print('R0 pooled minus B, R1 pooled minus V, signed remainder B-R0',r0[0]-B,r1[0]-V,B-r0[0])
check('nested and shared/fold scope inequalities, all draws',
      bool(np.all((r0>=r1-1e-12)&(r0>=rd-1e-12)&(r0f<=r0+1e-12)&(r1f<=r1+1e-12)&(rdf<=rd+1e-12))),True)
check('max discrepancy in Jia, Ji and granularity identity',
    max(abs((r0-r1)+(B-r0)-(V-r1)-(B-V)).max(),
        abs((rd-r1)+(D-rd)-(V-r1)-(D-V)).max(),
        abs((rd-r1)+(r1-r1f)-(rd-rdf)-(rdf-r1f)).max()),0)
# Independent rigorous lower bound for each empirical RD-R1 formed by separating signs and dropping height h for RD, and using V for R1.
lb=(np.minimum(mass[:,0,:]/3,mass[:,1,:]/2)*t).sum(1)-V
check('independent all-draw RD-R1 lower bound holds',bool(np.all(lb<=rd-r1+1e-12)),True)
print('scope | statistic | sample | 0.025 | 0.975 | min | max, mm (bootstrap samples 1..2000)')
for key,v in [('pool RD-R1',rd-r1),('fold RD-R1',rdf-r1f),('pool R0-V',r0-V),('fold R0-V',r0f-V),('pool R0-R1',r0-r1),('fold R0-R1',r0f-r1f),('lower bound pooled RD-R1',lb)]:
    print(key,*['%.10f'%k for k in (v[0],*np.quantile(v[1:],[.025,.975]),v[1:].min(),v[1:].max())])
print('opposite signs, count',int(np.sum(((rd-r1)>0)&((rdf-r1f)<0)))-1,'of',draws)
print('Interpretation: resampling variation at fixed synthetic fold fits only; no distributional claim about the five systems.')
print('RESULT: PASS')