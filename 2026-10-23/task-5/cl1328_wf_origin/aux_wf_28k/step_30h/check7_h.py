"""Unchanged ordinary #7 definitions only. No old private data readers."""
from math import fsum
from types import SimpleNamespace as NS
import numpy as np
def menu(slots,outs):
    need(len(slots)==32 and slots[0] is not None)
    ids=[k for k in slots if k is not None];m=len(ids)-1
    need(list(slots)==ids+[None]*(31-m) and (m==31 or not outs))
    need(all(isinstance(k,str) and k for k in ids+list(outs)) and len(set(ids+list(outs)))==len(ids)+len(outs))
    # (type, outgoing slot, incoming index, outgoing object, incoming object)
    return [(0,-1,-1,None,None)]+[(1,i,-1,ids[i],None) for i in range(1,m+1)]+[
        (2,i,j,ids[i],k) for i in range(1,m+1) for j,k in enumerate(outs)]
def check(x):
    if not x:raise ValueError('incomplete or inconsistent independent evidence')
def compare_indices(rows,n):
    check(rows.shape==(20000,n))
    rng=np.random.Generator(np.random.PCG64(20261115))
    # Keep one stream. Never reseed at the 2,000-row boundary.
    for begin,end in ((0,2000),(2000,20000)):
        for start in range(begin,end,100):
            check(np.array_equal(rows[start:start+100],rng.integers(0,n,size=(100,n))))
def need(x):
    if not x:raise ValueError("hold pair")
def ordinary(m,target,donor,idx,eps):
    # Caller binds two distinct passing seeds, same support and independent worker receipts.
    need(target.seed!=donor.seed and all(x.seed in m.three.SEEDS and x.passed is True for x in (target,donor)))
    need(target.ids==donor.ids and len(target.ids)==len(set(target.ids))==len(target.rows)==len(donor.rows))
    n=len(target.ids)
    m.core.independent.compare_indices(idx,n)
    def winner(row,kind):
        sid,slots,outs,k,J=row
        need(list(k)==m.core.native.menu(slots,outs))
        need(len(k)==len(J) and np.isfinite(J).all() and min(J)>=0)
        if not outs:return 0
        candidates=(i for i,x in enumerate(k) if x[0]==kind)
        j=min(candidates,key=lambda i:(-(J[0]-J[i]),k[i][1],(k[i][4] or '').encode()),default=0)
        return j if J[0]-J[j]>0 else 0
    rows=[]
    for sid,a,b in zip(target.ids,target.rows,donor.rows):
        need(a[:4]==b[:4] and a[0]==sid)
        J=a[-1]
        r=[]
        for kind in (2,1):
            j=winner(a,kind)
            k=winner(b,kind)
            r.extend([J[0]-J[j],J[0]-J[k]])
        rows.append(r)
    x=np.asarray(rows)
    need(x.shape==(n,4) and np.isfinite(x).all())
    H,D,h,d=(fsum(z)/n for z in x.T)
    need(H>0 and h>=0 and (h>0 or d<=0))
    # Preserve scene multiplicity for the exact #10 cross-check, ratios are point-only for #7.
    def run(a):
        den,num=a[:,:2].sum(axis=0)
        return num/den if den else np.nan
    prefix=np.asarray([run(x[r]) for r in idx[:2000]])
    return NS(source=donor.seed,target=target.seed,swap=D/H,deletion=d/h if h else None,prefix=prefix)
