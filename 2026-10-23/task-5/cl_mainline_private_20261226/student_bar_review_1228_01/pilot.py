"""Replay ONLY the synthetic pilot already disclosed in student_inputs.txt and student_paired.txt.
No project imports, no registration/hard-gate evaluation. One-dimensional pilot. python -B -u pilot.py
Collapsing symmetric exclusions, centered normal equations from the training set.
"""
import sys,numpy as np
from itertools import combinations
print(sys.version, np.__version__, 'no external data')
A=(3.,30.,300.,3000.)
def one(i,width):
    m=3247//2; n=2*m; d=36
    rg=np.random.default_rng([i,17])
    x=np.tile(rg.standard_normal((m,d)),(2,1))
    y=np.repeat([1.,0.],m)
    x[:,0]=2*y-1
    fold=np.tile(rg.integers(0,5,m),2)
    rf=np.random.default_rng([i,width])
    u,v=rf.choice(n,300),rf.choice(n,300)
    # Reproduce the pilot's global, subsampled distance only for this replay.
    scale=np.median(np.linalg.norm(x[u]-x[v],axis=1))
    proj=x@rf.normal(size=(d,width))
    phase=rf.uniform(0,2*np.pi,width)
    fsets=[frozenset(j) for k in (1,2) for j in combinations(range(5),k)]
    preds=np.zeros((5,n))
    best={t:(np.inf,) for t in fsets}
    def stats(X,idx):
        R=X[idx]; mu=R.mean(0)
        # each fold has exactly as many ones as zeros
        assert y[idx].mean()==0.5
        R-=mu
        return R.T@R, R.T@(y[idx]-.5),mu
    def solve(G,rhs,a):
        K=G.copy(); K.flat[::1+len(G)]+=a
        return np.linalg.solve(K,rhs)
    for bw in (.5,1.,2.):
        H=np.cos(proj/(scale*bw)+phase)*np.sqrt(2./width)*np.sqrt(d)
        params={}
        for t in fsets:
            val=max(set(range(5))-t)
            omit=t|{val}
            if omit not in params:
                tr=~np.isin(fold,list(omit))
                G,rhs,mu=stats(H,tr)
                params[omit]=mu,np.column_stack([solve(G,rhs,a) for a in A])
            mu,co=params[omit]
            test=fold==val
            err=((H[test]-mu)@co+.5-y[test,None])**2
            best[t]=min(best[t],min((s,bw,a) for s,a in zip(err.sum(0),A)))
    for t in fsets:
        _,bw,a=best[t]
        H=np.cos(proj/(scale*bw)+phase)*np.sqrt(2./width)*np.sqrt(d)
        tr=~np.isin(fold,list(t))
        G,rhs,mu=stats(H,tr);coef=solve(G,rhs,a)
        for j in t:
            k=next(iter(t-{j})) if len(t)==2 else j
            test=fold==k
            preds[j,test]=(H[test]-mu)@coef+.5
    left=0
    for j,h in enumerate(preds):
        tr=(fold!=j)&(h!=0)
        # Convex 1D optimum by tracking subgradient signs.
        knots=y[tr]/h[tr]; wt=np.abs(h[tr])
        o=np.argsort(knots); c=(wt[o]).cumsum()
        a=max(0.,knots[o[np.searchsorted(c,c[-1]/2)]])
        left+=np.abs(y[fold==j]-a*h[fold==j]).sum()
    return 100*(1-left/m)
for width,ref in [(24,43),(400,95.8),(1200,97.3)]:
    values=[]
    for seed in range(6):
        z=one(seed,width);values.append(z)
        print('published pilot only. features',width,'pilot index',seed,'observed %',round(z,6),flush=True)
    print('mean observed %',np.mean(values),'reference %',ref,flush=True)
print('Completed. No qualifying run.')