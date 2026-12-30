"""Independent audit on frozen synthetic columns. No model, no site or label. Version 12 code lines 11-51 used verbatim for checking."""
import sys,math,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.py').resolve()
raw=p.read_bytes(); dd=hashlib.sha256(raw).hexdigest()
print('r12 expected/seen','18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967',dd)
assert dd=='18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967'
ns={'__file__':str(p)}
exec('\n'.join(raw.decode('utf8').splitlines()[10:51]),ns)
fit,certify,old,width,move=[ns[k] for k in ['fit','certify','floor_of','width','move']]
print('CASE M. Frozen x,B=stored 3*x, repeated per 30 frames. Three seeds identical, V=0, CG fires; all other columns zero. Full precision witness checked with Fraction.')
E=F(1,2**52);p2=2**47
g=np.ones(30);g[-10:]+=float(E)
base=3*g
u=base.copy();u[-10:]+=1/32
def vec(t):return np.column_stack([t,np.zeros_like(t)])
def mat(*cols):return np.stack([vec(t) for t in cols],1)
full=mat(g,base);red=mat(g);u2=vec(u)
print('early and late inputs via float.hex g, base, target',[(a[0].hex(),a[-1].hex()) for a in [g,base,u]])
res=[F(float(a))*(-3*p2)+F(float(b))*(p2+1)-F(float(y)) for a,b,y in zip(g,base,u)]
print('original feasible w_g,w_b',-3*p2,p2+1,'max absolute exact residual expected zero observed',max(map(abs,res)))
print('best unrounded G-only: weighted median at 3 (20 > 10*(1+eps)). loss exact',float((E+F(1,32))/3))
print('base-alone stored loss',np.mean(abs(base-u)),'own loss',0)
print('no deletion, expected safe fallback',certify(u2,full,np.array([3.,0.]),(1,)))
w,pr=fit(u2,red);rc=certify(u2,red,w);print('deleted mixture by equal-fold rule, w, objective, code certificate, U-L',w,pr,rc,pr-rc['low'])
# paired resampling for 5 folds, 2 speed groups, 10 identical scenes per group total; all identical zero-optimum witnesses, no row reuse across environments.
n=100
counts=np.random.default_rng(270011).multinomial(n,np.ones(n)/n,2000)
n0=counts[:,:50].sum(1)
cache={}
for l in set(n0.tolist()+[n-k for k in n0]):
    if not l:cache[l]=0;continue
    # all scene frames are equal by type; collapse exact repeated rows into counts
    cache[l]=certify(u2,red,w,c=np.full(30,float(l)))['low']
lb=(n0*np.array([cache[int(k)] for k in n0])+(n-n0)*np.array([cache[int(n-k)] for k in n0]))/n
print('original optimum all draws=0. deleted-column results positive count, q.025 lower, upper candidate, max purported gap (same frozen fit)',sum(lb>0),np.quantile(lb,.025),pr,pr-min(lb))
print('CASE S. no zero columns, no duplicate, no ill-conditioned design, just an extreme change of units.')
for k in [0,300,600]:
    x=np.full(30,2.**-k); X=mat(x);u0=vec(np.ones(30));w0=np.array([2.**k])
    print('column exponent',-k,'attainable loss',np.max(abs(u0-move(X,w0))),'raw low from all-zero search iterate',certify(u0,X,np.zeros(1))['low'],'true optimum expected 0')
print('CASE C. three independent-looking pairwise correlations. Old QR error despite no pair near collinear. Target reaches 0 exactly, raw r12 should fall back.')
eps=2.**-52
X=np.zeros((30,3,2));X[:,0,0]=1;X[:,1,1]=1;X[:,2]=1
X[-10::2,2,0]+=eps;X[-9::2,2,1]+=eps
t=move(X,[-p2,-p2,p2]);T=(X.transpose(0,2,1).reshape(-1,3));T/=np.linalg.norm(T,axis=0)
print('max pair cosine',np.max(abs(T.T@T-np.eye(3))), 'target tail',t[-2:].ravel())
print('old, r12 using zero iterate',old(t,X,np.zeros(3)),certify(t,X,np.zeros(3))['low'])
print('CASE D. joint percentile miss despite BOTH margins individually ranked above zero, on the same paired draws.')
# Z target=2, CG prior purely orthogonal, d_Z=2, held losses V=2-(.21+s), W=2-2s, s in +/-1. No training claim.
q=np.random.default_rng(270013).binomial(100,.5,2000);s=2*q/100-1
a=.21+s;b=.21-s;tt=np.minimum(a,b)
print('point each=.21; q025 direct, borrowed and paired-min',np.quantile([a,b,tt],.025,axis=1),'counts <=0',[(j<=0).sum() for j in [a,b,tt]])
print('CASE E. width at equal point weights and optional non-uniform weights. Zero residual first two scenes. z = +/-1 there, unconstrained. c=[3,1] per-frame.')
print('expected c-weighted 1.5, default unweighted 1, got width when c passed',width(vec(np.zeros(2)),vec(np.array([1.,0.])),0.,c=np.array([3.,1.])))
print('CASE F. exact certificate only. raw direction not dual feasible: one nonnegative ray p=1, target=1e-16, v=100, trial w=0. d(v)=0.')
print(certify(vec(np.full(30,1e-16)),mat(np.ones(30)),np.zeros(1),(0,),v=vec(np.full(30,100.))))
print('CASE G. Positive lower percentile not a positive point. n=2,000 interpolated quantile permits exactly 50 nonpositive. Point status is separate.')
print('q',np.quantile(np.r_[-np.ones(50),np.ones(1950)],.025),'#positive',1950)
print('Done. All conclusions about constructed frozen inputs. No real occurrence or real-data discovery.')