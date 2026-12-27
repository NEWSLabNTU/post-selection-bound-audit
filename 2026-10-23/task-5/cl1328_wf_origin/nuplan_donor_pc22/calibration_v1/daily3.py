"""Private section 3 daily adapter. No allocation, I/O or row retention by finish."""
from math import fsum
import numpy as np

def prepare(meta, extra, bands):
    seeds = (20261006, 20261007, 20261008)
    require = bands.require
    require(tuple(extra) == seeds)
    n = len(meta)
    series, pairs, counts, masks = [], {}, {}, {}
    def add(k, h, p):
        d = bands.subtract(h, p)
        series.extend((h, p, d))
        pairs[k] = h, p, d

    for s in seeds:
        z = extra[s]
        h, p, v, r = (z[name] for name in ('H_C','prime','valid','reason'))
        require(h.shape == (n,) and p.shape == r.shape == v.shape == (n,3))
        require(h.dtype == p.dtype == np.float64 and v.dtype == bool and r.dtype == np.uint8)
        require((r <= 6).all() and np.array_equal(v,r == 0))
        require(np.isfinite(p[v]).all() and (p[v]>=0).all() and np.isnan(p[~v]).all())
        ok = np.isin(r[:,0], (0,4,5))
        counts[s] = dict(nonfinite_v0=int((r[:,0]==4).sum()), empty_pool=int((r[:,0]==5).sum()),
                         empty_menu=z['empty_menu'], fault=z['fault'])
        if z['fault'] is not None:
            require(np.isnan(h).all() and np.all(r[ok,2]==6) and not v[:,2].any())
            missing = bands.Daily((), {}, 'calculation failure')
            add(s, missing, missing)
            continue
        require(np.array_equal(r[:,0],r[:,2]) and not (r==6).any())
        require(np.isfinite(h[ok]).all() and (h[ok]>=0).all() and np.isnan(h[~ok]).all())
        masks[s] = ok, v[:,2]
        add(s, bands.daily(meta,h,ok), bands.daily(meta,p[:,2],v[:,2]))

    if len(masks)==3:
        def common(j):
            keep = np.logical_and.reduce([masks[s][j] for s in seeds])
            return bands.merge3([bands.daily(meta,extra[s]['prime'][:,2] if j else extra[s]['H_C'],keep)
                                 for s in seeds])
        add('shared3',common(0),common(1))
    else:
        absent = bands.Daily((), {}, 'missing seed')
        add('shared3', absent, absent)

    def finish(bindings):
        out = {}
        for k,(h,p,d) in pairs.items():
            out[k] = dict(ratio=bands.effect(p,bindings,B=h,required=h),
                          difference_mm=bands.effect(d,bindings,required=h),
                          true_support=h.counts, donor_support=p.counts,
                          support_differs=None if h.reason or p.reason else h.counts!=p.counts)
        pts = [out[s]['ratio']['point'] for s in seeds]
        avg = None if None in pts else fsum(pts)/3
        return dict(effects=out,counts=counts,mean3_point=avg,
                    mean3_reason='missing seed ratio' if avg is None else None)
    return tuple(series), finish
