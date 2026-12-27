"""Synthetic unit test for R10 reading and the difference between primal and dual values.
No study data. Every adversarial outcome is an intended diagnostic, not an acceptance run.
"""
from pathlib import Path
import sys, hashlib, numpy as np
print('python',sys.version.split()[0],'numpy',np.__version__)
src=Path(r'cl_mainline_private_20261226\cl_dg_1227\both_ends_and_gate_check.py').resolve()
raw=src.read_bytes(); expected='be88757b8c472e608a9453d5ec7a13d64b2115e4b7f04d61a3b653d498ce355f'
print('source',hashlib.sha256(raw).hexdigest(),'expect',expected)
assert hashlib.sha256(raw).hexdigest()==expected
l=raw.decode('utf8').splitlines()
g={'__file__':str(src),'__name__':'__main__'}
exec('\n'.join(l[7:14]+l[32:41]+l[68:78]),g)
# Two nearly parallel allowed signed directions. All rows have target = v = (0,1).
# Column 1 is CG along, column 2 is zero, column 3 N6; b and xV are zero.
for eps in (0.,1e-5,1e-8,1e-10,1e-13):
    u=np.tile([0.,1.],(10,1))
    X=np.zeros((10,5,2)); X[:,0,0]=1.; X[:,2,:]=[1.,eps]
    w,primal=g['fit'](u,X,(3,4),w=[0,0,0,1.,0])
    z=g['direction'](u-g['move'](X,w),X,(3,4))
    dual=(u*z).sum(1).mean(); residual=np.einsum('mjd,md->j',X,z)/len(u)
    true_w=[-1/eps,0,1/eps,0,0] if eps else np.zeros(5)
    attained=g['length'](u-g['move'](X,true_w)).mean()
    print('eps',eps,'true min (witness)',attained,'expected',1 if eps==0 else 0,'returned primal',primal,'raw z.u',dual,'reported gap',primal-dual,'free equality max abs',np.max(np.abs(residual[:3])))
# Non-pathological one column: CG=+1, u=-1 (80%) or 0 (20%); fixed V=-1.  All signed optima attain <= V.
# Same two groups. Deliberate diagnostic for a wrong answer if simulated point values are treated as certificates.
n=200; grp=np.arange(n)%2
u=np.zeros((n,1,2));u[:160,0,0]=-1
Z=np.zeros((n,1,7,2));Z[:,:,0,0]=1.;Z[:,:,5,0]=1.
V=np.abs(u[:,0,0]+1)
draw=np.random.default_rng(271210).multinomial(n,np.full(n,1/n),size=2000).astype(float)
a=draw[:,:160].sum(axis=1)
q=lambda x:np.quantile(x,.025)
print('fixed V exactly attainable by direct coefficient -1, expected mean=0 lower=0 and best fixed endpoint=0')
f=np.zeros(len(a)); exact=np.zeros(len(a)); sizes=[]
for s in (0,1):
    sel=(grp==s)
    m=draw[:,sel].sum(1); k=draw[:,sel&(u[:,0,0]==-1)].sum(1)
    sizes.append(float(np.min(k/m)))
    exact+=(np.minimum(k,m-k)-(m-k))/n
print('min majority per group',sizes,'exact left',q(exact),'exact right',0)
for plus in [False,True]:
    point,left,right,_=g['both'](u,Z,grp,V,draw,plus)
    print('both()',5+2*plus,'returned point',point,'left',left,'right',right,'ordered?',left<=right,'positive despite -1 attainable?',left>0)
# Bad classification can coexist with L<=R even without limiting arithmetic issues:
# fixing w=-.9999 gives the same L/R even if minimizer -1 wins all draws exactly.
print('deliberately stopped at -.9999 every time. Candidate values Q of L and R equal',q((2*a/n-1)*1e-4),'true all draws =0; require dual LB.')
# Sign certificate, 2.5th percentile and count under linear interpolation, independent exact witness.
for change in (0.,.025):
    r=8;m=3247; t=np.random.default_rng(12).binomial(m,r/m,2000)
    b=.0125+change-.001*t/m
    line=b+.1*(13.75-t)
    worst=np.minimum(b,line)
    pool=np.argsort(worst,kind='stable')[:60]
    right=min(q(b),min(q(line if t[i]>=14 else b) for i in pool))
    print('uniform improvement',change,'exact PWL 60+1 lower/upper/count >0',q(worst),right,int((worst>0).sum()),'expected sign',('positive' if change else 'negative'))
for n0 in [49,50,51]:
    a=np.r_[-np.ones(n0),np.ones(2000-n0)]
    print('nonpositive draws',n0,'linear q2.5',q(a),'npositive',2000-n0)
print('synthetic only. The original R10 fixed / retuned routine uses 40+1, no bootstrap dual direction. A counterexample targets that shortcut only.')