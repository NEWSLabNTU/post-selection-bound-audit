"""28I in-memory accounting witness. No materials, credential, speed or random source.
Receives already admitted order, group assignments, totals and true bits. Only
the comparison projection of peer28.selection is produced, never a receipt.
"""
from dataclasses import dataclass
import json
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
C, G, N, S, D = ("C|F0", "CG|F0", "N6|F0", "S|F0", "Sdonor|F0")
TAGS = ("minus_CG", "minus_donor_fill", "minus_N6_fill", "minus_S", "same_windows_S_minus_C_F0")


class Mismatch(ValueError):
    """Fixed messages only. Never format caller data in an exception."""


def demand(ok, code):
    if not ok:
        raise Mismatch(code)


@dataclass(frozen=True)
class Partition:
    order: tuple
    fold: np.ndarray
    own: np.ndarray
    layer: np.ndarray
    near: np.ndarray
    seventh: tuple


@dataclass(frozen=True)
class Record:
    seed: int
    order: tuple
    totals: dict
    bits: dict


def vector(x, n, kind):
    demand(type(x) is np.ndarray and x.shape == (n,) and x.dtype.kind in kind, "vector")
    if kind == "f":
        demand(x.dtype == np.float64 and np.isfinite(x).all(), "finite")
    return x


def _prepare(p, r, formal):
    n = len(p.order)
    demand(r.order == p.order, "order")
    arms = (C,G,N,S,D) if formal else (C,G,N,S)
    demand(set(r.totals) == set(arms) | {"baseline"} and set(r.bits) == set(arms), "projection")
    base = vector(r.totals["baseline"], n, "f")
    gains = {}
    for key in arms:
        bit = vector(r.bits[key], n, "b")
        total = vector(r.totals[key], n, "f")
        demand(not bit[~p.own].any(), "outside")
        demand(np.array_equal(base[~bit], total[~bit]), "closed")
        gains[key] = total - base
        demand(np.isfinite(gains[key]).all(), "increment")
    demand(np.array_equal(r.bits[C], p.own), "plain")
    return gains


def _denom(draws, masks):
    # Count actual members by gathering one mask at a time. This computation
    # does not assume that the draw counts equal the point counts.
    out = np.empty((len(draws),len(masks)), dtype=np.int64)
    for lo in range(0, len(draws), 100):
        ix = draws[lo:lo+100]
        for k,mask in enumerate(masks):
            out[lo:lo+len(ix),k] = np.count_nonzero(mask[ix], axis=1)
    return out


def _sums(draws, x, batch, floating=False):
    # Independent histogram construction. Keep the frozen binary64 column
    # groupings, not a stream of scalar sums with a different addition order.
    y = np.empty((len(draws),x.shape[1]), dtype=np.float64)
    for lo in range(0, len(draws), batch):
        ix = draws[lo:lo+batch]
        counts = np.zeros(ix.shape, dtype=np.float64 if floating else np.int64)
        np.add.at(counts, (np.arange(len(ix))[:,None], ix), 1)
        y[lo:lo+len(ix)] = counts @ x
    demand(np.isfinite(y).all(), "draw-sum")
    return y


def _divide(x, count):
    return np.divide(x,count,out=np.full_like(x,np.nan),where=count>0)


def _effect(n, point, samples, tagged=True):
    bands = None
    if n and np.isfinite(samples).all():
        bands = [float(a) for a in np.quantile(samples, [0.025,0.975])]
    value = dict(n=int(n),point=float(point) if n else None,A95=bands)
    if tagged:
        value["missing"] = None if bands is not None else ("empty_draw" if n else "empty_support")
    return value


def _by_group(y, masks, draws):
    n = y.shape[0]
    den = _denom(draws,masks)
    x = np.column_stack([np.column_stack((np.where(b[:,None],y,0.), b.astype(float))) for b in masks])
    sums = _sums(draws,x,100).reshape(len(draws),len(masks),-1)
    demand(np.array_equal(sums[:,:,-1],den), "draw-count")
    demand(np.array_equal(den[:,0]+den[:,1],den[:,2]), "partition")
    return den,sums[:,:,:-1]


def _stationary(rows, mask, draws):
    n = len(mask)
    values = []
    for a in rows:
        d = a[S] - a[G]
        # Per-seed retreat uses the S increment on the low side, the S-CG
        # increment elsewhere. No new arm or regrouping within a draw.
        values.append(np.column_stack((a[C],a[G],a[N],a[S],d,np.where(mask,a[S],d))))
    y = np.stack(values).mean(axis=0)
    masks = (mask,~mask,np.ones(n,bool))
    den,stats = _by_group(y,masks,draws)
    demand((den[:,2] == n).all(), "full-mass")
    result,means,conditional = {},[],[]
    for i,name in enumerate(("low","rest")):
        b = masks[i]
        count = int(b.sum())
        total = y[b].sum(axis=0)
        v = _divide(stats[:,i,:],den[:,i,None])
        arms = ("C","CG","N6","S","D"+str(i))
        result[name] = {k:_effect(count,total[j]/count if count else None,v[:,j])
                        for j,k in enumerate(arms)}
        result[name]["contribution"] = float(total[4]/n)
        means.append(result[name]["D"+str(i)]["point"])
        conditional.append(v[:,4])
    defined = None not in means
    full = y[masks[2]].sum(axis=0)
    return dict(groups=result, full_D=float(full[4]/n),
                I=_effect(n if defined else 0,means[0]-means[1] if defined else None,
                          conditional[0]-conditional[1]),
                R=_effect(n,full[5]/n,stats[:,2,5]/n)),y[:,4]


def _segments(p, delta, draws):
    mid,high = (p.layer>=3)&(p.layer<=6),p.layer>=7
    masks = (mid,high,p.layer>=3)
    den,total = _by_group(delta[:,None],masks,draws)
    out = {"unit":"mm","seventh_cut_mps_by_fold":{str(i):float(c) for i,c in enumerate(p.seventh)}}
    for i,k in enumerate(("v3_v6","v7_v9")):
        count = int(masks[i].sum())
        z = delta[masks[i]].sum()
        out[k] = _effect(count,z/count if count else None,_divide(total[:,i,0],den[:,i]))
        out[k]["contribution_full_mm"] = float(z/len(delta))
    return out


def _account(p, r, a):
    # Disjoint gate branches. Keep acted zero-gain windows in U. Outside U
    # the same-window summand vanishes but the reporting support stays fixed.
    o = p.own & ~r.bits[G]
    u = o & r.bits[S]
    held = r.bits[G]
    diff = np.zeros((5,len(o)),dtype=np.float64)
    diff[0,o] = a[S][o]
    diff[1,o] = a[S][o] - a[D][o]
    diff[2,o] = a[S][o] - a[N][o]
    diff[3,held] = a[G][held] - a[S][held]
    diff[4,u] = a[S][u] - a[C][u]
    # A separate per-position walk links each fold and the two signed sums
    # to the *same* U used for the subtraction. Never divide by O or U.
    cells = [[[],[]] for _ in range(5)]
    for j in range(len(o)):
        if p.own[j] and not r.bits[G][j]:
            pair = cells[p.fold[j]]
            pair[0].append(j)
            if r.bits[S][j]:
                pair[1].append(j)
    out = {}
    for k,(outer,inner) in enumerate(cells):
        out[str(k)] = dict(n_O=len(outer),n_U=len(inner),
               sum_C_F0_O_mm=float(a[C][outer].sum(dtype=np.float64)),
               sum_C_F0_U_mm=float(a[C][inner].sum(dtype=np.float64)))
    for i,b in enumerate((o,u)):
        demand(sorted(j for pair in cells for j in pair[i]) == np.flatnonzero(b).tolist(), "membership")
    return diff,out


def _fallback(p, rows, inc, draws):
    diffs,folds = [],{}
    for r,a in zip(rows,inc):
        d,folds[str(r.seed)] = _account(p,r,a)
        diffs.append(d)
    avg = np.stack(diffs).mean(axis=0)
    n = len(p.order)
    supports = (np.ones(n,bool),p.own)
    mass = _denom(draws,supports)
    out = {"all":{},"own":{}}
    for cols in (range(4),range(4,5)):
        x = np.column_stack([np.where(b,avg[k],np.nan) for b in supports for k in cols])
        v = _sums(draws,np.where(np.isfinite(x),x,0.),500,True)
        for j,kind in enumerate(("all","own")):
            size = int(supports[j].sum())
            for i,k in enumerate(cols):
                c = j*len(cols)+i
                out[kind][TAGS[k]] = _effect(size,np.nanmean(x[:,c]) if size else None,
                                             _divide(v[:,c],mass[:,j]),False)
    return out,folds


def reduce_selected(p, records, draws):
    """Caller supplies separately verified projections. Never creates a draw.
    Frozen wire shape for one pre06 role or the complete formal roster.
    """
    n = len(p.order)
    demand(type(p.order) is tuple and n and len(set(p.order)) == n, "roster")
    demand(set(vector(p.fold,n,"iu")) == set(range(5)), "fold")
    vector(p.own,n,"b")
    vector(p.near,n,"b")
    demand(set(vector(p.layer,n,"iu")) <= set(range(10)), "layer")
    demand(len(p.seventh)==5 and np.isfinite(p.seventh).all(), "cuts")
    demand(type(draws) is np.ndarray and draws.shape==(20000,n) and draws.dtype.kind in "iu"
           and int(draws.min())>=0 and int(draws.max())<n, "draws")
    seeds = tuple(r.seed for r in records)
    demand(seeds in (SEEDS[:1],SEEDS), "seeds")
    formal = seeds == SEEDS
    inc = [_prepare(p,r,formal) for r in records]
    a,delta = _stationary(inc,p.layer<3,draws)
    b,_ = _stationary(inc,p.near,draws)
    result = dict(stationary={"P10":a,"near_stationary":b},middle_high=_segments(p,delta,draws))
    if formal:
        result["fallback"],result["folds"] = _fallback(p,records,inc,draws)
    return result


def reconcile(reference, reported):
    """Compare projections in memory. Credentials stay with the existing peer."""
    def wire(obj):
        return json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))
    demand(wire(reference)==wire(reported), "review-values")
    return True
