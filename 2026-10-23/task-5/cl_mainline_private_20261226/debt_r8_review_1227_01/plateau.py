"""Independent analysis of alpha on the same 30-frame synthetic plateau.
T and W are independent symmetric signs. Inputs as R7 section 3. Three identical seeds.
Only external comparisons to the population solution are analytic. No resampling of private data."""
import numpy as np
from math import lgamma
def wt(p,t,signed=False):
    p,t=np.broadcast_arrays(p,t)
    lo=np.full(p.shape,-3. if signed else 0.);hi=np.full_like(lo,3.)
    for _ in range(47):
        a=(lo+hi)/2
        v=100*a
        der=2600*(p*(v-300)/np.hypot(v-300,.1)+(1-p)*(v+300)/np.hypot(v+300,.1))+.25*a/np.hypot(a*.5,1+60*t)
        lo=np.where(der<0,a,lo);hi=np.where(der<0,hi,a)
    return np.where((p==.5) if signed else (p<=.5),0.,(lo+hi)/2)
def error(p,W,a,t):
    e=26*(p*np.hypot(300-100*a,.1)+(1-p)*np.hypot(-300-100*a,.1))
    return (e+np.hypot(.5*a,1+60*t)+100-(60+6*W)*t+100*np.hypot(1,t)+100)/30
def learn(p,W):
    b=wt(p,0.)
    low,hi=np.zeros(np.broadcast(p,W).shape),np.ones(np.broadcast(p,W).shape)
    for _ in range(38):
        t=(low+hi)/2
        a=wt(p,t)
        der=60*(1+60*t)/np.hypot(a*.5,1+60*t)-60-6*W+100*t/np.hypot(1,t)
        low=np.where(der<0,t,low);hi=np.where(der<0,hi,t)
    t=(low+hi)/2
    a=wt(p,t)
    gain=error(p,W,b,0.)-error(p,W,a,t)
    return b,np.where(gain>1.e-6,a,b),np.where(gain>1.e-6,t,0.)
print('under best population direct weights: constrained optimum t=0, signed also zero gain')
print('population risk at zero',error(.5,0.,0.,0.))
n=1300
ks=np.arange(n+1)
prob=np.exp(np.array([lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)-n*np.log(2.) for k in ks]))
keep=prob>1.e-16
P=np.outer(prob[keep],prob[keep])
p=ks[keep,None]/n;W=(2*ks[None,keep]/n-1)
b,a,t=learn(p,W)
F=error(.5,0.,0.,0.)
delta0=error(.5,0.,b,0.)-F;delta1=error(.5,0.,a,t)-F
print('binomial product integrated mass expected ~1',P.sum(),'grid',P.shape,'active',P[t>0].sum())
print('expected OOS base shortfall',np.sum(delta0*P),'V shortfall',np.sum(delta1*P),'true learned alpha',np.sum((delta0-delta1)*P))
print('check V never beats optimum, expected minimum>=-1e-10, observed',delta1.min())
print('example training T plus count=651, W balanced')
b0,a0,t0=learn(np.array(651/1300),np.array(0.))
print('b,a,t, population learned gain',b0,a0,t0,error(.5,0.,b0,0.)-error(.5,0.,a0,t0))
rng=np.random.default_rng(270822);nb=300
c=rng.multinomial(325,[.25]*4,size=(nb,2,5))
training=c.sum(2,keepdims=True)-c
p=training[:,:,:,:2].sum(-1)/1300
W=2*training[:,:,:,[0,2]].sum(-1)/1300-1
b,a,t=learn(p,W)
T=np.array([1.,1.,0.,0.]);W0=np.array([1.,-1.,1.,-1.])
B=error(T,W0,b[...,None],0.)
V=error(T,W0,a[...,None],t[...,None])
alpha=((B-V)*c).sum((1,2,3))/3250
foldp=c[:,:,:,:2].sum(-1)/325
pooled=foldp.mean(axis=2)
F5=error(foldp,0.,wt(foldp,0.,True),0.).mean(axis=(1,2))
F1upper=error(pooled,0.,wt(pooled,0.,True),0.).mean(axis=1)
E=(V*c).sum((1,2,3))/3250
lows=[]
for k in range(nb):
    rc=rng.multinomial(3250,c[k].ravel()/3250,size=2000)
    lows.append(np.quantile(rc@(B[k]-V[k]).ravel()/3250,.025))
print('300 new batches, 3250 scenes, 2000 paired draws, observed alpha mean, sd, lower >0, B1-V possible positives (upper bound), B5-V positives',alpha.mean(),alpha.std(),sum(x>0 for x in lows),np.sum(F1upper-E>0),np.sum(F5-E>0))
print('mean per-fold signed residual',np.mean(F5-E),'alpha min max',alpha.min(),alpha.max())
print('PASS numerical integration and Monte Carlo diagnostics only')