"""Independent deterministic algebra, paired sensitivity and counterexamples. Synthetic only."""
import math,sys, numpy as np
print(sys.version, np.__version__,"RNG 12280172; python -B directions.py")
rng=np.random.default_rng(12280172)
norm=lambda x: np.linalg.norm(x,axis=-1)
unit=lambda x: x/np.where(norm(x)>0,norm(x),1.)[...,None]
def check(tag,v,ref):
    print(tag,"observed",v,"expected",ref)
    assert np.allclose(v,ref,rtol=0,atol=2e-11)
def lines(R,gain,alpha=.025):
    d=norm(R[:,0]-R[:,1])
    n=2*len(R)
    H=norm(R).mean()
    C=norm(R[:,0]+R[:,1]).mean()/2
    T=C+math.sqrt(math.log(1/alpha)*sum(d*d))/n
    A=C+np.sqrt(2*math.log(1/alpha)*np.square(norm(R)).sum())/n
    dcrit=2*n*max(0,gain-T)/sum(d) if sum(d)>0 else 0.
    mmcrit=2*max(0,gain-A)
    return np.array([H,C,T,A,dcrit,mmcrit])
print('columns H, C, Tdirection, Tmm, weighted direction threshold, mean transport threshold')
# 80 scenes across four states, ten preformed pairs per state. conditioning is per scene
prod=np.repeat([1.,-1.,-1.,1.],20)
dep=np.tile([1.,-1.],40)
for name,z,expected in [('prior product',prod,1.),('balanced private signal realization',dep,0.)]:
    R=np.stack([z*0,z],axis=-1).reshape(-1,2,2)
    a=lines(R,1)
    check(name+' group C',a[1],expected)
    print(name,a)
    if name.startswith("prior"):check('prior pair no rejection', a[2:4]>=[1,1],[True,True])
    else:check('decision lines for alternating realization',a[2:4],[math.sqrt(2*math.log(40)/80)]*2)
R=np.stack([dep*0,dep],axis=-1).reshape(-1,2,2)
print('same line if alternating signs determined by tiny changes in the prior',lines(R,1))
x=np.array([-5e-10,5e-10])
check('constant student and predictor. sign from prior, residual magnitude 1. Gap in x, gap in b', [x.ptp() if hasattr(x,'ptp') else np.ptp(x), np.ptp(np.sign(x))],[1e-9,2.])
check('conditional law is even smooth: two separated trajectories, tanh(K x)', np.ptp(np.tanh(4e10*x)),2.)
check('Lipschitz physical displacement y=x, R=x, q=0. Gain, angular gap, transport', [np.abs(x).mean(),np.ptp(np.sign(x)),np.ptp(x)],[.5e-9,2.,1e-9])
# predictor may be exactly the conditional arithmetic mean
# +/- directions: mean zero with imbalanced radii; true distribution supported away from 0.
b=(.9-.1)
check('opposite laws. same perfectly predicted mean 0 yet b gap', [.9*1-.1*9,2*b],[0,1.6])
# RFF student bound, actual finite shift smaller
X=rng.normal(size=(1800,8)); Y=X+rng.normal(size=X.shape)*.04
B=rng.normal(size=(32,2)); W=rng.normal(size=(8,32)); c=rng.random(32)
student=lambda x:np.sqrt(2/32)*np.cos(x@W+c)@B
gap=norm(student(X)-student(Y))
bound=np.sqrt(2/32)*np.linalg.norm(B,2)*norm((X-Y)@W)
check('fixed random features: output shift > bound',int(sum(gap>bound+1e-11)),0)
# Discrete couplings between conditional residual laws: same probability per paired latent atom.
# Test also exact zeros, angle flip and shared rays.
N=10000
v=rng.normal(size=(N,6,2)); w=rng.normal(size=v.shape)
v[:200]=0;w[100:300]=0;w[300:500]=v[300:500]*3;w[500:550]=-v[500:550]
a,b=rng.normal(size=(2,N,1,2)); dl=norm(v-w); tau=.6
br=norm((unit(v)-unit(w)).mean(1))
margin=(np.maximum(1-norm(v)/tau,0)+np.maximum(1-norm(w)/tau,0)).mean(1)
excess=br-np.minimum(2,margin+dl.mean(1)/tau)
check('clipped direction inequality failures',sum(excess>2e-12),0)
G=(norm(v)-norm(v-a)+norm(w)-norm(w-b)).mean(1)/2
C=norm(a+b)[:,0]/2
A=norm(v)+norm(w)-norm(v+w)
ub=C+A.mean(1)/2
diff=norm(a-b)[:,0]
check('pointwise triangle defect negative or exceeds distance',sum(((A<-1e-11)|(A>dl+1e-11)).ravel()),0)
check('gain exceeds coupled angle or direction bound', [sum(G>ub+1e-11), sum(G>C+.25*br*diff+1e-11)],[0,0])
den=norm(v)+norm(w)+norm(v+w)
eq=norm(v)*norm(w)*norm(unit(v)-unit(w))**2
check('angle expression maximum abs error',np.max(abs(A*den-eq)),0.)
# Necessary limits of selected one-fold thresholds. Synthetic design estimates only.
for n,alpha in [(649,.025),(994,.025),(649,.025/15),(994,.025/15)]:
    floor=math.sqrt(2*math.log(1/alpha)/n)
    for ratio in [3.63/29.5,.45/16.8]:
        print('n/one-sided alpha/ratio/threshold minimum relative to H/required C/H below (negative impossible)',n,alpha,ratio,floor,(ratio-floor)/(1-floor))
# A three-row active-block example, repeat five folds (replicates not extra independent units).
# CG uses its own scaled prior only when length > 1.5. N6 vertical direction and projection gate. All active via N6.
G=np.array([[2.,2.],[0,1.],[0,.5]])
S=.5*G
cg=norm(G)>1.5
n6=np.abs(G[:,1])>.25
X=(G[:,0]*cg)[:,None]*np.array([1,0])
Y=(G[:,1]*cg)[:,None]*np.array([0,1])
N6=n6[:,None]*np.array([0.,1.])
sx=S*np.array([1.,0]);sy=S*np.array([0.,1])
old=np.stack([X.ravel(),Y.ravel(),N6.ravel()],axis=1)
full=np.column_stack([old,sx.ravel(),sy.ravel()])
check('masks',[*cg,*n6],[1,0,0,1,1,1])
check('rank of old and expanded 5 columns',[np.linalg.matrix_rank(old),np.linalg.matrix_rank(full)],[3,4])
check('S own selection, pS same ratio each fold, new X column = old/2',norm(sx-X/2).max(),0)
check('pS error in full span',norm(S-sx-sy).mean(),0.)
# old can get the first row exactly and can only use a common vertical t on rows 2,3
# |.50-t| + |.25-t| >= .25, attained at t=.375
check('error of reduced family',norm(S-(X/2+Y*.3125+N6*.375)).mean(),1/12)
print('2000 paired resamples. 5 folds, 20 copies per type each fold, synthetic diagnostics at fixed columns only.')
idx=rng.integers(3,size=(2000,300))
reduced=.25*np.minimum((idx==1).sum(1),(idx==2).sum(1))/300
print('loss gap full family 0 every resample. reduced positive count & lower quantile',sum(reduced>0),np.quantile(reduced,.025))
check('reduced valid positive count (cannot apply to full family)',sum(reduced>0),2000)
# masks need to be the same in telescoping. No donor => donor is stationary, no pure replacement effect is reported here
v=np.array([0.,0.]); F=v.copy(); w2=np.array([0.,1.]); avail=np.array([1.,0.])
check('pure menu vs full bridge vs missing amount',[np.mean(avail*(w2-v)),np.mean(w2-F)+np.mean(F-v),np.mean((1-avail)*(w2-v))],[0.,.5,.5])
# no extra info; predicts r perfectly; residual +/-1. Fraction of predictable energy = .04
R=np.array([1.]*6+[-1.]*4)
check('rho not required on both sides', [R.mean()/np.sqrt(np.mean(R**2)),R.mean()**2/np.mean(R**2),1],[.2,.04,1])
print('RESULT: PASS')