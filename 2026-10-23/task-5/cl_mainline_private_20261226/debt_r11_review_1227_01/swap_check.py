"""R11 auxiliary estimates and source counterexample. Only the two authorized numpy generators, no observed scenes."""
from pathlib import Path
import numpy as np,sys,hashlib
path=Path(r'cl_mainline_private_20261226\cl_dg_1227\split_and_certify_check.py').resolve()
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='bcbb63135e7526feadb222c393b379e0a494cc978a5cb05b52f1277252b89b75'
ll=raw.decode().splitlines()
exec('\n'.join(ll[8:15]+ll[63:94]).replace("os.path.abspath(__file__)","str(path)")+'\n    return X,D,Y')
print('Python numpy',sys.version.split()[0],np.__version__,'injected only return X,D,Y after original 94. Synthetic.')
def T(s):
    print(s)
def report(a,n,w):
    r=np.random.default_rng([w,7])
    draws=r.multinomial(n,np.full(n,1/n),size=2000)
    v=draws@a/n
    print('means',a.mean(0),'draw q.025 for first100,600,2000',*(np.round(np.quantile(v[:b],.025,axis=0),6) for b in (100,600,2000)))
    print('max abs arm split discrepancy exact identities, expect near 0',np.max(abs(v[:,1]-v[:,2]-v[:,3])),np.max(abs(v[:,2]-v[:,4]+v[:,5])))
def readouts(u,X,D,Y,z):
    J=lambda q:length(q).mean(1)
    V=J(u-X[:,:,4]-D);B=J(u-X[:,:,3]);W=J(u-Y)
    return np.stack([B-V,W-V,z*(W-V),(~z)*(W-V),z*(J(u)-V),z*(J(u)-W)],axis=1)
T('columns alpha, total J, J_Z, J_A, O_own, O_borrow (gains vs calibrated baseline on Z)')
for start,own,size in [(600,0.,.1),(800,.2,.05)]:
    for j in range(3):
        u,Xt,Xe,fo,gr=picked(start+j,own,.5,size)
        X,D,Y=account(u,Xt,Xe,fo,gr,None)
        z=length(X[:,:,:3]).sum((1,2))==0
        print('synthetic subset',start+j,'z',z.sum(),len(u),'not official mask')
        report(readouts(u,X,D,Y,z),len(u),j)
T('Independent construction, 30 frames and identical 3 seeds repeated; 5 folds x 2 groups x 40 copies of eight types. signal g and h available in the prior')
F=30
n=3200
i=np.arange(n)
fo=i//640
gr=(i//320)%2
ty=i%8
z=(ty==0);g=(~z).astype(float);h=np.isin(ty,[1,2,3]).astype(float)
u0=g+h
prior=np.ones(n)
pG=np.where(z,.75,1.)
G=pG*(pG>.8);N=g.copy()
src=(i//8)*8+((ty+1)%8)
cand=2*h-1
def score(m):
    s=abs(prior)-abs(prior-m)
    return m*(s>0)
s=score(cand);d=score(cand[src])
print('types (u,G,N,p_G,S,Sborrow)',np.c_[u0,G,N,pG,s,d][:8].T)
print('own and borrowed scoring rule identical and positive-score gate training gains vs opening none and opening all',[(float((abs(u0)-abs(u0-score(a))).mean()),float((abs(u0)-abs(u0-a)).mean())) for a in (cand,cand[src])])
print('donor distinct, same group/fold and permutation, expected True',np.all(src!=i),np.all(gr==gr[src]),np.all(fo==fo[src]),len(np.unique(src))==n)
print('check fixed predictions: h maps directly to S; receiver prior gives exact target. expected 0',abs(s-h).max(),abs(u0-(G+h)).max())
v=G+s;y=G+d
# For the borrowed fit: two rows where d=1 in active region, five d=0 there, and d=1 on Z.
# A feasible L1 subgradient for residual u-y is -1 on Z, +1 on the missed H, .5 on the two hit H, -.5 on four L.
# Check dual with both columns, so valid even with nonnegative restrictions.
r=np.array([-1.,.5,.5,1.,-.5,-.5,-.5,-.5])[ty]
bcert=np.array([0,1,1,1,-.75,-.75,-.75,-.75])[ty]
print('expected [0,0,.25,.25,0,.375,.375] for dual equalities, feasible losses and lower bounds')
print((r*G).mean(),(r*d).mean(),np.mean(abs(u0-y)),(r*u0).mean(),(bcert*G).mean(),np.mean(abs(u0-G)),(bcert*u0).mean())
L=lambda x: abs(u0-x)
m=np.stack([L(G)-L(v),L(y)-L(v),z*(L(y)-L(v)),(~z)*(L(y)-L(v)),z*(abs(u0)-L(v)),z*(abs(u0)-L(y))],axis=1)
print('exact optimum expected [.375,.25,.125,.125,0,-.125]')
report(m,n,271212)
# Compare synthetic helper's smoothed fits with analytic unsmoothed optimum, not replacing the target experiment.
u=np.zeros((n,F,2));u[:,:,0]=u0[:,None]
Xe=np.zeros((n,F,7,2))
Xe[:,:,:,0]=np.stack([G,0*G,N,s,z*pG,0*G,d],axis=1)[:,None]
Xt={(a,b):Xe[fo==b] for a,b in itertools.permutations(range(5),2)}
X,D,Y=account(u,Xt,Xe,fo,gr,None)
print('actual helper fit (smoothed proxy), same draws')
report(readouts(u,X,D,Y,z),n,271212)
# Hand examples for property 31 in terms of stored errors. Both CG and N6 off, CG on with zero residual change, N6 on alone.
u=np.array([1.,1.,1.]);cg=np.array([0.,2.,0.]);nn=np.array([0.,0.,2.])
E=np.array([1.,-2.,3.]); mask=(cg==0)&(nn==0)
print('property31 original hand example: first entry only',np.array([1.,0.]).mean(),'expect .5')
print('independent membership test all three zero gains. observed action z vs erroneous z',mask,(abs(u-cg)==u)&(abs(u-nn)==u),'expected [1 0 0] [1 1 1]')
print('split Z vs active and sum',np.mean(mask*E),np.mean((~mask)*E),np.mean(E),'expect 1/3,1/3,2/3')
print('additional unequal precomputed errors for different masks: J=[1,-2,4]. if CG-only mistakenly flagged Z, or N6-only, the sums still close.')
for mask in (mask,(cg==0),(nn==0),np.ones(3,bool)):
    f=np.array([1.,-2.,4.]);print(mask,(mask*f).sum()/3,((~mask)*f).sum()/3)
print('source simulation arithmetic no-signal selected and all',5/48,11/300,'signal selected and all',188/197,188/200,'if total=188 and selected=188 ->0 of remaining 3. R left conditional',135/197)
print('END')