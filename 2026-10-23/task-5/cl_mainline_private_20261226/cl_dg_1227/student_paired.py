"""The paired on/off control proposed in STUDENT_RECOVERY_REVIEW_20261228.md: open and closed windows matched one to one on every other input, base does not move, target = the swap's own move, no noise. Made-up data only.
Switch: one prior feature, either two-valued (-1, 1) or continuous and cut at zero (then a pair is z and its mirror in that one feature). Move when open: the same for all, or scaled by a wide spread that the inputs do not show, or a linear mix of the inputs.
Share recovered = 1 - left / the swap's gain, one refitted weight, mean length, five folds, pairs kept in one fold. Student: cosines with the inputs beside them (dense), or cosines alone; width and penalty by a held-out training fold.
Last part: student_bar_check.py's worlds, a student that is one constant."""
import student_bar_check as s
from student_bar_check import *
m0=s.maps
def paired(job):
    sw,mv,K,i=job; r=np.random.default_rng([i,17]); h=n//2; z=r.normal(size=(h,DIM)); z=np.r_[z,z]; c=np.abs(r.normal(size=h)) if sw=='continuous' else np.ones(h); z[:,0]=np.r_[c,-c]; on=z[:,0]>0; B=np.random.default_rng(7).normal(size=DIM); B[0]=0; B/=np.sqrt((B**2).sum())
    m={'same':np.ones(2*h),'spread':np.tile(np.exp(r.normal(0,.9,h)),2),'linear':z@B}[mv]; t=m*on; k=r.integers(0,5,h); fo=np.r_[k,k]; s.n=2*h; out=[]
    for kind,D in K:
        PH=m0('dense',D,z,np.random.default_rng([i,D])); PH=[p[:,DIM:] for p in PH] if kind=='cos' else PH; T=np.zeros((5,2*h))
        for a in range(5):
            for b in range(5): tr=np.flatnonzero((fo!=a)&(fo!=b)); te=np.flatnonzero(fo==b); T[a,te]=s.learn(PH,t[:,None],tr,fo,te)[:,0]
        left=0.
        for a in range(5):
            ix=fo!=a; q=t[ix]/np.where(np.abs(T[a,ix])<1e-12,1e-12,T[a,ix]); w=np.abs(T[a,ix]); o=np.argsort(q); cw=np.cumsum(w[o]); wt=max(q[o][np.searchsorted(cw,cw[-1]/2)],0.); left+=np.abs(t[fo==a]-wt*T[a,fo==a]).sum()
        out.append(1-left/np.abs(t).sum())
    return out
def blind(job):
    name,i=job; r=np.random.default_rng([i,91]); keep=s.learn; s.learn=lambda PH,y,tr,fo,te,als=0: np.tile(y[tr].mean(0),(len(te),1)); o=s.one((name,i,[('dense',4)])); s.learn=keep; return o[0]
if __name__=='__main__':
    K=[('cos',24),('dense',400),('dense',1200)]
    with Pool(3) as pool:
        for sw in ('two-valued','continuous'):
            for mv in ('same','spread','linear'):
                o=np.array(pool.map(paired,[(sw,mv,K,i) for i in range(6)],1)); print('paired, %s switch, move %s: recovered '%(sw,mv)+'; '.join('%s %d %.0f%% (%.0f to %.0f)'%(a,D,100*o[:,j].mean(),100*o[:,j].min(),100*o[:,j].max()) for j,(a,D) in enumerate(K)),flush=True)
        for name in ('step','step x linear','product'):
            x=np.array(pool.map(blind,[(name,i) for i in range(20)],1),float); print('noisy world %s: a student that is one constant recovers %.0f%% of the gain, 20 batches'%(name,100*x[:,1].sum()/x[:,0].sum()),flush=True)
    print('done')
