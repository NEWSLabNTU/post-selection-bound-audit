"""Synthetic boundary null for paired empirical optimized-value contrasts. 3200 independent scenes, 2 groups, 3 seed outputs on each scene. No project observations."""
import numpy as np
from itertools import product
import sys,math
seed=12270916;n=3200;R=2000;mc=256
print('python',sys.version,'numpy',np.__version__,sys.argv,'rng',seed,'n, draws, experiments',n,R,mc)
rng=np.random.default_rng(seed)
def ck(k,a,b):
    print(k,a,'expected',b);assert a==b
# Thirty frames: first 15 have cheap columns for CG-x/CG-y/N6 on disjoint sub-blocks which fit exactly in all fits.
# Last 15: target (t,1), S=(s_k,0), donor=(s_k,-2)/sqrt(5), cheap columns zero; units metres.
# t,s1,s2,s3 independent unbiased signs. The last-half calculation includes a 500 multiplier (1000 mm / 2).
# For s*t=+1 or -1 an action toward S with coefficient r leaves squared norm (1-r)^2+1 or (1+r)^2+1.
# Donor derivative never helps. The t*s vector alone is uniform over 8 patterns; integrate out t exactly.
patterns=np.asarray(list(product([-1,1],repeat=3)),dtype=np.int64)
p=np.ones(16)/16
def sums(counts):
    g=counts.reshape(-1,2,8)
    return g.sum(2),g@patterns
def direct(counts):
    size,numerator=sums(counts)
    m=numerator/np.maximum(size[:,:,None],1)
    lo=np.zeros_like(m);hi=np.ones_like(m)
    for _ in range(53):
        r=(lo+hi)/2
        d=(1+m)*(r-1)/np.hypot(1,1-r)+(1-m)*(r+1)/np.hypot(1,1+r)
        hi=np.where(d>=0,r,hi);lo=np.where(d<0,r,lo)
    r=np.where(numerator>0,(lo+hi)/2,0.)
    gain=np.sqrt(2.)-((1+m)*np.hypot(1,1-r)+(1-m)*np.hypot(1,1+r))/2
    gain=np.where(numerator>0,gain,0.)
    return (size*gain.mean(2)).sum(1)*500/n
# Pair every arm and every fit with precisely the same counts. No separate seed resampling.
ck('equal lengths and strict uphill donor at zero, both latent signs',
   all(abs(np.hypot(s,-2)/np.sqrt(5)-1)<1e-14 and (t*s-2)<0 for s,t in product([-1,1],repeat=2)),True)
balanced=(p*n).astype('int64')
ck('exact balanced original optimum contrast RD-R1 in mm',direct(balanced).item(),0.)
b=rng.multinomial(n,p,size=R)
d=direct(b)
ck('strictly positive iff at least one score is positive',bool(np.all((d>0)==(sums(b)[1].max((1,2))>0))),True)
print('balanced case: number of exact zero differences',int((d==0).sum()),'of',R)
print('balanced case: paired percentiles 2.5 50 97.5 and min/max in mm',np.quantile(d,[.025,.5,.975]),d.min(),d.max())
def nonpos(z):
    return (.5 if z%2 else .5+.5*(math.comb(z,z//2)/2**z))
prob=sum(math.comb(n,i)/2**n*(nonpos(i)*nonpos(n-i))**3 for i in range(n+1))
print('balanced resampling: exact probability of a zero (summing over group counts)',prob,'compare percentile .025')
# For 256 independent samples from the stated population, re-estimate the percentile diagnostic at 2000 bootstrap counts each.
# Exact logical test: lower type-7 2.5th percentile positive iff zero-valued replicates <=50 (index 49.975).
positives=[]; tables=[]; zeros=[]
for i in range(mc):
    s=rng.multinomial(n,p)
    b=rng.multinomial(n,s/n,size=R)
    nn,signs=sums(b)
    num_zero=int((signs.max((1,2))<=0).sum())
    positive=(num_zero<=50)
    if i<2:
        v=direct(b)
        ck('direct refit vs sign shortcut '+str(i),bool(np.quantile(v,.025)>0),positive)
        print('sample',i,'point',direct(s).item(),'paired percentiles',np.quantile(v,[.025,.975]))
    positives.append(positive);tables.append(s);zeros.append(num_zero)
print('population null by convexity: best S=best donor=base. Samples with raw empirical 2.5th percentile >0',sum(positives),'of',mc)
print('Not coverage of any actual model. Counts are before display rounding.')
# Robustness to enclosing each optimized value within .001 mm. Reuse same count arrays via a second seeded stream.
rng=np.random.default_rng(seed);initial_draws=rng.multinomial(n,p,size=R)
def safe_margin(counts):
    # evaluate only a feasible S solution r = max(score,0); donor true optimum is fixed (nonpositive projection).
    size,numerator=sums(counts)
    m=numerator/np.maximum(size[:,:,None],1)
    r=np.maximum(m,0.)
    gain=np.sqrt(2.)-((1+m)*np.hypot(1,1-r)+(1-m)*np.hypot(1,1+r))/2
    return (size*gain.mean(2)).sum(1)*500/n
cnt=0; equal=0;lowers=[]
for i in range(mc):
    s=rng.multinomial(n,p)
    b=rng.multinomial(n,s/n,size=R)
    equal+=int(np.all(s==tables[i]) and int((sums(b)[1].max((1,2))<=0).sum())==zeros[i])
    vals=safe_margin(b)
    if i<2:ck('analytic feasible lower bound independently below optimum '+str(i),bool((vals<=direct(b)+1e-11).all()),True)
    q=float(np.quantile(vals,.025));lowers.append(q)
    cnt+=int(q>.002)
ck('stream replay on same synthetic draws and sample identity',equal,mc)
print('at least this many samples have 2.5th percentile >.002 mm (feasible lower bound)',cnt,'of',mc,'median lower quantile',np.median(lowers))
print('RESULT: PASS')