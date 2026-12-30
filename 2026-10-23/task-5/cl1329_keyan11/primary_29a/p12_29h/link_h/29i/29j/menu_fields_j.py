"""In-memory planar checks. Require the original upstream representative IDs and
native scores. No substitute representative construction or cross-unit re-ranking.
"""
from types import SimpleNamespace as NS
import numpy as np
from account16 import aim30
from training_j import require
from ledger_fields_j import interval
import paired_h

def length(x):
    return float(np.hypot(*x.T).mean())

def check_menu(menu):
    require(len(menu)>0 and all(type(k) is int and k>0 and x.shape==(30,2)
                                and x.dtype==np.float64 and np.isfinite(x).all()
                                for k,x in menu.items()),'menu')

def choose(keys,scores,tau):
    j=max(keys,key=lambda k:scores[k])
    return j if scores[j]>tau else 0

def review(u,menu,reps,source_reps,scores,tau,executed):
    """IDs are physical ordinals, positive, kept in the original menu order. 0 is still."""
    check_menu(menu)
    require(tuple(menu)==tuple(scores) and np.isfinite(list(scores.values())).all(),'original-scores')
    require(reps==source_reps and len(set(reps))==len(reps)==min(len(menu),7)
            and all(k in menu for k in reps),'rep-binding')
    require(choose(menu,scores,tau)==executed,'source-decision')
    keys=tuple(k for k in menu if k in reps)
    alt=choose(keys,scores,tau)
    if executed in keys:require(alt==executed,'winner')
    ordered={0:np.zeros_like(u),**menu}
    gain=lambda k:length(u)-length(u-ordered[k])
    full=max(gain(k) for k in ordered)
    reduced=max(gain(k) for k in (0,)+keys)
    near=min((0,)+keys,key=lambda k:(length(ordered[executed]-ordered[k]),k))
    sa,sr,sn=map(gain,(executed,alt,near))
    require(full>=max(reduced,sa,0.) and reduced>=sr,'oracles')
    return NS(HA=full,HR=reduced,SA=sa,SR=sr,near=near,distance=length(ordered[executed]-ordered[near]),
              first=sa-sn,second=sn-sr,hit=int(executed in keys),closed=int(alt==0),pick=alt)

def axis(u,pg,own,other,pair):
    """Caller supplies the pair of pre-gate pG winners in the two native menus."""
    check_menu(own)
    if other is None:
        require(pair is None,'no-donor-winner')
        return (0.,)*6
    check_menu(other)
    winners=tuple(min(m,key=lambda k:length(pg-m[k])) for m in (own,other))
    require(winners==pair,'pre-gate-winners')
    return tuple(aim30(*(x[None] for x in (u,pg,own[pair[0]],other[pair[1]])))[0])

def ratios(cell,items,ids):
    """items maps (seed,scene) to (review,axis). Ratio of sums on the same sampled support."""
    paired_h.schedule_ok(ids,len(cell.keys))
    fields=('HA','HR','SA','SR','first','second','hit','closed','distance')
    require(set(items)=={(j,cell.keys[i]) for i in cell.live for j in range(3)},'alignment')
    def collect(i,j):
        r,a=items[j,cell.keys[i]]
        return tuple(getattr(r,k) for k in fields)+tuple(a)
    matrix=np.array([[collect(i,j) for j in range(3)] for i in cell.live]).mean(axis=1)
    require(matrix.shape==(len(cell.live),len(fields)+6) and np.isfinite(matrix).all(),'shape')
    def sample(count):
        if not count.sum():return None
        v=(count@matrix)/count.sum()
        z=dict(zip(fields,v))
        z['L']=z['SA']-z['SR']
        z['Q']=None if z['HA']==0 else z['HR']/z['HA']*z['SA']-z['SR']
        denom=v[-6]
        for k,x in zip(('A0','parallel','perp','noaxis','mirror'),v[-5:]):
            z[k]=None if denom==0 else x/denom
        return z
    point=sample(np.ones(len(cell.live),dtype=np.int64))
    draws=[sample(np.bincount(d,minlength=len(cell.keys))[list(cell.live)]) for d in ids]
    values={k:[None if z is None else z[k] for z in draws] for k in point}
    return NS(point=point,draws=draws,bands={k:interval(v) for k,v in values.items()},
              undefined={k:v.count(None) for k,v in values.items()})
