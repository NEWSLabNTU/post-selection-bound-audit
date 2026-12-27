"""Analytic paired-bootstrap population under empirical resampling. No imports of study data."""
import math
import numpy as np
n=3247
r=8
k=13.75
h=.1
c=k*h
m=(n-k)*h
ac=.0125
ar=ac-.001
p=r/n
# In each of three replicas, 15 frames contain only the direct column.
# Other 15 contain only S, whose target improvement ac (or ar) is known from features.
# Action sensors here deterministic functions of scene type, never functions of bootstrap.
print('n,r,k,constants [c,m,ac,ar]',n,r,k,c,m,ac,ar)
print('expected: identical seed trajectories; one nonempty speed block, inert other columns.')
print('training: omitted fold, ntr, rare, rare if threshold, conservative direct slope, training gain > 1e-6')
for j,(nf,rf) in enumerate(zip([650,650,649,649,649],[2,2,2,1,1])):
    nt=n-nf; rt=r-rf
    print(j,nt,rt,nt*k/n,((nt-rt)*c-rt*m)/nt, (ac-(ac-ar)*rt/nt)>1e-6)
def type_gain(w):
    return ac+c*abs(w),ar+m*(abs(1-w)-1)
def gain(w,count):
    a,b=type_gain(w)
    return a+(b-a)*(np.asarray(count)/n)
def ade(w):
    out=[]
    for x,y,a in [(c,0.,ac),(m,m,ar)]:
        u=np.zeros((3,30,2)); u[:,:15,0]=2*y; u[:,15:,1]=2*a
        X=u*0; X[:,:15,0]=2*x
        S=u*0; S[:,15:,1]=2*a
        val=lambda v:np.linalg.norm(u-v,axis=-1).mean()
        out.append(val(w*X)-val(S))
    return out
print('max distance from 3x30 actual ADE calculations vs two-type formula < 1e-10',max(abs(np.array(ade(w))-type_gain(w)).max() for w in [-4.,0.,.4,1.,2.]))
t=1.96*math.sqrt(r*(1-p))
f=lambda w:float(gain(w,r) - abs(type_gain(w)[0]-type_gain(w)[1])*t/n)
prob=(1-p)**n
probs=[prob]
for j in range(1,101):
    prob*= (n-j+1)/j*p/(1-p)
    probs.append(prob)
cdf=np.cumsum(probs)
ql,qh=map(int,np.searchsorted(cdf,[.025,.975]))
print('binomial q025,q975',ql,qh,'expect 3,14','F(13),F(14)',cdf[13],cdf[14],'expect straddle .975')
print('normal effective counts',r-t,r+t,'expect 0 < both < k, no clipping',0<r-t<=r+t<k)
print('normal derivative w in (0,1)',h*(k-r-t),'expect >0; exact percentile derivative',h*(k-qh),'expect <0')
def exact(w):
    return float(gain(w,qh if type_gain(w)[1]<type_gain(w)[0] else ql))
for w in [-1,0,.5,1,2]:
    print('w, mean, normal, exact Q.025',w,round(gain(w,r),9),round(f(w),9),round(exact(w),9))
print('normal optimizer lower >0?',f(0)>0,exact(0)>0,'exact family lower <0?',exact(1)<0)
print('P(no rare count >=14 in 80 initial draws)',cdf[13]**80)
# Identify first fixed example in 1..200 such that no bootstrap start catches it.
# B and xV are 0, B1 is 0. For all starts X, tilted count always < k, exact weighted solve always 0.
for seed in range(1,201):
    hist=np.random.default_rng(seed).binomial(n,p,2000)
    if max(hist[:80])<k and np.quantile(hist,.975)==qh:
        print('first seed in 1..200 with all starts at 0 and q975=14:',seed,'max counts in first 40 and 80',max(hist[:40]),max(hist[:80]))
        print('empirical lower at 0,1',np.quantile(gain(0,hist),.025),np.quantile(gain(1,hist),.025))
        break
# Exact optimal dual per draw: these absolute losses are minimized at 0 or 1 (outer rays non-improving).
print('actual fraction with min <= 0',1-cdf[13],'safeguard: percentile of true pointwise minima',np.quantile(np.minimum(gain(0,hist),gain(1,hist)),.025))
# General counterexample to global bound on normal approximation
print('normal objective recession with one nonzero direct action, slope', (1-1.96*math.sqrt(1-1/n))/n,'expect negative')
print('smooth derivative sanity: e = h = epsilon on K={0} raw R <= G? ',.001,.001/math.sqrt(2),.001<=.001/math.sqrt(2),'expect False')
print('K={0}, four scenes residuals 0,0,0,1; h=.25. G (zero smoothed subgradient at zero), exact gain and right slope',.25*.25,-.25*.5,-.25*.5,'expected G>0 and right slope <0')
print('check complete; all inputs synthetic')