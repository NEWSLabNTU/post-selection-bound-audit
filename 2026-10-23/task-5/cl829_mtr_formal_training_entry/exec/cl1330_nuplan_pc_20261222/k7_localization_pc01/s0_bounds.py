"""PC-only in-memory S0 calculation. No reader, server path or label interface.
The caller must validate original signatures and arrays. Details remain local.
"""
from fractions import Fraction
import numpy as np

def bounds(x,p,z,q,winner,kept,grid):
    # Common b for both directions. FINE converts stored binary32 exactly.
    X=[grid.fine_rows(v) for v in x]
    Z=[grid.fine_rows(v) for v in z]
    P=list(map(grid.fine,p))
    Q=list(map(grid.fine,q))
    b=X[winner]
    dist=[grid.ade_grid(u,v)[1] for u,v in zip(X,Z)]
    delta=[abs(a-c) for a,c in zip(P,Q)]
    scale=Fraction(1000,30*grid.GRID)
    unit=1<<grid.FINE
    def direction(weights,end):
        transport=sum(a*r for a,r in zip(weights,dist))
        redistribute=sum(h*grid.ade_grid(u,b)[1] for h,u in zip(delta,end) if h)
        return grid.upward((transport+redistribute)*scale/unit)
    a=direction(P,Z)
    rev=direction(Q,X)
    m=abs(sum(P)-sum(Q))
    return dict(top_mm=grid.upward(dist[winner]*scale),
                six_mm=grid.upward(max(dist[int(i)] for i in kept)*scale),
                all_mm=grid.upward(max(dist)*scale),
                A_forward_mm=a,A_reverse_mm=rev,A_mm=min(a,rev),
                B=grid.upward(Fraction(m,unit)),mass_units_2neg149=m)

def examine(data,grid):
    # Equality is numerical within the same stored arrays, not a byte comparison.
    for key in ('traj','kept_traj','probs','top1','kept_ids'):
        if not np.array_equal(data[key][1],data[key][2]):
            raise ValueError('rotation differs')
    if not all(np.array_equal(data[k][0],data[k][1]) for k in ('top1','kept_ids')):
        raise ValueError('winner or kept order differs')
    t=data['traj']
    w=int(data['top1'][0])
    kept=data['kept_ids'][0]
    xyz=t.astype(np.float64)
    gaps=[np.sqrt(((xyz[i]-xyz[j])**2).sum(-1)) for i,j in ((0,1),(0,2),(1,2))]
    mask=[(bool(g.max()>1e-4),bool(g.max()>1e-3)) for g in gaps]
    g=gaps[0]
    per=g.max(axis=1)
    details=[]
    for i in np.flatnonzero(per>1e-4):
        details.append(dict(query=int(i),winner=int(i)==w,kept=bool(i in kept),
                            over_1mm=bool(per[i]>1e-3),peak_m=float(per[i]),
                            frames_0based=np.flatnonzero(g[i]==per[i]).tolist()))
    # Private return, never an administrative projection.
    return dict(mask=mask,queries=details,top_outside=bool(w not in kept),
                max_xyz_m=[float(g.max()) for g in gaps],
                top_peak_m=float(per[w]),six_peak_m=float(per[kept].max()),
                coefficients=bounds(t[0],data['probs'][0],t[1],data['probs'][1],w,kept,grid))
