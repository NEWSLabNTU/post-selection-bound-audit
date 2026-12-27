"""In-memory PC candidate for the two WF nuPlan supplementary reductions.
No entry point, reader, writer, RNG or service. Coordinates in mm, arrays float64.
Only qualified rows are supplied, in authenticated common order. Arm identity,
winner and daily bindings are supplied by the existing upstream calculations.
"""
from dataclasses import dataclass
from math import fsum, isfinite
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
PAIRS = ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2]))
TOL = 1e-9
LABEL = '补充分析，非登记终点'


def require(ok, code):
    if not ok:
        raise ValueError(code)


def close(a, b):
    require(abs(a-b) <= TOL, 'identity')


def plane(x):
    require(x.shape == (30, 2) and x.dtype == np.float64
            and np.isfinite(x).all(), 'trajectory')
    return x


def J(x):
    return float(np.linalg.norm(plane(x), axis=1).mean())


@dataclass(frozen=True)
class Draw:
    # References from the same calibration pass, without its extra true target.
    key: str
    acted: bool
    center: np.ndarray
    swaps: np.ndarray
    indices: tuple
    targets: np.ndarray
    h_prime: object
    am: float


def forced_row(x, original_indices):
    require(isinstance(x.acted,(bool,np.bool_)) and isfinite(x.am), 'gate')
    require(x.acted or x.am == 0, 'closed true contribution')
    require(x.indices == original_indices, 'different donor draws')
    c = plane(x.center)
    n = len(x.swaps)
    require(x.swaps.shape == (n,30,2) and x.swaps.dtype == np.float64, 'menu')
    require(not x.acted or n > 0, 'open empty menu')
    if len(x.indices) < 20:
        require(x.h_prime is None, 'partial donor mean')
        return (None if x.acted else 0.), None
    require(len(x.indices) == 20 and x.targets.shape == (20,30,2), 'draw count')
    require(x.h_prime is not None and isfinite(x.h_prime), 'missing v1 value')
    mandatory, optional = [], []
    for y in x.targets:
        # No carry-over of a true winner or an unchanged action into the max.
        if n:
            gain = J(c-y) - min(J(v-y) for v in x.swaps)
            mandatory.append(gain)
            optional.append(max(0., gain))
        else:
            optional.append(0.)
    close(fsum(optional)/20, x.h_prime)
    return (fsum(mandatory)/20 if x.acted else 0.), x.h_prime


def average(daily):
    require(not daily.reason and daily.rows, 'daily support')
    return fsum(r.value for r in daily.rows)/len(daily.rows)


def forced(meta, entries, original, bands):
    """Do not use the H-prime support for closed-window AM-prime zeros."""
    need = tuple(m['key'] for m in meta)
    require(need and tuple(entries) == tuple(original) == SEEDS, 'seed order')
    rows = {}
    for s in SEEDS:
        require(tuple(x.key for x in entries[s]) == need and len(original[s]) == len(meta),
                'window order')
        require(all(len(x.swaps)==31*m['excess'] for x,m in zip(entries[s],meta)), 'menu size')
        rows[s] = [forced_row(x, ids) for x, ids in zip(entries[s], original[s])]
    return reduced(meta,entries,rows,bands)


def reduced(meta,entries,rows,bands,*,failed=()):
    def summarize(ss):
        all_windows = np.ones(len(meta), bool)
        masks = [np.array([all(rows[s][i][k] is not None for s in ss)
                           for i in range(len(meta))], bool) for k in (0,1)]
        def reduce(mask, value):
            daily = [bands.daily(meta, [value(s,i) if use else 0.
                                        for i,use in enumerate(mask)], mask) for s in ss]
            return daily[0] if len(ss)==1 else bands.merge3(daily)
        base = reduce(all_windows, lambda s,i: entries[s][i].am)
        numerator = reduce(masks[0], lambda s,i: rows[s][i][0])
        ref = reduce(masks[1], lambda s,i: rows[s][i][1])
        def amount(d):
            return bands.effect(d, {}, required=base, bands=False)['point']
        sides = [amount(reduce(masks[1], lambda s,i: rows[s][i][1]
                               if entries[s][i].acted == a else 0.)) for a in (False,True)]
        if amount(ref) is not None:
            close(fsum(sides), amount(ref))
        am, prime = average(base), amount(numerator)
        why = 'missing required day' if prime is None else 'nonpositive AM' if am<=0 else None
        return dict(AM_prime=prime, closed_H=sides[0], open_H=sides[1],
                    ratio=None if why else prime/am, ratio_reason=why,
                    H_reason='missing required day' if amount(ref) is None else None,
                    support=dict(AM=base.counts,AM_prime=numerator.counts,H_prime=ref.counts),
                    differing_windows=dict(AM_prime=int((~masks[0]).sum()),
                                            H_prime=int((~masks[1]).sum())))
    def available(ss):
        if any(s in failed for s in ss):
            return dict(status='unavailable',reason='upstream calibration failure')
        return summarize(ss)
    return {**{s:available((s,)) for s in SEEDS}, 'shared3':available(SEEDS)}


@dataclass(frozen=True)
class Native:
    key: str
    window_id: str
    p: np.ndarray
    # (slot, outgoing object ID, incoming object ID) -> native replacement Top1
    menu: dict
    winner: object           # original physical key, None for abstention
    H: float


def split(s, t, y, gst, gts):
    """Keep the two supplied physical winners, including original abstentions."""
    require((s.key,s.window_id)==(t.key,t.window_id) and s.menu.keys()==t.menu.keys(),
            'physical support')
    y = plane(y)
    e = [plane(a.p)-y for a in (s,t)]
    def step(a, key):
        if key is None:
            return np.zeros_like(y)
        require(key in a.menu and isinstance(key,tuple) and len(key)==3,'winner')
        return plane(a.menu[key])-a.p
    ds = [(step(a,s.winner),step(a,t.winner)) for a in (s,t)]
    for i,a in enumerate((s,t)):
        require((a.winner is None and a.H==0) or (a.winner is not None and a.H>0),
                'abstention')
        close(a.H, J(e[i])-J(e[i]+ds[i][i]))
    close(gst, J(e[1])-J(e[1]+ds[1][0]))
    close(gts, J(e[0])-J(e[0]+ds[0][1]))
    require(gst<=t.H+TOL and gts<=s.H+TOL,'original winner')
    def mixed(i,j):
        a,b=ds[j]
        return J(e[i]+a)-J(e[i]+b)
    ss,ts,st,tt = mixed(0,0),mixed(1,0),mixed(0,1),mixed(1,1)
    de,dd = ((ts-ss)+(tt-st))/2, ((st-ss)+(tt-ts))/2
    r = (t.H-gst)+(s.H-gts)
    close(de+dd,tt-ss)
    close(tt-ss,r)
    return de,dd,max(0.,r-2*J(s.p-t.p)),abs(dd)


def pair_table(meta, rows, groups, bands, bindings):
    valid = np.ones(len(meta),bool)
    require(len(rows)==len(meta) and len(rows)>0,'support')
    def daily(v):
        return bands.daily(meta,v,valid)
    e,d,pos,absolute = [daily(v) for v in zip(*rows)]
    require(average(pos)<=average(absolute)+TOL,'positive part bound')
    parts = {}
    require(set(groups)=={'equal_count','fixed'},'partition versions')
    for name,g in groups.items():
        g=np.asarray(g)
        require(g.shape==valid.shape and g.dtype.kind in 'iu' and np.isin(g,range(5)).all(),
                'partition')
        require(np.array_equal(g==4,[m['excess']==0 for m in meta]),'unavailable bin')
        cells=[]
        for k in range(5):
            mask=g==k
            support=bands.daily(meta,np.ones(len(rows)),mask).counts
            cells.append(dict(support=support,**{
                key:average(daily(np.where(mask,v,0.)))
                for key,v in zip(('D_e','D_delta'),zip(*rows))}))
        for key,full in [('D_e',e),('D_delta',d)]:
            close(fsum(c[key] for c in cells),average(full))
        parts[name]=cells
    return (e,d),parts


def effects(daily,bands,bindings):
    result={}
    for k,d in zip(('D_e','D_delta'),daily):
        require(bands.day.signature(d.rows) in bindings,'original indices absent')
        result[k]=bands.effect(d,bindings)
    return result


def bilateral(meta, inputs, bands, bindings):
    """inputs[pair] = (left, right, common_y, G_lr, G_rl, frozen_bins).
    Frozen bins are the v1 five-code arrays in the same window order.
    """
    pairs,series={},[]
    for pair in PAIRS:
        if inputs.get(pair) is None:
            pairs[pair]=dict(reason='missing pair')
            continue
        left,right,y,forward,reverse,groups=inputs[pair]
        require(all(len(v)==len(meta) for v in (left,right,y,forward,reverse)), 'pair length')
        rows=[]
        for i,m in enumerate(meta):
            require(left[i].key==m['key'] and left[i].window_id==m['window_id'],'ordered key')
            require(len(left[i].menu)==31*m['excess'],'legal menu size')
            rows.append(split(left[i],right[i],y[i],forward[i],reverse[i]))
        daily,cells=pair_table(meta,rows,groups,bands,bindings)
        series.append(daily)
        pairs[pair]=dict(amounts=effects(daily,bands,bindings),groups=cells)
    combined = (effects([bands.merge3(z) for z in zip(*series)],bands,bindings)
                if len(series)==3 else dict(reason='missing pair'))
    return dict(pairs=pairs,shared3=combined)


def after_primary(verified, forced_job, bilateral_job):
    """Trusted outer process supplies verification outcome. Never open a receipt here."""
    if verified is not True:
        return None
    out={'label':LABEL}
    for key,job in [('forced',forced_job),('bilateral',bilateral_job)]:
        try:
            out[key]=job()
        except (ValueError, ArithmeticError, KeyError, TypeError, IndexError) as exc:
            out[key]=dict(status='unavailable',error=type(exc).__name__)
    return out
