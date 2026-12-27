"""Appendix-only MTR WOMD reduction. No files, data provider, refit or RNG.
Called inside custody at the existing checked in-memory P10 boundary.
"""
from dataclasses import dataclass
from hashlib import sha256
import numpy as np

class Stop(Exception):
    pass

def need(ok,code):
    if not ok:
        raise Stop(code)

def draw_signature(m):
    need(isinstance(m,np.ndarray) and m.dtype==np.dtype('<i2') and
         m.flags.c_contiguous and not m.flags.writeable,'matrix')
    return sha256(memoryview(m).cast('B')).digest()

@dataclass(frozen=True)
class SameBatch:
    # Construct only where the handed roster, passing seeds and registered matrix
    # have already been validated. These are internal equality witnesses, not grants.
    order: str
    index: str
    passers: tuple
    cuts: tuple
    matrix: bytes

def split(roster,part,binding):
    f,own,layer,cuts,masks=part
    n=len(roster.ids)
    need(n>0 and roster.speed_ids==roster.ids and roster.index==binding.index and
         roster.order_sha256==binding.order,'roster')
    need(f.shape==own.shape==layer.shape==roster.v0.shape==(n,)
         and f.dtype.kind in 'iu' and layer.dtype.kind in 'iu'
         and np.array_equal(f,roster.folds) and np.array_equal(own,roster.own)
         and set(f)==set(range(5)),'folds')
    need(type(cuts) is tuple and cuts==binding.cuts,'cut-identity')
    grid=np.asarray(cuts,dtype=np.float64)
    need(grid.shape==(5,9) and np.isfinite(grid).all() and
         np.isfinite(roster.v0).all() and (np.diff(grid,axis=1)>=0).all(),'cuts')
    # A tie belongs on the right, including when consecutive thresholds coincide.
    actual=np.sum(roster.v0[:,None]>=grid[f],axis=1)
    need(np.array_equal(actual,layer),'layer')
    low,mid,high=layer<3,(layer>=3)&(layer<=6),(layer>=7)&(layer<=9)
    need(np.array_equal(masks['P10'],low) and not (mid&high).any()
         and np.array_equal(mid|high,~low),'partition')
    return mid,high,tuple(float(x) for x in grid[:,6])

def validate(mass,sums,den,n,eps):
    need(mass.shape==sums.shape==den.shape and mass.shape[1:]==(3,)
         and np.array_equal(mass,den) and np.array_equal(mass[:,0]+mass[:,1],mass[:,2])
         and (mass>=0).all() and (mass<=n).all(),'mass')
    need(np.isfinite(sums).all() and np.allclose((sums[:,0]+sums[:,1])/n,
         sums[:,2]/n,rtol=0,atol=eps),'draw-contribution')

def appendix(*,post,roster,part,binding,passers,delta_mm,draws,old_p10,eps):
    """delta_mm is the original second-stage per-window mean of S minus CG.
    old_p10 is stationary['P10']. Return a separate object, never update its parent.
    """
    need(type(eps) in (int,float) and np.isfinite(eps) and eps>=0,'eps')
    need(type(passers) is tuple and passers==binding.passers and passers
         and passers==tuple(s for s in post.SEEDS if s in passers),'passers')
    n=len(roster.ids)
    need(post.ids_digest(roster.ids)==binding.order,'order')
    need(draw_signature(draws)==binding.matrix and draws.shape==(20000,n)
         and int(draws.min())>=0 and int(draws.max())<n,'draw-order')
    need(delta_mm.dtype==np.float64 and delta_mm.shape==(n,) and
         np.isfinite(delta_mm).all(),'delta')
    mid,high,seventh=split(roster,part,binding)
    masks=mid,high,mid|high
    # Same paired draws as the existing table; no mask on availability at evaluation.
    s,mass=post.reduction(draws,delta_mm[:,None],masks)
    sums=s[:,:,0]
    den=np.empty_like(mass)
    for start in range(0,len(draws),100):
        b=draws[start:start+100]
        for j,mask in enumerate(masks):
            den[start:start+len(b),j]=np.count_nonzero(mask[b],axis=1)
    validate(mass,sums,den,n,eps)
    groups=old_p10['groups']['rest']
    counts=[int(m.sum()) for m in masks]
    need(counts[0]+counts[1]==counts[2]==groups['D1']['n'],'count')
    total=[float(delta_mm[m].sum()) for m in masks]
    contrib=[t/n for t in total]
    want=groups['contribution']
    need(np.isfinite(want) and abs(contrib[0]+contrib[1]-want)<=eps
         and abs(contrib[2]-want)<=eps,'contribution')
    out={'seventh_cut_mps_by_fold':dict(enumerate(seventh)), 'unit':'mm'}
    for j,key in enumerate(('v3_v6','v7_v9')):
        cnt=counts[j]
        r=post.result(total[j]/cnt if cnt else None,post.ratio(sums[:,j],mass[:,j]),cnt)
        out[key]=dict(r,contribution_full_mm=contrib[j])
    return out
