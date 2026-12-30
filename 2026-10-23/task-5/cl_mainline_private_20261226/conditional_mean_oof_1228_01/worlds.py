"""Exact finite worlds and upper-bound routes for a(J(S-f)), no model inputs. Units arbitrary per frame repeated to 30 identical frames."""
import sys, math, itertools, numpy as np
from fractions import Fraction as Q
print('Python',sys.version,'numpy',np.__version__)
def eq(title,observed,expected,tol=1e-11):
    print(title,'observed',observed,'expected',expected,'tol',tol)
    assert np.allclose(observed,expected,atol=tol,rtol=0)
# sigma agrees with X's product with probability (1+k)/2. X is balanced. Students have horizontal coordinate 1.
# Thus all risks below are purely vertical. The law of (S,f) ignoring X, score-only borrowing, and Gamma are invariant.
for k in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
    w={}
    for x,y,s in itertools.product((-1,1),repeat=3):
        w[x,y,s]=(1+k*x*y*s)/8
    m={(x,y):4*sum(w[x,y,t]*t for t in (-1,1)) for x,y in itertools.product((-1,1),repeat=2)}
    B=sum(w[i]*abs(m[i[:2]]) for i in w);L=sum(w[i]*abs(i[2]) for i in w)
    sq=sum(w[i]*i[2]**2 for i in w);N=sum(w[i]*(i[2]-m[i[:2]])**2 for i in w)
    gam=sum(w[i]*(abs(i[2])-abs(i[2]-i[2])) for i in w)
    pair=prod=Q(0)
    for x,y,s,t in itertools.product((-1,1),repeat=4):
        pr=w[x,y,s]*w[x,y,t]*4
        pair+=pr*Q(abs(s+t),2);prod+=pr*s*t
    print("k=",str(k),"[B, Gamma, L, OOF sq, irreducible sq, Cpair, cross product] observed",list(map(str,(B,gam,L,sq,N,pair,prod))),"expected k,1,1,1,1-k^2,(1+k^2)/2,k^2")
    assert (B,gam,L,sq,N,pair,prod)==(k,1,1,1,1-k*k,(1+k*k)/2,k*k)
# Noisy outcome given X, preserved mean B=0. Saturation U=S guarantees the new information world has Gamma=1, not automatic otherwise.
# Coarsening, duplicates and shared action. Signs in D are deterministic if X is known, mixed at coarser X.
eq('D: B if whole X is retained, Jensen using signs pooled by student prediction, same-X matched pairs',
   [np.mean(np.abs([1,-1,-1,1])),abs(np.mean([1,-1,-1,1])),np.mean(np.abs([2,-2,-2,2]))/2],[1,0,1])
eq('N: B, triplicate same sign within one scene, 2 independent draws norm upper, 3 independent draws norm upper',
   [0,1,np.mean([abs(np.mean(c)) for c in itertools.product((-1,1),repeat=2)]),np.mean([abs(np.mean(c)) for c in itertools.product((-1,1),repeat=3)])],[0,1,.5,.5])
# Close X does not guarantee close conditional means. Pairs opposite even arbitrarily near.
for delta in [1e-2,1e-9]:
    x=np.array([0,delta]);z=np.where(x<delta/2,1.,-1.)
    eq('near deterministic sign discontinuity, delta='+str(delta)+', B, Cpair, half-diff, cross, cross+half squared diff',
       [np.abs(z).mean(),abs(z.mean()),abs(z[0]-z[1])/2,np.prod(z),np.prod(z)+(z[0]-z[1])**2/2],[1,0,1,-1,1])
# Distinct context lookup prior. Upper collision probability for 5858 independent scenes at 10^12 contexts.
n=5858;M=10**12;uc=n*(n-1)/(2*M)
print('illustrative birthday bound n,M,collision<=',n,M,uc,'uniform 95% upper bound can fall below 1 in independent world with prob <=',.05+uc,'expected <.05002')
assert .05+uc < .05002
# Finite nonlinear student example: reproduce previous feature construction. No teacher data.
rng=np.random.default_rng(6122801);n=256
X=rng.standard_normal((n,6));X=(X-X.mean(0))/X.std(0)
dist=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=-1);wm=np.median(dist[np.triu_indices(n,1)])
Z=[np.cos(X@rng.normal(size=(6,24))/(h*wm)+rng.uniform(0,2*np.pi,24)) for h in (.5,1.,2.)]
F=np.column_stack([X]+Z);D=F[:128]-F[128:]
Q0=np.linalg.qr(D,mode='reduced')[0];c=rng.normal(size=128);c-=Q0@(Q0.T@c);c=np.r_[c,-c]/max(abs(c))
eq('nonlinear moment',np.max(np.abs(F.T@c)),0.)
h=abs(c).mean();M2=np.mean(c*c)
for world in ['D','N']:
    rr=(np.repeat(c[:,None],n,axis=1) if world=='D' else np.tile(c,(n,1)))
    B=abs(rr.mean(1)).mean()
    C=float(np.mean(abs((c[:,None]+c[None,:])/2))) if world=='N' else h
    P=float(np.mean(c[:,None]*c[None,:])) if world=='N' else M2
    print('nonlinear',world,'Gamma=H',h,'B',B,'Cpair',C,'P',P,'RMS bound',np.sqrt(max(0,P)),'sample second moment',M2,'expected B<=C<=H / B^2<=P')
    assert B-1e-12<=C<=h+1e-12 and B*B<=P+1e-12
# Same empirical H as a deterministic lookup null but observed opposite on an exact independent pair is possible: sample C is not a pointwise bound.
p=Q(3,4);print('single exact pair with P(+) = .75, B=.5, sample pair mean norm=0 w.prob.',str(2*p*(1-p)),'expected 3/8')
assert 2*p*(1-p)==Q(3,8)
# Norm vs squared, heterogeneous a and discontinuous gates. Independently generated finite conditional measures.
rng=np.random.default_rng(260128)
R=lambda a:np.linalg.norm(a,axis=-1)
rep=4000
s=rng.normal(size=(rep,6,5,2));s*=rng.binomial(1,.7,size=(rep,6,5,1))
f=rng.normal(size=(rep,6,1,2));a=rng.uniform(0,2,(rep,6,1,1))
r=a*(s-f);t=r.mean(2)
x=r[:,::2];y=r[:,1::2]
pair=R(.5*(x[:,:,:,None,:]+y[:,:,None,:,:])).mean((1,2,3));cr=(x[:,:,:,None,:]*y[:,:,None,:,:]).sum(-1).mean((1,2,3))
B=R(t).mean(1);L=R(r).mean((1,2));mid=R(t[:,::2]-t[:,1::2]);diff=np.mean(mid,1)/2
trueM=(t*t).sum(-1).mean(1)
eq('P correction in heterogeneous designs maximum absolute discrepancy',max(abs(trueM-cr-(mid**2).mean(1)/2)),0)
eq('norm sensitivity violations',[(B>pair+diff+1e-12).sum(),(B>L+1e-12).sum(),(B**2>trueM+1e-12).sum()],[0,0,0])
print('RESULT: PASS')