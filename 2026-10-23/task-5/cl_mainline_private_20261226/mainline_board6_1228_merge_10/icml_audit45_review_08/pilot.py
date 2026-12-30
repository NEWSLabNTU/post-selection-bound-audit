"""Only synthetic targets, 2 x 8 batches to audit R4's interpretation of 'centre'. 
Reuse world() and RNG of r4. Extend our r3 independent implementation, re-implement fold predictions,
ranks, thresholds, geometric medians, approximate score matching and all comparisons.
The pilots do NOT implement the full production grid or the full solve acceptance rule."""
import sys,runpy,time
from hashlib import sha256
from pathlib import Path
import numpy as np
import scipy
from scipy.spatial.distance import cdist
path=Path(r'cl_mainline_private_20261226\cl_dg_1227\supp04_r4_sim_20261229.py')
ref=Path(r'cl_mainline_private_20261226\cl_dg_1227\supp04_r4_check_20261229.txt')
print('python',sys.version,'numpy',np.__version__,'scipy',scipy.__version__)
for f,h in [(path,'4d8cce658b4d5db4a4eba56de104453c451d43626cac0180aa3793aaa915d8fd'),(ref,'7a8650830ea62cdbb5a057787f53d4138f6cacdead8728beaa1ecea5dcdcfb84')]:
    obs=sha256(f.read_bytes()).hexdigest()
    print('input',f,'expected',h,'observed',obs);assert h==obs
source=runpy.run_path(str(path),run_name='generator_only')
world=source['world']
rpt=ref.read_text(encoding='utf-8-sig').splitlines()
print('Only original generator world() and seed/fold convention reused. Reimplement remaining scoring and fitting. 5 folds. Fixed kappa=1 in this toy. Not the proposed full-scale protocol.')
print('Reference rows',[rpt[j-1] for j in [19,17]])
start=time.perf_counter()
def l(d):return np.hypot(d[...,0],d[...,1]).mean(-1)
def gm(t,iters=80):
    m=np.median(t,axis=1)
    x,y=np.ascontiguousarray(t[...,0].transpose(0,2,1)),np.ascontiguousarray(t[...,1].transpose(0,2,1))
    a,b=m[...,0],m[...,1]
    for it in range(iters):
        w=(x-a[...,None])**2
        w+=(y-b[...,None])**2
        np.maximum(w,1.e-18,out=w)
        np.sqrt(w,out=w)
        np.reciprocal(w,out=w)
        den=w.sum(-1)
        a=np.einsum('nfj,nfj->nf',w,x)/den
        b=np.einsum('nfj,nfj->nf',w,y)/den
    return np.stack((a,b),-1)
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
        # local donor subtraction, as implemented in R4 pilot. Include the donor itself.
        # order by speed, use contiguity of 201 nearest in one dimension; continuous draws.
        order=np.argsort(v[tr]);s0=v[tr][order]
        left=np.searchsorted((s0[201:]+s0[:-201])/2.,s0)
        uni,back=np.unique(left,return_inverse=True)
        loc_donor=np.empty_like(allE)
        ct=gm(allE[order][uni[:,None]+np.arange(201)],40)
        loc_donor[order]=ct[back.ravel()]
        cen=allE-loc_donor
        cen-=gm(cen[None])[0]
        m0=p+b0
        Qscore,Q=qscore(val,p,loc)
        A=(Qscore>th)
        M=l(D[val]-m[:,None]).argmin(1)
        M0=l(D[val]-m0[:,None]).argmin(1)
        O=risk(D[val]-m[:,None],allE-b0).argmin(1)
        N=risk(D[val]-m[:,None],cen).argmin(1)
        N0=risk(D[val]-m0[:,None],cen).argmin(1)
        risk_pool=risk(np.concatenate((np.zeros_like(p[:,None]),D[val]),axis=1)-p[:,None],allE)
        P=risk_pool[:,1:].argmin(1)
        AP=(risk_pool[:,0]-risk_pool[np.arange(len(val)),1+P])>th
        V=lambda action:gain[val,action]*A
        trueQ=V(Q); trueP=V(P)
        T=V(N)-V(M); H=trueQ-V(N); K=V(N)-trueP; G=(A.astype(int)-AP)*gain[val,P]
        full=trueQ-AP*gain[val,P]
        point=V(M)-V(M0)
        pool=V(P)-V(M0)
        pure_raw=V(O)-V(P)
        pure_norm=V(N)-V(N0)
        delta=V(N)-V(O)
        cap=l(D[val,Q]*A[:,None,None]-D[val,P]*AP[:,None,None])
        assert max(np.max(abs(b)) for b in [T+H-trueQ+V(M),H+K+G-full,K-pure_raw-delta,K-T-point+pool])<1e-10
        assert np.max(abs(full)-cap)<1e-10
        vec.append(np.array([T,H,K,G,full,trueQ-V(O),V(O)-V(M),pure_raw,pure_norm,delta,point,pool,T+H-pool, A,A*(O!=N),AP,A*(N!=N0),A*(M!=M0)]).T)
    return np.vstack(vec).mean(0)
cols='T H K gate total H_old T_old pure_raw pure_recentred changed_shape_at_local pure_nearest pool_score differential_score A change_NO AP change_NN0 change_MM0'.split()
fields=['打分','形状','中心','出手差','各自出手后的差','旧形状','旧打分','旧中心']
for name,j in [('中心随速度',19),('偏斜随速度',17)]:
    arr=[]
    for b in range(8):
        vals=do(name,b)
        arr.append(vals)
        print(name,'batch',b,'sec',round(time.perf_counter()-start,1),'T H K gate total and path estimates',*(round(x,7) for x in vals[:13]),flush=True)
    arr=np.array(arr)
    for col in range(len(cols)):
        z=arr[:,col]
        print('TOY',name,cols[col],'mean %.9f MCSE %.8f positive %d/%d'%(z.mean(),z.std(ddof=1)/len(z)**.5,(z>1.e-12).sum(),len(z)),end=' ')
        if col<len(fields):
            match=next(y for y in rpt[j-1].split('|') if y.strip().startswith(fields[col]+' '))
            exp=float(match.split()[1])
            print('ref expected rounded',exp,'agreement',abs(z.mean()-exp)<=.00005001)
        else: print('path sensitivity only')
print('Expected 16 generator batches and zero identity or bound failures. Observed 16 and zero.')
