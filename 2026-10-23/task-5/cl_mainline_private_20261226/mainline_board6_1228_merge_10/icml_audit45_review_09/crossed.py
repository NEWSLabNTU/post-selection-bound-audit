"""R4 extension. Only synthetic targets, 2 x 8 batches to audit R4's interpretation of 'centre'. 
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
        # Shift exactly the same local sample to the pooled centre, no new donors.
        q0score,Q0=qscore(val,m0,loc-b[:,None])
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
        z=dict(T=T,H=H,K=K,gate=G,total=full,R0=trueP,R1=V(O),E0=V(N0),E1=V(N),L0=V(Q0),L1=trueQ,M0=V(M0),M1=V(M))
        rank={'R':(P,O),'E':(N0,N),'L':(Q0,Q),'M':(M0,M)}
        def geom(a,b):return l(D[val,a]-D[val,b])
        for c in 'RELM':
            z['C'+c]=z[c+'1']-z[c+'0']
        errors=[np.abs(b) for b in [trueQ-trueP+G-full]]
        for x,y in ('RE','EL','RL','ML'):
            ij=x+y
            g0,g1=z[y+'0']-z[x+'0'],z[y+'1']-z[x+'1']
            gamma=z['C'+y]-z['C'+x]
            z['law0_'+ij]=g0;z['law1_'+ij]=g1;z['gamma_'+ij]=gamma
            z['abs_'+ij]=abs(gamma)
            z['plus_'+ij]=(gamma>1.e-12).astype(float)
            z['minus_'+ij]=(gamma< -1.e-12).astype(float)
            a0,a1=rank[x];d0,d1=rank[y]
            bound=A*np.minimum(geom(a0,a1)+geom(d0,d1),geom(a0,d0)+geom(a1,d1))
            z['bound_'+ij]=bound
            z['ungated_'+ij]=gain[val,d1]-gain[val,d0]-gain[val,a1]+gain[val,a0]
            z['poolgate_'+ij]=AP*z['ungated_'+ij]
            missed=(gain[val,a1]-gain[val,a0])*(gain[val,d1]-gain[val,d0]) < -1.e-20
            z['opposite_window_'+ij]=(A & missed).astype(float)
            total=z[y+'1']-z[x+'0']
            errors.extend([abs(gamma-g1+g0),abs(z['C'+x]+g1-total),abs(g0+z['C'+y]-total),
                abs(z['C'+x]+g0+gamma-total),abs(gamma-A*z['ungated_'+ij]),np.maximum(0.,abs(gamma)-bound)])
        z['mix0']=z['E0']-z['R0']
        errors.extend([abs(z['gamma_RL']-z['gamma_RE']-z['gamma_EL']),abs(full-G-z['mix0']-z['CE']-z['law0_EL']-z['gamma_EL'])])
        z['worst']=np.max(errors,axis=0)
        assert z['worst'].max()<1e-10
        vec.append(z)
    return {k:(float(np.max(np.concatenate([z[k] for z in vec]))) if k=='worst' else float(np.mean(np.concatenate([z[k] for z in vec])))) for k in vec[0]}
prior=Path(r'cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_08\records\pilot.txt')
h='b502e379c48f01626f82d654bc434bb3faae1bdeb22df8de6454490b37641c47'
obs=sha256(prior.read_bytes()).hexdigest()
print('prior output expected',h,'observed',obs);assert h==obs
rows=prior.read_text(encoding='utf-8-sig').splitlines()
for name in ['中心随速度','偏斜随速度']:
    arr=[]
    for b in range(8):
        z=do(name,b);arr.append(z)
        print(name,'batch',b,'elapsed',round(time.perf_counter()-start,2),'worst error expected <1e-10 observed',z['worst'], 'CR CE CL RE EL RL and total',*(round(z[c],10) for c in ('CR','CE','CL','gamma_RE','gamma_EL','gamma_RL','total')),flush=True)
    for k in arr[0]:
        r=np.array([z[k] for z in arr])
        print('MEAN',name,k,'%.9f SE %.9f pos %d neg %d range [%.8f %.8f]'%(r.mean(),r.std(ddof=1)/np.sqrt(len(r)),(r>1.e-12).sum(),(r< -1.e-12).sum(),r.min(),r.max()))
    for k,w in [('T','T'),('H','H'),('K','K'),('gate','gate'),('total','total'),('CR','pure_raw'),('CE','pure_recentred'),('CM','pure_nearest'),('law1_RE','changed_shape_at_local'),('law1_RL','H_old')]:
        old=float(next(t for t in rows if t.startswith('TOY '+name+' '+w+' mean ')).split()[4])
        new=np.mean([z[k] for z in arr])
        print('prior',k,'expected',old,'observed',new,'difference expected <=5.1e-10')
        assert abs(old-new)<=5.1e-10
print('Expected 2 x 8 batches, observed 2 x 8. 20 existing means rechecked. No target data read.')