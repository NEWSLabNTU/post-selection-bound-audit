"""28I. In-memory only. All values in mm relative to calibration except A24 native gains.
No file/transport, no fit, no implicit draws. Callers establish provenance independently.
Axis.draws contains zero-based original window positions with multiplicity, one row per draw.
Matrices use seed x window in the supplied order. Only seed pass flags select the mean.
"""
from dataclasses import dataclass
from math import comb
import numpy as np


def need(ok, name):
    if not ok:
        raise ValueError(name)


def distinct(seq, name):
    need(isinstance(seq, tuple) and len(seq) > 0 and len(set(seq)) == len(seq), name)


def checked(x, shape, kind, name):
    a = np.asarray(x)
    need(a.shape == shape and a.dtype.kind in kind and np.isfinite(a).all(), name)
    return a


@dataclass(frozen=True)
class Axis:
    model: str
    keys: tuple
    seeds: tuple
    passed: tuple
    draw_ids: tuple
    draws: object

    def validate(self):
        need(self.model in ('AutoBot','NDPNet','Wayformer'), 'cell')
        for axis in (self.keys, self.seeds, self.draw_ids):
            distinct(axis, 'axis')
        p = checked(self.passed, (len(self.seeds),), 'b', 'pass-mask')
        need(p.any(), 'no-seed')
        m = checked(self.draws, (len(self.draw_ids),len(self.keys)), 'iu', 'draw-shape')
        need((m >= 0).all() and (m < len(self.keys)).all(), 'draw-index')
        return p, m.astype(np.int64, copy=False)


@dataclass(frozen=True)
class Arm:
    label: str
    keys: tuple
    seeds: tuple
    increment_mm: object
    source: str = 'missing'   # record, proxy, missing or count_only
    acted: object = None


def arm_data(a, arm, label):
    need(arm.label == label and arm.keys == a.keys and arm.seeds == a.seeds, 'arm-axis')
    shape = (len(a.seeds), len(a.keys))
    x = checked(arm.increment_mm, shape, 'iuf', 'increment').astype(float)
    if arm.source in ('missing', 'count_only'):
        need(arm.acted is None, 'unbacked-flags')
        return x, None
    need(arm.source in ('record','proxy'), 'source')
    b = checked(arm.acted, shape, 'b', 'gate')
    if arm.source == 'proxy':
        allowed = {('AutoBot','N6'),('Wayformer','S'),('Wayformer','N6')}
        need((a.model,label) in allowed and np.array_equal(b,x != 0), 'proxy')
    need((x[~b] == 0).all(), 'off-increment')
    return x, b


def _means(x, mask, m):
    """Point in row zero. Each bootstrap row counts its own masked multiplicities."""
    n = len(mask)
    y = np.asarray(x, dtype=float)
    need(y.ndim == 2 and y.shape[0] == n and np.isfinite(y).all(), 'matrix')
    result = np.full((len(m)+1, y.shape[1]), np.nan)
    if mask.any():
        result[0] = y[mask].mean(axis=0)
    for base in range(0, len(m), 64):
        rows = m[base:base+64]
        idx = rows + n*np.arange(len(rows))[:,None]
        w = np.bincount(idx.ravel(), minlength=idx.size).reshape(rows.shape)
        w[:,~mask] = 0
        den = w.sum(axis=1, keepdims=True)
        np.divide(w @ y, den, out=result[base+1:base+1+len(rows)], where=den > 0)
    return result


def _stat(v):
    invalid = int((~np.isfinite(v[1:])).sum())
    band = None if invalid else tuple(map(float, np.quantile(v[1:], [.025,.975])))
    return dict(point=float(v[0]) if np.isfinite(v[0]) else None, A95=band, invalid_draws=invalid)


def _summary(names, matrix):
    return {name:_stat(matrix[:,i]) for i,name in enumerate(names)}


@dataclass(frozen=True)
class Menu:
    # One window, one seed. Native trajectory first, replacements in original ledger order.
    actions: tuple
    top_m: object
    gains_mm: object
    first_action: object


def _locked(menu):
    k = len(menu.actions)
    need(len(set(menu.actions)) == k and None not in menu.actions, 'ledger')
    t = checked(menu.top_m, (1+k,30,2), 'iuf', 'top-m').astype(float)
    g = checked(menu.gains_mm, (k,), 'iuf', 'native-gains').astype(float)
    if not k:
        need(menu.first_action is None, 'empty-lock')
        return 0., 0., 0.
    # Original farthest-first metric, strict ledger tie order, include S0 throughout.
    def distance(j):
        return 1000.*np.sqrt(((t-t[j])**2).sum(axis=-1)).mean(axis=-1)
    used = np.zeros(k+1, bool)
    used[0] = True
    d = distance(0)
    chosen = []
    for _ in range(min(7,k)):
        j = int(np.argmax(np.where(used, -1., d)))
        used[j] = True
        chosen.append(j-1)
        d = np.minimum(d, distance(j))
    first = chosen[0]
    need(menu.first_action == menu.actions[first], 'first-lock')
    greedy = max(0., float(max(g[chosen])))
    full = max(0., float(max(g)))
    if k <= 7:
        return greedy, full, full
    # Exact without-replacement expectation. Do not coalesce equal gains.
    rest = np.sort(g[np.arange(k) != first])[::-1]
    n = k-1
    b = max(0.,float(g[first]))
    den = comb(n,6)
    random = sum((comb(n-j-1,5)/den)*max(b,float(rest[j])) for j in range(n-5))
    return greedy, random, full


def a24(a, menus, *, support):
    """menus[seed][window] is a Menu. Support must be supplied, never inferred from gains."""
    passed,m = a.validate()
    mask = checked(support, (len(a.keys),), 'b', 'support')
    need(tuple(menus)==a.seeds and all(tuple(obj)==a.keys for obj in menus.values()), 'menu-axis')
    for key in a.keys:
        need(len({x[key].actions for x in menus.values()})==1, 'menu-order')
    data = np.mean([[_locked(menus[s][k]) for k in a.keys]
                    for s,on in zip(a.seeds,passed) if on], axis=0)
    agg = _means(np.column_stack((data, data[:,0]-data[:,1])), mask,m)
    out = _summary(('greedy','locked_random','H','greedy_minus_random'),agg)
    for i,name in enumerate(('greedy_over_H','random_over_H')):
        out[name] = float(agg[0,i]/agg[0,2]) if agg[0,2] > 0 else None
    return dict(n=int(mask.sum()), **out)


@dataclass(frozen=True)
class GProof:
    axis: Axis
    comparator: str
    sources: tuple
    s_mask: object
    k_mask: object
    sign: str
    denominator: str
    comb_minus_k_mm: object


def _same_id(left, right):
    """Match nested tuple fields in place. No NumPy promotion or Python numeric aliasing."""
    if type(left) is not type(right):
        return False
    if isinstance(left, tuple):
        return len(left) == len(right) and all(
            _same_id(x, y) for x, y in zip(left, right))
    if isinstance(left, (set, frozenset, dict, list, np.ndarray)):
        return False  # no ordered, immutable scalar-field contract
    equal = left == right
    return isinstance(equal, (bool, np.bool_)) and bool(equal)


def _match_g(g, a, k, sources, sm, km, bs):
    g.axis.validate()
    for key in ('model','keys','seeds','draw_ids'):
        need(_same_id(getattr(a,key), getattr(g.axis,key)), 'G-'+key)
    for key in ('passed','draws'):
        need(np.array_equal(getattr(a,key), getattr(g.axis,key)), 'G-'+key)
    need(g.comparator == k and g.sources == sources and g.sign == 'comb-k'
         and g.denominator == 'all', 'G-definition')
    for q,r in ((g.s_mask,sm),(g.k_mask,km)):
        need(np.array_equal(checked(q,r.shape,'b','G-mask'),r), 'G-mask')
    need(np.array_equal(checked(g.comb_minus_k_mm,bs.shape,'iuf','G-values'),bs), 'G-values')


def a25(a, s, comparator, *, prior_g=None):
    """Direct signed pieces on all windows. Missing flags never become zeros."""
    passed,m = a.validate()
    k = comparator.label
    need(k in ('N6','CG','strong'), 'comparator')
    for arm in (s, comparator):
        need(_same_id(arm.keys, a.keys) and _same_id(arm.seeds, a.seeds), 'arm-axis')
    x,sm = arm_data(a,s,'S')
    y,km = arm_data(a,comparator,k)
    sources = (s.source,comparator.source)
    if sm is None or km is None:
        need(prior_g is None, 'G-unproven')
        return dict(comparator=k,sources=sources,missing='per-window-flags')
    bs = np.where(sm & ~km,x,0.)
    di = np.where(sm & km,x-y,0.)
    ok = np.where(~sm & km,-y,0.)
    if prior_g is not None:
        _match_g(prior_g,a,k,sources,sm,km,bs)
    labels = ['B_S','D_I','O_k','S-k']
    terms = [bs,di,ok,x-y]
    if k == 'N6':
        labels.append('D_A')
        terms.append(bs+di)
    data = np.stack(terms,axis=-1)[passed].mean(axis=0)
    agg = _means(data,np.ones(len(a.keys),bool),m)
    return dict(n=len(a.keys),comparator=k,sources=sources,
                gate_kind='proxy' if 'proxy' in sources else 'record',
                G_matched=prior_g is not None,**_summary(labels,agg))


def _three(a,s,cg,n6,passed):
    return [arm_data(a,r,name)[0][passed].mean(axis=0)
            for r,name in zip((s,cg,n6),('S','CG','N6'))]


def a26(a, s, cg, n6, *, group_keys, own, common4, other):
    """AutoBot original H partition. Do not pass the three-cell intersection."""
    passed,m = a.validate()
    need(a.model == 'AutoBot' and group_keys == a.keys, 'H-axis')
    u,v,w = [checked(t,(len(a.keys),),'b','H-mask') for t in (own,common4,other)]
    need(not (v&w).any() and np.array_equal(v|w,u), 'H-partition')
    x,z,y = _three(a,s,cg,n6,passed)
    data = np.column_stack((z-y,x-z,x-y))
    names = ('CG-N6','S-CG','S-N6')
    left,right = (_means(data,mask,m) for mask in (v,w))
    return dict(common=dict(n=int(v.sum()),**_summary(names,left)),
                other=dict(n=int(w.sum()),**_summary(names,right)),
                common_minus_other=_summary(names,left-right))


def a27(a, s, cg, n6, *, group_keys, nR, own, old_layers):
    """H terciles, zero-based from small to large, -1 outside the replaceable set."""
    passed,m = a.validate()
    n = len(a.keys)
    need(group_keys == a.keys, 'H-axis')
    U = checked(own,(n,),'b','own')
    counts = checked(nR,(n,),'iu','nR')
    labels = checked(old_layers,(n,),'iu','old-layers')
    need((counts >= 0).all() and np.array_equal(counts>0,U), 'own-vs-nR')
    if not U.any():
        need((labels == -1).all(),'H-layers')
        return dict(missing='no-replacements')
    c1,c2 = np.quantile(counts[U],[1/3,2/3])
    layer = np.where(U,(counts>c1).astype(int)+(counts>c2).astype(int),-1)
    need(np.array_equal(labels,layer),'H-layers')
    x,z,y = _three(a,s,cg,n6,passed)
    data = np.column_stack((x-y,y,x,x-z))
    names = ('W2','W4','W1','S-CG')
    groups,means = [],[]
    for j in range(3):
        mask = layer==j
        avg = _means(data,mask,m)
        means.append(avg)
        rates = {}
        for arm in (s,cg,n6):
            rate = None
            if arm.acted is not None and mask.any():
                rate = float(np.asarray(arm.acted)[passed][:,mask].mean())
            rates[arm.label] = dict(source=arm.source,rate=rate)
        groups.append(dict(n=int(mask.sum()),rates=rates,**_summary(names,avg)))
    return dict(cuts=(float(c1),float(c2)),layers=groups,
                large_minus_small=_summary(names,means[2]-means[0]))
