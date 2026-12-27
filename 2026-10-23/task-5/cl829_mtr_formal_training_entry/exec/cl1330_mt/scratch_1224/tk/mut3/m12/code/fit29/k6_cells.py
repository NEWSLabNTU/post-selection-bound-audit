"""Recovery evidence, separate from certification. Applies only to the two-view DenseTNT/NDPNet proposal."""
import math
from itertools import product

def need(x):
    if not x: raise ValueError("cell evidence incomplete")
def assess(null,evidence):
    need(set(null)==set(range(1,20)) and all(math.isfinite(q) for q in null.values()))
    B=max(map(abs,null.values()))
    need(set(evidence)<=set(product(range(1,5),range(1,4))) and all((i,1) in evidence for i in range(1,5)))
    recovered={};inc={}
    for (k,j),r in evidence.items():
        u,w,v,t,d=[r[key] for key in ('U','W0','V','V_ref','dose_mm')]
        need(all(map(math.isfinite,(u,w,v,t,d))) and d>=0 and r['null_id']==j and w==null[j])
        need(r['frozen_pair'] is True and r['paired_support'] is True and r['refit'] is True)
        need(r['valid_all_folds'] is True and r['passes_usable'] is True)
        inc[k,j]=u-w
        recovered[k,j]=(u>B and u>w and v>max(0,t))
    first=[k for k in range(1,5) if recovered[k,1]]
    if not first or first!=list(range(first[0],5)):return B,recovered,None
    k=first[0]
    required=set(product(range(max(1,k-1),5),range(1,4)))
    need(required<=set(recovered))
    if any(recovered[i,j]!=(i>=k) for i,j in required):return B,recovered,None
    need(len(set(evidence[k,j]['dose_mm'] for j in (1,2,3)))==1 and evidence[k,1]['dose_mm']>0)
    return B,recovered,dict(k=k,doses=[evidence[k,j]['dose_mm'] for j in (1,2,3)],
                            minimum_increment=min(inc[k,j] for j in (1,2,3)))
def matrix(cells):
    need(set(cells)==set(product(('F0-29','F0-36-weight6'),('06','07','08','pooled'),('W4','W2'))))
    return {k:assess(*cells[k]) for k in cells}  # no break-residual or release decision
