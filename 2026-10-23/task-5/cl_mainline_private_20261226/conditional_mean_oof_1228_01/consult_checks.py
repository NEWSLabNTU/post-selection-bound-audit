"""Finite independent examples with no file, model, or label inputs."""
from itertools import product
from math import sqrt, log, isclose
import numpy as np
def verify(name, observed, expected):
    print(name, 'observed',observed,'expected',expected)
    assert isclose(observed,expected,rel_tol=1e-11,abs_tol=1e-11)
def J(R):return np.linalg.norm(R,axis=-1).mean(axis=-1)
def limits(R,G,alpha=0.025):
    center=np.empty_like(R)
    for g in np.unique(G):
        center[G==g]=R[G==g].mean(axis=0)
    H=J(R).mean()
    C=J(center).mean()
    W1=np.square(J(R-center)).mean()
    W=np.square(R-center).sum(axis=-1).mean()
    assert W1<=W+1e-12
    T=C+sqrt(2*log(1/alpha)*W1/len(R))
    return H,C,W1,W,T
def examples():
    n=80
    X=np.repeat([-1,1,1,-1],20)
    allsame=np.repeat(np.arange(4),20)
    D=np.stack([np.zeros(n),X],-1)[:,None,:]
    s=np.array([1,-1,1,-1,1,1,-1,-1]*10)
    N=np.stack([np.zeros(n),s],-1)[:,None,:]
    for name,R,G,c,w in [('D',D,allsame,1,0),('N',N,allsame,0,1),('N fixed pairs',N,np.arange(n)//2,.5,.5),('unique',N,np.arange(n),1,0),('D false grouping',D,np.zeros(n),0,1)]:
        h,ci,w1,wi,t=limits(R,G)
        verify(name+' H',h,1)
        verify(name+' C',ci,c)
        verify(name+' W1',w1,w)
        verify(name+' W',wi,w)
        verify(name+' threshold',t,c+sqrt(2*log(40)*w/80))
    res=np.array([1,1,-1,-1])
    prior=np.array([1,-1])
    verify("two-draw norm expectation for Pr(+)=.75",.75**2+.25**2,.625)
    verify("two-draw norm below true .5",2*.75*.25,.375)
    # S=1 whenever first latent sign positive, U can have same median for both actions
    atoms=[(1,1,.5),(-1,1,.3),(-1,-1,.2)]
    verify('Astra example B',abs(sum(a*p for a,u,p in atoms)),0)
    verify('Astra example Gamma',sum((abs(u)-abs(u-a))*p for a,u,p in atoms),.4)
    verify('prior best',min(sum(p*abs(u-c) for a,u,p in atoms) for c in prior),.4)
    verify('menu best',sum(min(sum(p*abs(u-c) for a,u,p in atoms if a==s0) for c in prior) for s0 in prior),.4)
    for k in (0,.25,.5,.75,1):
        # matched marginal sign distribution. f is the same student under all k
        hyp=0.
        for xy,z in product([-1,1],repeat=2):
            prob=(1+k*xy*z)/4
            hyp += prob*abs(z-k*xy)
        verify("loss difference using the conditional mean student k="+str(k),hyp,1-k**2)
def tails():
    rng=np.random.default_rng(122816)
    n=12
    ZZ=np.array(list(product([-1.,1.],repeat=n)))
    p=np.prod(np.where(ZZ>0,.63,.37),axis=1)
    worst=0
    for i in range(160):
        R=rng.normal(size=(n,3,2))
        G=np.repeat([0,1,2],4)
        H,C,W1,W,T=limits(R,G)
        # Student-centered outcome vectors are independent given X,R. Enumerate 4096 futures.
        base=rng.normal(size=(3,3,2))[G]
        A=rng.normal(size=(3,3,2))[G]
        vals=[]
        for z in [-1,1]:
            Z=8*(base+z*A)
            vals.append(J(Z)-J(Z-R))
        v=np.where(ZZ>0,vals[1],vals[0]).mean(axis=-1)
        assert (p@v)<=C+1e-10
        worst=max(worst,p[v>T+1e-12].sum())
    print("160 designs x",len(p),"independent assignments each. Worst one-sided probability observed",worst, "expected <= .025")
    assert worst<=.025
    # Attainable null: all signs hidden, exact X one state. Conditional on balanced residuals,
    # |Z|=1, fixed R=+/-1. Gain equals the signed inner product.
    r=np.array([1.,-1.]*(n//2))
    v=(ZZ*r).mean(axis=1)
    t=sqrt(2*log(40)/n)
    tail=np.mean(v>t)
    verify("nonzero false rejection probability under fair signs",tail,13/4096)
    assert tail<.025
examples()
tails()
print("RESULT: PASS")