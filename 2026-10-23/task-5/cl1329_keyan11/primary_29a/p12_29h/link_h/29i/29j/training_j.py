"""Supplement 02: in-memory adapter. Accept the single teacher/student packet;
never look up a ledger or produce a replacement target or student.
"""
from fractions import Fraction as Q
from types import SimpleNamespace as NS
import numpy as np
import weights_i as original
import plane_29d as plane

require=plane.require
ARMS=(('B',(),None),('V',('S',),'B'),('W',('D',),'B'),('J',('q',),'B'),('joint',('q','S'),'J'))

def groups(speed,parts):
    require(parts in (2,3) and speed.ndim==1 and speed.dtype.kind in 'iu' and
            ((0<=speed)&(speed<10)).all(),'strata')
    return np.searchsorted((3,) if parts==2 else (3,7),speed,side='right')

def split(cg,n6,s,d,q):
    x=cg.copy();x[:,:,1]=0.
    y=cg.copy();y[:,:,0]=0.
    return dict(x=x,y=y,n=n6,S=s,D=d,q=q)

def certify(u,columns,speed,train,weights,parts):
    """All weights and columns in original coordinates. Never refit or round.
    Return a compact witness summary. A failed or unavailable bound cannot pass.
    """
    g=groups(speed,parts)
    require(train.shape==speed.shape==(len(u),) and train.dtype==np.bool_ and train.any(),'train')
    require(set(weights)=={a[0] for a in ARMS},'five')
    proofs={}
    for arm,extra,_ in ARMS:
        names=('x','y','n')+extra
        w=weights[arm]
        require(w.shape==(parts,len(names)) and w.dtype==np.float64 and
                np.isfinite(w).all() and (w>=0).all(),'coefficients')
        upper=lower=Q(0)
        info=[]
        for j in range(parts):
            mask=train & (g==j)
            n=int(mask.sum())
            if not n:
                info.append((0,'empty',None,None))
                continue
            b=plane.block(u[mask],tuple((k,False,columns[k][mask]) for k in names),(1,)*n)
            cert=plane.certify(b,tuple(Q(float(x)) for x in w[j]))
            upper+=n*cert.point_hi
            lower+=n*cert.lower
            info.append((n,cert.path,cert.point_hi,cert.lower))
        count=int(train.sum())
        gap=(upper-lower)/count
        proofs[arm]=NS(upper=upper/count,lower=lower/count,gap=gap,within=gap<=plane.LIMIT,
                       blocks=tuple(info))
    return proofs

def sensitivity(u,cols,g,train):
    """Only change the partition. Preserve joint inheritance across all train windows."""
    weights={};out={}
    for name,extra,parent in ARMS:
        X=np.stack([cols[k] for k in ('x','y','n')+extra],axis=-1)
        start=np.zeros((3,X.shape[-1]))
        if parent:start[:,:-1]=weights[parent]
        z=start.copy()
        for k in range(3):
            mask=train & (g==k)
            z[k]=original.solve(u[mask],X[mask],start[k])
        require(np.isfinite(z).all() and (z>=0).all(),'coefficients')
        trial=original.predict(X,z,g)
        if parent:
            gain=(original.error(u[train],out[parent][train])-original.error(u[train],trial[train])).mean()
            if gain<=original.INHERIT:
                z=start
                trial=out[parent].copy()
        weights[name]=z
        out[name]=trial
    return weights,out

def bind(u,cg,n6,s,donor,q,speed,train):
    require(train.dtype==np.bool_ and train.shape==speed.shape==(len(u),) and train.any(),'train')
    for x in (u,cg,n6,s,donor,q):
        require(x.shape==(len(u),30,2) and x.dtype==np.float64 and np.isfinite(x).all(),'mm')
    g=groups(speed,3)
    base,pred=original.fit(u,cg,n6,s,donor,q,speed,train)
    cols=split(cg,n6,s,donor,q)
    fine,alt=sensitivity(u,cols,g,train)
    audit={k:certify(u,cols,speed,train,w,k) for k,w in ((2,base),(3,fine))}
    require(pred['F'].tobytes()==(pred['direct']+pred['alpha'][:,None,None]*q).tobytes(),'F')
    return NS(weights=base,pred=pred,fine=fine,alt=alt,student=q,audit=audit,
              unresolved=tuple((k,arm) for k in audit for arm,p in audit[k].items() if not p.within))
