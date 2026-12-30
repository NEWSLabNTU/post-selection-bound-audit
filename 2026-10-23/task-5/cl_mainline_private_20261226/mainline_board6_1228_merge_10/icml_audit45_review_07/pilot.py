"""Re-evaluate 3x12 synthetic recipes from a supplied generator, then compare diagonal, all-pairs
and within-speed paired evaluation on these synthetic targets only. There are no forecaster records here.
Invocation: python -B -u <folder>/pilot.py (one BLAS thread)."""
import sys,runpy,time
from hashlib import sha256
from pathlib import Path
import numpy as np
import scipy
from scipy.spatial.distance import cdist
path=Path(r'cl_mainline_private_20261226\cl_dg_1227\supp04_r3_sim_20261229.py')
ref=Path(r'cl_mainline_private_20261226\cl_dg_1227\supp04_r3_check_20261229.txt')
print('python',sys.version,'numpy',np.__version__,'scipy',scipy.__version__)
for f,h in [(path,'5deb37e46a18f7e62e3e02bbd5b0f76042724666d5eb40f079b5da0082b832f1'),(ref,'e48a170112e7edf7c628d4a3a33cbdf7d48474b6897a7531f3e670e6efc7e3ab')]:
    obs=sha256(f.read_bytes()).hexdigest()
    print('input',f,'expected',h,'observed',obs);assert h==obs
source=runpy.run_path(str(path),run_name='generator_only')
world=source['world']
rpt=ref.read_text(encoding='utf-8-sig').splitlines()
print('Only original generator world() and seed/fold convention reused. Reimplement remaining scoring and fitting. 5 folds. Fixed kappa=1 in this toy. Not the proposed full-scale protocol.')
print('Reference rows',[rpt[j-1] for j in [23,29,27]])
start=time.perf_counter()
def l(d):return np.hypot(d[...,0],d[...,1]).mean(-1)
def gm(t):
    m=np.median(t,axis=1)
    for it in range(80):
        z=t-m[:,None]
        g=1/np.maximum(1.e-9,np.hypot(z[...,0],z[...,1]))
        m=m+(z*g[...,None]).sum(1)/g.sum(1)[...,None]
    return m
def risk(d,e):
    # d = [n,menu,frame,axis] minus center, e is train residuals
    n,k,F,p=d.shape
    r=np.zeros((n,k))
    for f in range(F):
        if e.ndim==3:
            r+=cdist(d[:,:,f,:].reshape(-1,2),e[:,f,:]).mean(1).reshape(n,k)
        else:
            for j in range(n):
                r[j]+=cdist(d[j,:,f,:],e[j,:,f,:]).mean(1)
    return r/F
def do(name,seed):
    n=1500
    rng=np.random.default_rng([41229201,seed])
    v,X,u,D=world(name,n,rng)
    f=rng.permutation(n)%5
    xt=u.reshape(n,-1);nframes=u.shape[1]
    gain=l(u)[:,None]-l(u[:,None]-D)
    def fit(rows,te,alpha):
        x=X[rows];r=alpha*np.identity(x.shape[1]);r[0,0]=1e-9
        h=X[te]@np.linalg.solve(x.T@x+r,x.T@xt[rows])
        return h.reshape(len(h),nframes,2)
    def recipe(K,te,alpha):
        tr=np.flatnonzero(~np.isin(f,K))
        p=fit(tr,te,alpha)
        s=np.zeros_like(u[tr])
        for g in np.unique(f[tr]):
            at=f[tr]==g
            s[at]=fit(tr[~at],tr[at],alpha)
        ids=np.argsort(abs(v[te,None]-v[tr]),axis=1,kind='stable')[:,:201]
        return tr,p,s,ids
    def qscore(te,p,e):
        d=np.concatenate([np.zeros_like(p[:,None]),D[te]],axis=1)
        r=risk(d-p[:,None],e)
        a=r[:,1:].argmin(axis=1)
        return r[:,0]-r[np.arange(len(te)),a+1],a
    vec=[]
    for a in range(5):
        val=np.flatnonzero(f==a)
        cal=np.flatnonzero(f!=a)
        best=None
        for alpha in (1.,100.):
            data=[(te,recipe([a,b],te,alpha)) for b in range(5) if b!=a for te in [np.flatnonzero(f==b)]]
            for lam in (.3,.7,1.,1.5):
                r=np.empty(n);c=np.empty(n)
                for te,(tr,p,s,ids) in data:
                    sc,a1=qscore(te,lam*p,(u[tr]-lam*s)[ids[:,::3]])
                    r[te]=sc;c[te]=gain[te,a1]
                for th in [np.inf,0.,*np.quantile(r[cal],np.arange(10)/10)]:
                    z=(c[cal]*(r[cal]>th)).mean()
                    if best is None or z>best[0]:best=z,alpha,lam,th
        _,alpha,lam,th=best
        tr,p,s,ids=recipe([a],val,alpha);p*=lam
        allE=u[tr]-lam*s;loc=allE[ids]
        b=gm(loc);b0=gm(allE[None])[0];m=p+b
        Qscore,Q=qscore(val,p,loc)
        A=(Qscore>th)
        M=l(D[val]-m[:,None]).argmin(1)
        C=risk(D[val]-m[:,None],allE-b0).argmin(1)
        P=risk(D[val]-p[:,None],allE).argmin(1)
        systematic=np.argsort(v[tr],kind='stable')[np.floor((np.arange(201)+.5)*len(tr)/201).astype(int)]
        subE=allE[systematic]; bsub=gm(subE[None])[0]
        sub=risk(D[val]-m[:,None],subE-bsub).argmin(1)
        V=lambda a:gain[val,a]*A
        T=V(C)-V(M);H=V(Q)-V(C);K=V(C)-V(P)
        cap=lambda a:l(D[val,Q]-D[val,a])*A
        dQ=D[val,Q]-m;dC=D[val,C]-m; z=u[val]-m
        paired=sum(cdist(dC[:,j],z[:,j])-cdist(dQ[:,j],z[:,j]) for j in range(nframes))/nframes
        paired*=A[:,None]
        # Product with replacement, same evaluated fold, each row has its own fixed choices, gate, center.
        pool=paired.mean(1)
        bins=(v[val]>.5)
        near=(bins[:,None]==bins[None,:])
        strat=(paired*near).sum(1)/near.sum(1)
        dcenter=A*(l(u[val]-p-b0)-l(z))
        assert np.max(abs(paired.diagonal()-H))<1.e-10 and np.max(abs(H)-cap(C))<1.e-10
        assert np.max(abs(T+H-V(Q)+V(M)))<1.e-10 and np.max(abs(K+H-V(Q)+V(P)))<1.e-10
        vec.append(np.array([T,H,K,T+H,H+K,dcenter,pool,H-pool,strat-pool,H-strat,cap(C),cap(sub),A*(Q!=C),A*(Q!=sub),abs(H)>cap(sub)+1.e-10,A]).T)
    return np.vstack(vec).mean(0)
names=['同律帧不齐','帧不齐随速度','偏斜随速度']
cols='T H K Z H+K center_direct H_mix H-minus-mix same_speed_minus_mix H-minus-same_speed capfull cap201 changed_full changed201 frac_over_cap201 act'.split()
for n,j in zip(names,[23,29,27]):
    arr=[]
    for b in range(12):
        vals=do(n,b)
        arr.append(vals)
        print(n,'batch',b,'s',round(time.perf_counter()-start,1),'T H K',*(round(x,7) for x in vals[:3]),'H-minus-mix',round(vals[7],7),flush=True)
    arr=np.array(arr)
    fields=rpt[j-1].split('|')
    expected=[float(next(y for y in fields if y.strip().startswith(k+' ')).split()[1]) for k in ['打分','形状','中心','Z','形状201','换人上限']]
    for col,e in zip([0,1,2,3,11],expected[:4]+expected[5:]):
        avg=arr[:,col].mean()
        print(n,'ref line',j,cols[col], 'observed',avg,'expected rounded',e,'agreement',abs(avg-e)<=.00005001)
    for k,col in enumerate(cols):
        z=arr[:,k]
        print('TOY',n,col,'mean %.8f between-batch-MCSE %.8f positive %d/%d'%(z.mean(),z.std(ddof=1)/len(z)**.5,(z>1.e-12).sum(),len(z)))
print('Complete. 36 pilot batches. No data access beyond generator source and reference text.')