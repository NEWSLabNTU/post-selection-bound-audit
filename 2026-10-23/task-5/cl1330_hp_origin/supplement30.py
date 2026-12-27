"""Sealed S against N6. Full-support day / recording / window weights."""
from math import fsum
import numpy as np
import gain20 as g
import tables21

def gate(W,reg,want,differ):
    for table in (reg,want):
        g.require(set(table)=={'S-N6','N6-C-med'})
        for v in table.values():
            g.require(set(v)=={'average',*map(str,g.SEEDS)})
            for row in v.values():
                g.require(set(row if table is want else W.registered_part(row))=={'point','day','cluster'})
    g.require(not differ(W,reg,want))

def split(d,flags,indices,menus,weight,point):
    flags=np.asarray(flags)
    indices=np.asarray(indices)
    g.require(flags.dtype.kind=='b' and indices.dtype.kind in 'iu')
    g.require(flags.shape==indices.shape==(len(weight),) and len(d)==len(weight)==len(menus))
    for i in np.flatnonzero(flags):
        g.require(int(indices[i]) in menus[i][2])
    def total(on,fn):
        return fsum(w*fn(g.number(x)) for w,x,a in zip(weight,d,flags) if bool(a)==on)
    da=total(True,float)
    off=total(False,float)
    t=total(False,abs)
    g.same(da+off,point,1e-9)
    g.require(abs(point-da)<=t+1e-9)
    return dict(D_A=da,T_off=t,off_signed=off)

def supplement(pop,loss,reg,sealed,acts):
    values=g.heldout(pop,loss,reg)
    out=dict(gain20_mm=values,gain21_tables=tables21.q6(reg,values))
    weights=g.plan_weights(pop)
    g.same(fsum(weights),1.,1e-12)
    rows={}
    for seed in g.SEEDS:
        s=sealed[seed]['actions']['S']
        d=np.asarray(loss[seed]['N6'])-np.asarray(loss[seed]['S'])
        rows[str(seed)]=split(d,s['acted'],s['ungated_row'],acts[seed],weights,reg['S-N6'][str(seed)]['point'])
    rows['average']={k:fsum(r[k] for r in rows.values())/3 for k in ('D_A','T_off','off_signed')}
    out['contribution_mm']=rows
    return out

def optional(fn,*args):
    try:return fn(*args)
    except (KeyError,AttributeError):return {'unavailable':'missing_input'}
    except Exception:return {'unavailable':'supplement_check_failed'}
