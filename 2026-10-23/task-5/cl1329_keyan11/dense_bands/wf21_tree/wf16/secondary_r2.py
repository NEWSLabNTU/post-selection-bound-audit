"""Restricted WOMD reductions. No file or label opener. Units are mm.
The sealed adapters verify each physical action and original roster before use.
Only the approved aggregate consumer may choose fields for disclosure.
"""
from math import fsum, isfinite
import numpy as np
SEEDS=(20261006,20261007,20261008)
def need(ok):
    if not ok:raise ValueError("hold secondary interpretation")
def finite(x):
    x=np.asarray(x,dtype=np.float64)
    need(x.ndim==1 and np.isfinite(x).all())
    return x

def search(method,L,original,losses,u32):
    # One row per certified q, in original slot-major order.
    need(method in ('N1','N1b') and type(L)==int and L>=0 and isfinite(original) and original>=0)
    a=finite(losses)
    need(len(a)==31*L and (a>=0).all())
    if not L:return 0.,0.,0.,None,None
    g=original-a
    aligned=None
    if L>=32:
        need(u32 is not None and isfinite(u32) and u32>=0)
        v=g.reshape(31,L)[:,:32].ravel() if method=='N1' else g[:992]
        need(len(v)==992)
        aligned=max(0.,float(max(v)))
    return max(0.,float(max(g))),fsum(g)/len(g),max(0.,float(-min(g))),aligned,(u32 if L>=32 else None)

def action_frame(native,sid,slots,outs,physical,losses):
    # Physical identity includes outgoing object and incoming ID. Deletions are not swaps.
    need(type(sid)==str and list(physical)==native.menu(slots,outs))
    need(list(outs)==sorted(outs,key=str.encode))
    j=finite(losses)
    need(len(j)==len(physical) and (j>=0).all())
    swap={k:float(j[0]-x) for k,x in zip(physical,j) if k[0]==2}
    need(len(swap)==31*len(outs))
    best=min(swap,key=lambda k:(-swap[k],k[1],k[4].encode())) if swap else None
    if best is not None and swap[best]<=0:best=None
    h=0. if best is None else swap[best]
    need(h==max([0.,*swap.values()]))
    return sid,tuple(physical),j,swap,best,h

def at_target(target,parent,perturbed,sources,unavailable):
    # Explicitly documented missing sources are distinct from a recorded abstention.
    sid,keys,j,swap,own,H=parent
    sid1,keys1,j1,changed,new,Hp=perturbed
    need((sid,keys)==(sid1,keys1) and set(sources).isdisjoint(unavailable))
    need(target in SEEDS and set(sources)|set(unavailable)==set(SEEDS)-{target})
    need(isinstance(unavailable,dict) and all(isinstance(r,str) and r.strip() for r in unavailable.values()))
    def transfer(frame,k):
        if k is None:return 0.
        need(k in frame)
        return frame[k]
    incoming=[]
    for s in sorted(sources):
        scene,recorded=sources[s]
        need(scene==sid)
        incoming.append((transfer(swap,recorded),transfer(changed,recorded)))
    z=transfer(changed,own)
    need(transfer(swap,own)==H and transfer(changed,new)==Hp)
    return (H,Hp,z,abs(float(j1[0]-j[0])),int(own is not None and own==new) if swap else None,
            tuple(incoming) if not unavailable else None,rank_status(list(swap.values()),list(changed.values())))

def ratio(a,b):
    return np.divide(a,b,out=np.full(np.asarray(a).shape,np.nan),where=b!=0)

def band(vector,n):
    # Vector 0 is the point, then all 20k draws. Failure of a draw cannot erase the point.
    if n<=4:return dict(n=n)
    point=vector[0];z=vector[1:]
    need(len(z)==20000)
    bad=int((~np.isfinite(z)).sum())
    return dict(n=n,point=float(point) if isfinite(point) else None,bad=bad,
                interval=None if bad else tuple(np.quantile(z,[.00625,.99375],method='linear').tolist()))

def means(a,idx,eps):
    # Use the same multiplicities for primary indexed draws and independent counts.
    a=np.asarray(a,dtype=np.float64)
    need(a.ndim==2 and len(a)>4 and np.isfinite(a).all() and isfinite(eps) and eps>=0)
    need(idx.shape==(20000,len(a)) and idx.dtype.kind in 'iu' and idx.min()>=0 and idx.max()<len(a))
    y=np.empty((20001,a.shape[1]))
    y[0]=[fsum(col)/len(a) for col in a.T]
    for i in range(0,len(idx),32):
        sub=idx[i:i+32]
        v=a[sub].mean(axis=1)
        w=np.stack([np.bincount(row,minlength=len(a)) for row in sub])@a/len(a)
        need(np.allclose(v,w,rtol=0,atol=eps))
        y[1+i:1+i+len(sub)]=v
    return y.T

def scheme_c(frames,idx,eps,ordinary_prefix=None,*,mm=100):
    need(mm in (10,100))
    # Frames are for a single target and amplitude in final scene order.
    # The caller checks all IDs, source completeness and both amplitudes before any interpretation.
    n=len(frames)
    known=[x[5] is not None for x in frames]
    need(all(known) or not any(known))
    H,Hp,own,absolute=means([x[:4] for x in frames],idx,eps)
    need(np.all((H!=0)|(own==0)))
    R=ratio(own,Hp)
    z=dict(R=band(R,n),absolute_native=band(absolute,n),
           Hprime_over_H=float(Hp[0]/H[0]) if H[0]!=0 else None)
    if all(known):
        a,b,c,d=means([[*x[5][0],*x[5][1]] for x in frames],idx,eps)
        one,two=ratio(a,H),ratio(c,H)
        if H[0]!=0:need(ordinary_prefix is not None)
        if ordinary_prefix is not None:
            need(len(ordinary_prefix)==2)
            for u,v in zip((one,two),ordinary_prefix):
                need(np.shape(v)==(2000,) and np.allclose(u[1:2001],v,atol=eps,rtol=0,equal_nan=True))
        T=(one+two)/2
        Tp=(ratio(b,Hp)+ratio(d,Hp))/2
        z.update(T=band(T,n),Tprime=band(Tp,n),S=band(ratio(R-T,1-T),n),
                 Sprime=band(ratio(R-Tp,1-Tp),n))
    else:z.update(T=None,Tprime=None,S=None,Sprime=None)
    if mm==10:z.pop('S')
    z.update(one_minus_R=band(1-R,n),same=masked([r[4] for r in frames],idx),
             within=masked([r[6][1] for r in frames],idx),
             across=across([(r[0],r[1]) for r in frames if r[4] is not None]))
    for label in ('few','constant'):
        count=np.array([r[6][0]==label for r in frames])
        z[label]=band(np.r_[count.sum(),[count[r].sum() for r in idx]],n)
    return z

def rank_status(x,y):
    from scipy.stats import rankdata
    need(len(x)==len(y))
    if len(x)<2:return 'few',None
    if min(np.ptp(x),np.ptp(y))==0:return 'constant',None
    return 'ok',float(np.corrcoef(rankdata(x),rankdata(y))[0,1])

def across(rows):
    if len(rows)<=4:return dict(n=len(rows))
    return dict(n=len(rows),point=rank_status(*zip(*rows))[1])

def masked(values,idx):
    need(len(values)==idx.shape[1])
    n=sum(x is not None for x in values)
    if n<=4:return dict(n=n)
    x=np.array([np.nan if q is None else q for q in values])
    need(np.isfinite(x).sum()==n)
    def mean(y):
        z=y[np.isfinite(y)]
        return np.mean(z) if len(z) else np.nan
    return band(np.r_[mean(x),[mean(x[i]) for i in idx]],n)

def search_summary(rows,idx,eps):
    n=len(rows)
    need(all((L>0 or H==0) and H>=0 and (v[3] is not None)==(L>=32)==(v[4] is not None)
             for L,H,v in rows))
    H,P,G,W=means([(h,*v[:3]) for L,h,v in rows],idx,eps)
    return dict(P=band(P,n),gain=band(G,n),worst=band(W,n),rho=band(ratio(P,H),n),
                rank=across([(v[0],h) for L,h,v in rows if L>0]),
                aligned=masked([v[3] for L,h,v in rows],idx),
                u32_source='item5_same_support_original_interval')
