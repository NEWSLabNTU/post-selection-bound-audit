"""Support-only inference from approved counts, plus independent exact L1 cases (collinear ADE)."""
from pathlib import Path
from hashlib import sha256
import json,sys
import numpy as np
d=Path(r'cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json').read_bytes()
print('source',sha256(d).hexdigest(),'target','946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8')
assert sha256(d).hexdigest()=='946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8'
D=json.loads(d)['by_support']['own']
n=D['n']
a=[]
for r in D['counts']:
    s,c,h=map(r['acted'].get,['S|F0','CG|F0','N6|F0'])
    lo=max(0,s-c-h);top=min(s,n-max(c,h))
    print('seed, n, S, CG, N6, S and neither min/max, fraction of S at min, of replaceable at min:',r['seed'],n,s,c,h,lo,top,lo/s,lo/n)
    a.append((s,lo,top))
q=np.sum(a,0)
print('pooled S/min/max',q,'shares pooled min/max',q[1:]/q[0], 'expected minimum: 953/5315',q[1]==953 and q[0]==5315)
print('above is about masks only; no displacement value inferred')
print('synthetic replay python',sys.version.split()[0],'numpy',np.__version__,'seed 27122026')
# exact projection to a subspace with one signed direct column per block via weighted median.
def fit(u,x):
    i=x!=0
    ratio=u[i]/x[i]; w=abs(x[i]); j=np.argsort(ratio)
    beta=ratio[j[np.searchsorted(np.cumsum(w[j]),w.sum()/2)]]
    e=u-beta*x
    # dual norm unit ball at zero-residual entries: balance column sign exactly
    z=np.sign(e); tie=abs(e)<1e-10
    z[tie]=0
    if (tie&i).any():
        z[tie]=np.sign(x[tie])*(-(z@x)/np.sum(abs(x[tie])))
    return abs(e).mean(),z
rng=np.random.default_rng(27122026)
mx=np.full(10,-1e9)
for it in range(3000):
    m=24
    U=rng.integers(-15,16,m);X=rng.integers(-4,5,m);S=rng.integers(-5,6,m)
    X[:3]=0;X[3]=1
    t=rng.integers(0,7)/2;v=X*rng.integers(-3,5)+t*S
    B,z=fit(U,X); M,dual=fit(v,X)
    R=B-abs(U-v).mean(); G=z@v/m
    floor=sum(abs(v[X==0]))/m
    F=M-floor
    M1,z1=fit(v[X!=0],X[X!=0])
    # contracted, still feasible dual as in a certified approximate solve
    y=.99*z; delta=B-(y@U)/m; C=abs(U-v).mean()-y@(U-v)/m
    d=[max(abs(z))-1,abs(z@X),abs(B-z@U/m),R-G,G-M,abs(M-t*fit(S,X)[0]),abs(F-M1*np.mean(X!=0)),abs(R-y@v/m-delta+C),R-y@v/m-delta,abs(M-dual@v/m)]
    mx=np.maximum(mx,d)
print('3000 independent exact median tests. order max norm-1, orthog, gap, R-G, G-M, scaling, decomposition, gap identity, gap upper violation, support dual equality, expect <=1e-10',mx)
# Sample distance may be the same when inactive action support vs. changed displacement on active support is the reason.
for x,s in [(np.array([0,1]),np.array([2,0])),(np.array([1,1]),np.array([1,-1]))]:
    print('X,S',x,s,'M',fit(s,x)[0],'inactive-part',sum(abs(s[x==0]))/len(x),'expected M=1 and inactive terms 1,0')
# Non-identification of V by S alone. Pick x=0 under controls. V forecast=0 regardless of S when t=0.
print('M(S) positive yet M(V) zero under t=0',fit(np.array([2,0]),np.array([0,1]))[0],fit(np.array([0,0]),np.array([0,1]))[0])