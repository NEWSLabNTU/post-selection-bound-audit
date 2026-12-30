"""Discussion only. Run python -IB -X utf8 <this-file> from T5.
29P fixed synthetic skew fixture, question 1 only. No label reads or refits.
Use original paired draws and fixed point estimates. Stress examples never change a paper call.
"""
from pathlib import Path
import hashlib, sys, math
import numpy as np
files={
 "17": [
  "cl_supp04_paired_futures_20261229\\paired_b3.py",
  "da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c"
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
def check(label,x,y):
    print(label, 'observed',x,'expected',y)
    if x!=y: raise ValueError(label)
def close(label,x,y,tol=1.e-8):
    err=np.max(abs(np.asarray(x)-np.asarray(y)))
    print(label,'observed max error',err,'expected <=',tol)
    if not err<=tol: raise ValueError(label)
def source(i):return Path(files[str(i)][0])
print('SYNTHETIC 29P fixed choices. Python',sys.version,'numpy',np.__version__)
for i,(f,expected) in files.items():
    check(i+' '+f,hashlib.sha256(Path(f).read_bytes()).hexdigest(),expected)
ys=[]; act=[]; masks=[]; fs=[]
for j in range(3):
    with np.load(source(37+j),allow_pickle=False) as z:
        seed=int(z['seed'])
        check('original seed',seed,20261006+j)
        check('target column',str(z['cols'][2]),'question1')
        m=z['eligible'].astype(bool)
        masks.append(m); fs.append(z['fold'])
        q,shared,near,pool=z['ordinals'].T
        gate=z['gates'][:,0].astype(bool)
        ix=m & gate & (q!=near)
        act.append(ix)
        v=z['actual'][:,2].copy()
        close('independent loss comparison',v,z['reference'][:,2])
        close('gate and support zero',v[~ix],0.)
        # Equality of the actual selected indices plus common gate certifies zero. Do not define actions from gain.
        # Compare unmodified signed summaries separately. For support use the stored independent
        # direct loss difference with exact zeros on identical actions. Same 1e-8 acceptance above.
        v=z['reference'][:,2].copy()
        close('direct zero when action and gate identical',v[~ix],0.,0.)
        ys.append(v)
        print('seed',seed,'different actions and distinct positive/negative',ix.sum(),(v>0).sum(),(v<0).sum(),'mean mm eligible',v.sum()/m.sum())
check('masks align',all(np.array_equal(m,masks[0]) for m in masks),True)
check('fold align',all(np.array_equal(f,fs[0]) for f in fs),True)
v=np.vstack(ys); act=np.vstack(act); x=v.mean(axis=0); f=fs[0]
N=len(m); M=int(m.sum())
check('total and eligible scenes',(N,M),(460,447))
check('different synthetic keys and changed rows',(act.any(axis=0).sum(),act.sum()),(6,6))
check('positive negative scene counts',((x>0).sum(),(x<0).sum()),(5,1))
check('positive negative support agrees with actions on this fixture only', np.array_equal(x!=0,act.any(axis=0)),True)
with np.load(source(40),allow_pickle=False) as z:
    ids=z['draws']; denom=z['denom']; obs=z['eligible'][:,2]
check('dimensions',ids.shape,(2000,460))
close('PCG64 indices 20261115',ids,np.random.Generator(np.random.PCG64(20261115)).integers(0,460,(2000,460)),0.)
B=len(ids)
d=m[ids].sum(axis=1)
close('eligible denominator',np.r_[M,d],denom,0.)
count=np.array([np.bincount(row,minlength=N) for row in ids])
def signs(a):return int(sum(a>0)),int(sum(a<0)),int(sum(a==0))
def draws(y):return y[ids].sum(axis=1)/d
def stats(a):
    return ('95%% [%.10f, %.10f] count +/-/0 %s' % (*np.quantile(a,(.025,.975)),str(signs(a))))
r=draws(x)
close('all draws vs independent integer multiplicities',r,(count@x)/d)
close('signed point and 2000 stored draws',np.r_[x.sum()/M,r],obs)
check('signed counts',signs(r),(1987,9,4))
print('unrounded original point and percentiles',obs[0],np.quantile(obs[1:],[.025,.975]))
print('unrounded original draw counts strictly +/-/0 (arithmetic noise included)',signs(obs[1:]))
check('original counts using inherited arithmetic tolerance for counts only',signs(np.where(abs(obs[1:])>1.e-8,obs[1:],0.)),(1987,9,4))
print('--- Observed synthetic fixture. Three seeds averaged inside key ---')
active=act.any(axis=0); pos=x>0; neg=x<0
p=x[pos].sum(); t=x.sum(); j=np.argsort(-x)[:pos.sum()]
print('eligible population: action coverage %.9f%%, win %.9f%%, lose %.9f%%' % (100*active.sum()/M,100*pos.sum()/M,100*neg.sum()/M))
print('mean on keys with a disagreement mm',x[active].mean(),'gross positive mm per eligible scene',p/M,'gross harm',-x[neg].sum()/M)
close('coverage times changed-key mean',active.sum()/M*x[active].mean(),t/M,1.e-13)
print('unconditional eligible mm',t/M,stats(r))
print('largest share of positive and net %',100*x[j[0]]/p,100*x[j[0]]/t)
print('by key, contributions to the overall eligible mean mm, seed with change, fold')
for i in list(j)+list(np.nonzero(neg)[0]):
    print('   ',x[i]/M,'seed',6+int(np.argmax(act[:,i])),'fold',int(f[i]))
for k in range(5):
    b=m&(f==k)
    print('fold',k,'eligible',b.sum(),'changes',sum(b&active),'net contribution to overall mm',x[b].sum()/M,'leave out validation fold mean, NO REFIT',x[~b].sum()/(M-b.sum()))
for k in range(3):
    print('omitting seed',k+6,'mean mm',np.delete(v,k,axis=0).mean(axis=0).sum()/M)
npos=pos[ids].sum(1)
print('draws omitting every winning scene / draws containing a winner but nonpositive',sum(npos==0),sum((npos>0)&(r<=0)))
print('draws missing all 6',int(sum(active[ids].sum(1)==0)))
for k in [1,4,5,6]:
    print('occupancy: k',k,'P(absent all)',(1-k/N)**N,'P(any)',1-(1-k/N)**N,'expected omissions out of 2000',B*(1-k/N)**N)
print('--- Stress test only. Keep original denominator, neutralize the same top k scenes on every occurrence. NOT a new CI/test ---')
for k in range(len(j)+1):
    y=x.copy(); y[j[:k]]=0.
    z=draws(y)
    close('neutralization algebra k='+str(k),z,r-(count[:,j[:k]]@x[j[:k]])/d)
    # For positive mean this removes the maximum possible sum from k distinct observed scenes.
    print('k',k,'gross positive removed %',100*(t-y.sum())/p,'fixed-denominator mean mm',y.sum()/M,stats(z),'point if also removing from denominator',y.sum()/(M-k))
    if k==1:
        hit=count[:,j[0]]>0
        print('original resamples that miss the single largest',sum(~hit),'signs',signs(r[~hit]),'mean',r[~hit].mean())
print('--- Fixed sign counterfactual. Alternative scene gains only, not a trajectory re-fit ---')
# Shrink all but the largest scene to a thousandth, keeping total net and all six signs.
eps=.001
a=x*eps
a[j[0]]+=(1-eps)*t
close('equal net point',a.sum(),t,1e-12)
print('artificial share of gross positive %',100*a.max()/a[a>0].sum(),'mean',a.sum()/M,stats(draws(a)))
print('number of draw signs differing from 29P',sum(np.sign(draws(a))!=np.sign(r)))
print('maximum original share, then mean excluding its contribution',a[j[0]]/a.sum(),(a.sum()-a.max())/M)
print('--- Population counterexample, exact probabilities, independent units, no simulation ---')
# N iid scenes, all eligible. Delta +1 with prob 5/N, -5 with prob 1/N, 0 otherwise.
# True mean zero. If no losses and >=4 wins, ideal lower 0.025 percentile is strictly positive.
# Conditional on this data at least Pr(Bin(B,(1-4/N)^N) <= 49) of PCG-like ideal independent lists have <=49 zeros.
# This is a finite analytically constructed null, not a calibration estimate for 29P or a real data distribution.
for n in (460,5858):
    check('population mean numerator',5*1-1*5,0)
    event=(1-1/n)**n-sum(math.comb(n,k)*(5/n)**k*(1-6/n)**(n-k) for k in range(4))
    co=(1-1/n)**n*(1-sum(math.comb(n,k)*(5/(n-1))**k*(1-5/(n-1))**(n-k) for k in range(4)))
    close('via conditional binomial',event,co,1e-11)
    p0=(1-4/n)**n
    prob=sum(math.comb(B,k)*p0**k*(1-p0)**(B-k) for k in range(50))
    print(n,'P(no losing scene, >=4 winners)',event,'P0 upper',p0,'Pr(<=49 zeros) lower',prob,'unconditional lower under 2000 fresh iid draws',event*prob)
print('No new fits, tests for decision, real labels, resampling seeds, or changes to registered inputs.')