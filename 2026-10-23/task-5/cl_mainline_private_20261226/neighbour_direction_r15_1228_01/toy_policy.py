"""Only the toy experiment of prior_share.py, its 5 outer student fits; no scoring pipeline or research data. Single CPU thread."""
import sys, numpy as np, time
from pathlib import Path
from hashlib import sha256
from importlib import util
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\prior_share.py')
for f,h in [(p,'8aeea4cbc2e547be0352558ef03d806376a212edbcb1ce05a09b130c5cadb866'),(p.with_name('menu_worlds.py'),'79160a0b0346d3e4376ed6dedcd704b9588fa21dd7cd615c15093601f7a56c46')]:
    obs=sha256(f.read_bytes()).hexdigest()
    print(f.name,"observed",obs,"expected",h)
    assert obs==h
spec=util.spec_from_file_location('synthetic_reviewer_world',p)
toy=util.module_from_spec(spec);spec.loader.exec_module(toy)
print('local synthetic code',sys.version,'np',np.__version__,'1000+i for own .3, student learner seed i. no deployment conclusions',flush=True)
def val(v):
    return np.linalg.norm(v,axis=-1).mean(-1)
def rms(v):
    return np.sqrt(np.mean(np.sum(v*v,axis=-1)))
out=[]
print('i, Gamma, H, sqrtQ, signed rho, rho+^2, mean length of residual averaged in each fold, plug-in within-fold threshold, C/H fixed arbitrary pairs, C/H X-near pairs, total seconds')
t=time.monotonic()
for i in range(20):
    w=toy.world(1000+i,own=.3)
    z,u,S,fo,rr=w["z"],w["u"],w["s"],w["fold"],w["rr"][:,None,None]
    student=toy.learner(z,i)
    f=np.zeros_like(S)
    for a in range(5):
        tr=np.flatnonzero(fo!=a); te=np.flatnonzero(fo==a)
        f[te]=student((S/rr).reshape(len(z),-1),tr,fo[tr],te)[0].reshape(-1,*S.shape[1:])*rr[te]
    R=S-f; H=val(R).mean(); sd=rms(R)
    delta=val(u-f)-val(u-S)
    assert np.all(delta<=val(R)+1e-9)
    gam=delta.mean()
    B0=np.zeros_like(R)
    C=np.zeros(2)
    for a in range(5):
        idx=np.flatnonzero(fo==a)
        B0[idx]=R[idx].mean(axis=0)
        # Toy prior only: 60 seed coordinates plus standardized log scale, fitted within fixed fold as matching design.
        zv=np.column_stack([z[idx],(np.log(rr[idx,0,0]/170))/.9])
        q=(zv*zv).sum(1)
        d=q[:,None]+q[None,:]-2*zv@zv.T
        for order in range(2):
            avail=np.ones(len(idx),bool)
            for j in range(len(idx)):
                if not avail[j]:continue
                avail[j]=False
                if not avail.any(): C[order]+=val(R[idx[j]]);break
                k=np.argmin(np.where(avail,d[j],np.inf)) if order else np.argmax(avail)
                avail[k]=False
                C[order]+=val(R[idx[j]]+R[idx[k]])
    C=C/len(R)/H
    c0=val(B0).mean(); row=[gam,H,sd,gam/sd,max(gam/sd,0)**2,c0,max(gam-c0,0)/rms(R-B0),*C]
    out.append(row)
    print(i,' '.join(f'{v:.7f}' for v in row),round(time.monotonic()-t,1),flush=True)
    if i==3:
        print('first 4 comparison observed mean gap,H',np.mean(out,0)[:2],'published (.3, 4)',3.06,28.7,flush=True)
a=np.array(out)
print('means',a.mean(0),'expected approximately Gamma 3.63 H 29.5 positive rho squared .0041 according to prior_share.txt; signed rho and within-group threshold newly computed.')
print('observed root mean square of positive rho',np.sqrt(a[:,4].mean()),'observed mean signed rho',a[:,3].mean())
print('directions ideal comparison before unknown smoothness and sampling penalties, how often Gamma > C_near, Gamma > C_simple',int(sum(a[:,0]>a[:,8]*a[:,1])),int(sum(a[:,0]>a[:,7]*a[:,1])),'of',len(a))
print('RESULT: PASS')