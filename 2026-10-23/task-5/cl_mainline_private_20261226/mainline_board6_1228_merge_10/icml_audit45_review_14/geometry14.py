"""Geometric example, synthetic only. Run from T5 with python -IB -X utf8 <this-file>.
Freeze the six distinct forecast pairs and original scene draws. Consider a separate
conditional evaluation law, not a re-fit and not a claim about a WOMD population."""
import itertools,hashlib,sys
import numpy as np
from pathlib import Path
pins={
 "16": [
  "cl_supp04_paired_futures_20261229\\fixtures.py",
  "67f831191d5a04c4b8f47fd7d41eb616fab10cdafbfcb4e63760beaf8ac8b53e"
 ],
 "28": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\skew_selection.py",
  "57efc59e984e506af411b642e2fc5678a2c6b57ed9994044fc18e2168d41809f"
 ],
 "37": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261006.npz",
  "b2029eae1d64b227f22aaba687c7da5db0d3a549931ea0bd88dbb5d66f8fcbf6"
 ],
 "38": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261007.npz",
  "47667af32b1093bb878aa3396759193260021d3ffa30c55422e0050aac015e46"
 ],
 "39": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261008.npz",
  "2d7ee5ef23ddfd0ae2d918d3549768247165b8a4c31ddc59e77ea9f1598b8543"
 ],
 "40": [
  "cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\paired.npz",
  "05c83c97fde54102104dd381b26e9f579331fade9f8c1d00d370657098582baa"
 ]
}
def check(name,x,y):
    print(name,'observed',x,'expected',y)
    if x!=y:raise ValueError(name)
def close(name,x,y):
    z=np.max(np.abs(np.array(x)-np.array(y)))
    print(name,'observed max error',z,'expected <=1e-8 mm')
    if not z<=1.e-8:raise ValueError(name)
def file(i):return Path(pins[str(i)][0])
def loss(x):return np.hypot(x[...,0],x[...,1]).mean(-1)*1000.
print('Python',sys.version,'numpy',np.__version__)
for i,(f,sha) in pins.items():
    check('input '+f,hashlib.sha256(Path(f).read_bytes()).hexdigest(),sha)
n=460
x=np.zeros((3,n)); bound=np.zeros_like(x)
pairs=[]
for h in range(3):
    with np.load(file(37+h),allow_pickle=False) as z:
        seed=int(z['seed'])
        check('seed',seed,20261006+h)
        m=z['eligible'].astype(bool)
        check('eligible mask',np.flatnonzero(~m).tolist(),list(range(13,460,37)))
        q,s,r,p=z['ordinals'].T
        a=z['gates'][:,0].astype(bool)
        x[h]=z['reference'][:,2]
    # Reconstruct only the two selected offsets for the fixed synthetic menus.
    rng=np.random.default_rng(seed)
    X=rng.standard_normal((n,36))
    Y0=rng.normal(0,.6,(n,30,2))
    v=X[:,0,None,None]*np.linspace(.25,1.,30)[None,:,None]
    signal=np.concatenate((.06*v,.02*v),axis=2)
    alt=signal+rng.normal(0,.025,(n,30,2))
    rng.normal(0,.009,(n,30,2));rng.random((n,1,1))
    for i in np.flatnonzero(m):
        arr=rng.normal(0,.09,(8+i%9,30,2))[3:]
        arr[0]=alt[i];arr[1]=signal[i];arr[-1]=alt[i]
        rng.normal(0,.04,(6,30,2))
        # A common calibration shift cancels. Translate both trajectories and both possible futures together.
        old=Y0[i]+float(a[i])*arr[r[i]]
        new=Y0[i]+float(a[i])*arr[q[i]]
        bound[h,i]=loss(new-old)
        if bound[h,i]>0:pairs.append((int(i),old,new))
check('number of pairs and distinct keys',(len(pairs),len(set(i for i,_,_ in pairs))),(6,6))
check('geometry dominates original signed benefit',np.all(abs(x)<=bound+1e-8),True)
M=m.sum()
b=bound.mean(0)
u=x.mean(0)
print('fixed choices, no refit: eligible count, mean and distance envelope',M,u.sum()/M,b.sum()/M)
print('elig. absolute envelope for individual changes, mm per eligible scene',np.sort(b[b>0])[::-1]/M)
for k in range(1,7):
    head=np.sort(b)[::-1][:k].sum()/M
    best=np.sort(u)[::-1][:k].sum()/M
    print('any',k,'keys | upper on their joint net per eligible scene',head,'| lower on remainder',u.sum()/M-head,'| actual worst-case remainder',u.sum()/M-best)
# Exactly one seed differs on each active scene. An interpolated 30-frame future is shared across seeds.
# At t=.55, gain is +.1 times distance. At t=.25 it is -.5 times distance.
keys=np.array([i for i,_,_ in pairs])
def delta(t):
    out=[]
    for _,old,new in pairs:
        y=old+t*(new-old)
        out.append((loss(y-old)-loss(y-new))/3.)
    return np.array(out)
plus=delta(.55); minus=delta(.25)
close('six synthetic favorable futures',plus,.1*b[keys])
close('six synthetic unfavorable futures',minus,-.5*b[keys])
close('all six true conditional means',5/6*plus+1/6*minus,0.)
with np.load(file(40),allow_pickle=False) as z:
    ids=z['draws']; den=z['denom'][1:]
check('draws',ids.shape,(2000,460))
check('share the exact fixed denominator',np.array_equal(m[ids].sum(1),den),True)
muls=np.stack([(ids==i).sum(axis=1) for i in keys],axis=1)
print('EXACT 64 states; interpretation conditional on six frozen pairs; no training or sampling')
total=prob=exp=0.;wins=0
for v in itertools.product((0,1),repeat=6):
    gain=np.where(v,plus,minus)
    w=5**sum(v)/6**6
    r=muls@gain/den
    lo,hi=np.quantile(r,[.025,.975])
    prob+=w*(lo>0); wins+=int(lo>0); total+=w;exp+=w*gain.sum()/M
    if sum(v)==6:
        print('all 6 favorable, point, 2.5,97.5, positive and zero draws, exact probability',gain.sum()/M,lo,hi,(r>0).sum(),(r==0).sum(),w)
        check('positive 2.5 percentile when every one of six gains',lo>0,True)
close('total probability',total,1.)
close('conditional target (mm)',exp,0.)
print('states with positive 2.5th percentile',wins,'of 64, probability',prob,'guaranteed subset probability',5**6/6**6)
print('Observation unit is a fixed key. All computations synthetic, no population calibration claim.')
