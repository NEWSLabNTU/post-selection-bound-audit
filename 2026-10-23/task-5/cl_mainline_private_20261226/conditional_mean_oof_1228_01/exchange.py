"""Exchangeable-pair upper test line for an existing scalar. No recomputed crossed trajectory losses needed in deployment; validation on synthetic only."""
import numpy as np, itertools,math
from math import sqrt,log,exp
rng=np.random.default_rng(26122802)
def eq(k,x,y,tol=1e-10):
    print(k,'observed',x,'expected',y,'tol',tol);assert np.allclose(x,y,atol=tol,rtol=0)
def J(x):return np.linalg.norm(x,axis=-1).mean(axis=-1)
def testline(R,w,alpha=.025):
    H=w @ J(R).mean(1)
    b=w @ J(R.mean(1))
    sep=J(R[:,0]-R[:,1])
    v=((sep*w)**2).sum()
    T=b+np.sqrt(v*np.log(1/alpha)/2)
    return H,b,v,T
# In each of the two worlds, one sign repeated across T=30 frames in a scene.
for k in (0,5,6,7,8,20):
    n=40
    R=np.zeros((n,2,30,2));R[:,:,:,1]=1;R[:k,1,:,1]=-1
    H,b,v,T=testline(R,np.full(n,1/n))
    emp=exp(-2*(1-b)**2/v) if k else 1
    print('pairs',n,'opposite',k,'Gamma=1, H,C,U_alpha,Hoeffding bound,sharp at saturation',H,b,T,emp,2.**(-k))
    eq('predictions alone: max Gamma clears simple line iff k>=8; saturated bound iff k>=6',[H>T+1.e-12,2.**(-k)<.025],[k>=8,k>=6])
    eq('cancellation budget and concentration',[H-b,v],[k/n,4*k/n**2])
# small exhaustive check of the actual assignment distribution. No exchange of external data.
worst=0.;bad=0;finite=0
n=8;pm=np.array(list(itertools.product([-1.,1.],repeat=n)))
for j in range(1000):
    R=rng.normal(size=(n,2,4,2)); R[:,1]=-.85*R[:,0]+.15*R[:,1]
    Y=rng.normal(size=(n,2,4,2))*.05+R*(1. if j%2==0 else -1.)
    w=rng.uniform(.5,1.5,size=n); w/=w.sum()
    H,C,v,T=testline(R,w)
    g=J(Y).mean(1)-J(Y-R).mean(1)
    gswap=J(Y).mean(1)-J(Y-R[:,::-1]).mean(1)
    mu=.5*(g+gswap);c=.5*(g-gswap)
    bad+=int((mu>J(R.mean(1))+1e-11).any() or (abs(c)>.5*J(R[:,0]-R[:,1])+1e-11).any())
    G=w@mu+pm@(w*c)
    if v>0:
        lo=G>C+1e-12
        p=np.ones(len(G))
        p[lo]=np.exp(-2*(G[lo]-C)**2/v)
        errs=np.arange(1,len(G)+1)/len(G)-np.sort(p)
        worst=max(worst,np.max(errs))
        finite+=np.count_nonzero(lo)
print('exhaustive toy assignments 1000 x',len(pm),'nontrivial lines',finite)
eq('conditional mean/range inequalities failures; largest positive deviation of rejection probability over alpha',[bad,worst],[0,0])
# Null where saturated assignment certificate is exact. For n=8 pairs each consists of one + and one -;
# two unordered targets also opposite. Under iid independent assignment conditional on these sets, Gamma=1 happens iff all n signs agree.
G=pm.mean(axis=1)
eq('null exact tail at saturation, 8 opposite pairs',np.mean(G>=1),2**-8)
# Conditional-on-X upper confidence bound on B_X from known envelopes. No common upper on all future experiments assumed.
# One independent observation per x within fold, n fixed targets. Y sign .75. Exact paired statistic per pair =1 iff signs coincide.
n=40;p=.75; q=p*p+(1-p)**2;B=abs(2*p-1);alpha=.025
pad=math.sqrt(log(1/alpha)/n)  # 2n independent scenes with possible change 1/n in C.
prob=sum(math.comb(n,k)*(q**k)*((1-q)**(n-k)) for k in range(n+1) if k/n+pad<B)
print('B upper from i.i.d bounded signs. actual miss prob',prob,'expected <=',alpha,'padding',pad);assert prob<=alpha
# If observations assigned oppositely via sorting observed S even at common X, pairs are outcome-selected; test no longer valid.
# If neighbors just close, sign varies deterministically at arbitrary high frequency. H=Gamma=1 can occur with zero queried information.
H,C,v,T=testline(np.tile([[[[0.,1.]],[[0.,-1.]]]],(40,1,1,1)),np.full(40,1/40))
print('false direction if ignoring unequal-X sign jump: Gamma=H=1 C=',C,'invalid cutoff',T,'expected invalid cutoff <1');assert T<1
print('RESULT: PASS')