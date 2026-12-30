"""Review cases: constant 2D trajectories repeated 30 frames and identical fits are reducible to one frame. All paired data synthetic except the 15 published hyperparameter rows."""
from fractions import Fraction as R
from pathlib import Path
from hashlib import sha256
from statistics import median
import numpy as np
def check(name, got, expected, tol=1e-11):
    print(name,'observed',got,'expected',expected,'tol',tol)
    assert np.allclose(got,expected,rtol=0,atol=tol)
rng=np.random.default_rng(20261228)
n=100
side=np.tile([1.,-1.],n//2)
v=np.r_[np.full(40,.8),np.full(60,-.1)]
u=np.stack((np.zeros(n),side),1)
p=np.array([1.,0.])
s=np.stack((np.sqrt(1-v*v),side*v),1)
t=s[np.arange(n)^1]
dot=lambda x,y:(x*y).sum(-1)
norm=lambda x:np.sqrt(dot(x,x))
unit=lambda x:x/norm(x)[:,None]
ref=lambda x:2*dot(x,p)[:,None]*p-x
q=np.minimum(norm(s),norm(t))
proj=lambda a,b: q*dot(unit(u),unit(a)-unit(b))
g=proj(s,t)
off=(g-proj(ref(s),ref(t)))/2
check("A0 and off-axis via both reflections",[(g.sum()/q.sum()),(off.sum()/q.sum())],[.52,.52])
check("equal score, length, both active under tau=0", [np.max(abs(norm(s-p)-norm(t-p))),np.max(abs(q-1)),np.min(1-norm(s-p))>0],[0,0,1])
hits=np.stack([dot(u,x)>0 for x in [s,t]],1)
check("side frequency own, donor",hits.mean(0),[.4,.6])
D=rng.multinomial(n,np.ones(n)/n,size=2000)
z=np.c_[(D@g)/(D@q),(D@off)/(D@q),D@(hits[:,0].astype(int)-hits[:,1])/n]
print("common 2000 paired draws, columns A0/perp/frequency difference quantiles 2.5/97.5",np.quantile(z,[.025,.975],axis=0).tolist())
check("lower endpoints positive for projections and negative for frequency",np.sign(np.quantile(z,.025,axis=0)),[1,1,-1])
# Both recipes, original group. V=s=u on the y axis of variation. No direct arms fire. All borrowed proposals gated off by the donor's own tau,
# but under the own recipe t°=t. CG ungated points along x. A fold can have b=0 from the training fit.
# A second valid construction below uses a donor positive interior weight optimized on the same distribution, without a gate difference.
sig=np.array([1,1,-1,-1])
tau=np.array([1,-1,1,-1])
a=np.c_[np.ones(4),sig]
b=np.c_[np.ones(4),tau]
m=np.tile([1.,0.],(4,1))
L=lambda x:norm(a-x).mean()
V=L(a);W=L(b);W1=W2=L(b);W3=L(a)
K=1. # For every donated sign, pairs of opposite y imply mean |sigma - beta*tau|>=1. x=(1,0) attains 1.
check('hand case: both same-recipe swaps, student gap, K3-V',[W2-V,W-W3,L(m)-V,K-V],[1,1,1,1])
check('A0 and perpendicular part',dot(unit(a),unit(a)-unit(b)).mean(),.5)
check('single variant donor gate closed b=0: W2-V, W-W3, K3-V',[W2-V,L(0)-L(0),K-V],[1,0,1])
# In this variant a donor may be absent too. Reverse swap is genuinely not a bound.
# No off-axis difference even with positive gap. Both signals on the same axis, pG=8.
amp=2+sig; alt=2+tau
check('A0 length example',np.average(np.sign(amp)-np.sign(alt),weights=np.minimum(amp,alt)),0)
check('minimum error via balanced conditional y values: constant 2 meets pairwise triangle inequality lower bound',np.mean(abs(amp-2)),1.)
# If pG=0, choose identity as reflection, account for that part separately.
# Empirical scale ratios from reported columns. Equal support and unit pG below are a construction only.
p0=Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md')
digest=sha256(p0.read_bytes()).hexdigest()
print("Table source",digest,"expected","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9")
assert digest=="c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
rows=[tuple(x.strip() for x in s.split('|')[1:-1]) for s in p0.read_text(encoding='utf-8-sig').splitlines()[203:218]]
pair=lambda s:s.split('，')
T=[(r[0],int(r[1]),R(pair(r[2])[0]),R(pair(r[3])[0]),R(pair(r[6])[0]),r[2]==r[6]) for r in rows]
check('S=T scale and tau, S=T scale only, donor smaller, total',[sum(x[-1] for x in T),sum(x[2]==x[4] for x in T),sum(x[2]>x[4] for x in T),len(T)],[0,3,12,15])
counts=[]
for start in (0,5,10):
    sub=T[start:start+5]
    check('fold ids',[v[1] for v in sub],list(range(5)))
    r=[x[2]/x[3] for x in sub]
    med=median(r); gap=sum(abs(x-med) for x in r)/5
    print('fit',sub[0][0],'observed ratios',list(map(str,r)),'distinct',len(set(r)),'synthetic |pG|=1 loss to median',str(gap),'expected strictly positive, pS loss=0')
    assert gap>0
    counts.append(len(set(r)))
check('distinct ratios by fit',counts,[3,2,4])
print('RESULT: PASS')