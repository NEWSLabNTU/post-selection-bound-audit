"""Synthetic mathematical checks, no physical inputs. Dimension-free results include no model-specific estimate."""
import numpy as np, math, sys
from fractions import Fraction as F
print('Python numpy',sys.version.split()[0],np.__version__)
print('n scenes, k informative, Pr(all omitted on a draw), mean omitted draws, Pr(any in 2000 iid draws)')
for n in [3247,4972]:
    for k in [1,2,3,4,5,8,10,12,15,20,25,30]:
        p=math.exp(n*math.log1p(-k/n))
        print(n,k,'%.10g %.10g %.10g'%(p,2000*p,-math.expm1(2000*math.log1p(-p))))
print('Conditional risk of >50 omissions if 2000 iid draws via binomial and log weights. Only an illustration when omission alone makes a certificate inconclusive.')
for k in [1,2,3,4,5,8]:
    n=3247;p=(1.-k/n)**n
    mass=math.fsum(math.exp(math.lgamma(2001)-math.lgamma(1+i)-math.lgamma(2001-i)+i*math.log(p)+(2000-i)*math.log1p(-p)) for i in range(51,2001))
    print(k,min(1,mass))
# Projection proof: supports weighted including all frames. Test on an arbitrary fixed design.
r=np.random.default_rng(121127); n=150; reps=500
worst=np.zeros(4)
for t in range(reps):
    G=r.normal(size=(n,2));N=r.normal(size=(n,2)); G[r.random(n)<.25]=0.;N[r.random(n)<.45]=0.
    w=np.sqrt(r.integers(0,8,n));f=np.zeros((2*n,3)); f[::2,0]=G[:,0]*w;f[1::2,1]=G[:,1]*w;f[:,2]=(N*w[:,None]).ravel()
    f/=np.linalg.norm(f,axis=0); rho=np.linalg.norm(f[:,:2].T@f[:,2]);lam=np.linalg.eigvalsh(f.T@f)[0]
    nu=((f[:,2]**2)*np.repeat((G==0).all(1),2)).sum()
    R=r.normal(size=(2*n,2));Q=np.linalg.qr(f)[0];R-=Q@(Q.T@R);R/=np.linalg.norm(R,axis=0)
    c=R[:,0]@R[:,1];sigma2=1+min(c,0)
    ang=np.linspace(0,np.pi/2,1001); g2=1+c*np.sin(2*ang)
    worst=np.maximum(worst,[abs(lam-1+rho),nu-1+rho*rho,nu/2-lam,abs(g2.min()-sigma2)])
print('expected <=1e-12: |eigmin-(1-rho)|, nu violation, nu/2 violation, cone singular value error',worst)
# Tight counterexample and strict hierarchy. Equal-frequency types have a visible binary prior.
# Target (1,1); p_G=(1,-1) times a shared scalar, off in both; group optimum P=0, x=(1,-1) one attainable choice.
# Borrowed correction=(0,1) and v=(.75,.75); all feasible as frozen losses.
for name,u,V,dp,bor in [('two-types', [1,1],[F(3,4)]*2,[1,-1],[0,1]),('one-type',[1],[F(3,4)],[0],[F(1,4)])]:
    u,V,dp,bor=map(lambda x:list(map(F,x)),(u,V,dp,bor))
    mean=lambda xs:sum(xs,F(0))/len(u)
    gg=lambda x:[abs(y)-abs(y-t) for y,t in zip(u,x)]
    a,b,p=gg(V),gg(bor),gg(dp);O,Ob,P=map(mean,[a,b,p])
    intra=mean([max(x,y) for x,y in zip(b,p)])
    print(name,'O, Borr, P, margin to best complete option, versus switch',O,Ob,P,min(O-Ob,O-P),O-intra)
    print('identity: switching premium, smaller one-way advantage, half absolute formula (expected equal)',intra-max(Ob,P),min(mean([max(0,x-y) for x,y in zip(b,p)]),mean([max(0,y-x) for x,y in zip(b,p)])),(mean([abs(x-y) for x,y in zip(b,p)])-abs(Ob-P))/2)
    if name=='two-types':
        print('joint output with nonnegative weights 1,2 on direct and borrowed', [x+2*y for x,y in zip(p if False else dp,bor)],'target',u)
# Sharper example: both direct and borrowed no worse than unchanged on each type, global direct coefficient genuinely optimal and any mixture of whole strategies chosen before observing group types.
# p=(1,0) vs u=(1,1), b=(0,1). V=.75. Explicit tie to priors. Extend to denom by Z mass.
p=[1,0];b=[0,1];v=[.75,.75]
print('clean 2-type example: u=(1,1); p_G=(1,0) gate off at tau >=1; best scalar w=1, donor=(0,1); v=(.75,.75); theoretical')
print('P Borr O margin_rival_global margin_switch margin_additive',np.mean(p),np.mean(b),np.mean(v),min(np.mean(v)-np.mean(p),np.mean(v)-np.mean(b)),np.mean(np.array(v)-np.maximum(p,b)),np.mean(np.array(v)-np.add(p,b)))
# separate world: true deployment refits are trained on other folds with a mixture of type C, v and b weights exact.
# u=(1,1,0), p=(1,0,0), donor d=(0,1,0), S=(1,1,1) with no observable future required. 
# L1 slope of S gives coeff 1. Add inactive costs: lower pairwise effect from 3rd type fraction <1/3; use 5 types instead. 
u=[1,1,1,1,0];p=[1,1,0,0,0];d=[0,0,1,1,0];s=[1,1,1,1,1]
print('five types prior-only, all true opt single weights =1, P,D,O=.4,.4,.6, joint gain=.8')
print('fits',[(min((sum(abs(z-w*a) for z,a in zip(u,x)),w)for w in [0,1,2])) for x in [p,d,s]],'net improvements',[np.mean([abs(z)-abs(z-a) for z,a in zip(u,x)])for x in [p,d,s,np.add(p,d)]])
# Matched cyclic donor preserving a multiset of signed displacements: ten types, tail preferred score prior. 4 repeats own +1,1 true? see next paragraph if needed.
# Separate interval lower ends vs paired draw-wise minimum.
x=np.ones(2000);y=x.copy();x[:40]=-1;y[40:80]=-1
print('separate q.025 and min after coupling; expected 1,1,-1',np.quantile(x,.025),np.quantile(y,.025),np.quantile(np.minimum(x,y),.025))
print('paired minimum for identical bad sets; expected 1',np.quantile(np.minimum(x,x),.025))
print('END')