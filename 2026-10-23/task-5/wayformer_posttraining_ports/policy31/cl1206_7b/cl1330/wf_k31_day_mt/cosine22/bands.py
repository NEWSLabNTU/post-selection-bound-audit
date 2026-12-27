"""PC §5 adapter for the calibration/cosine addendum. No I/O or release.

Caller checks identities, eligible windows, physical rows and reconstruction
before submitting effects. Keep the v2 mappings alive until bind returns.
Only pass qualified rows. Outside a contribution group, use explicit zeros
and the full eligibility mask. For conditional means, use the group mask.
"""
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
from math import fsum, isfinite
from types import MappingProxyType

import numpy as np

from ..secondary22 import secondary_r2 as v2

day, stat = v2.day, v2.stat
Day = day.Day
LABEL = v2.LABEL


def require(ok):
    if not ok:
        raise day.IntegrityError('day support or identity mismatch')


@dataclass(frozen=True)
class Daily:
    rows: tuple
    counts: dict
    reason: str = None


def daily(meta, values, mask):
    """Recording means first, then equally weighted recordings per day."""
    n = len(meta)
    keep = np.asarray(mask)
    require(keep.shape == (n,) and (keep.dtype.kind == 'b' or not n))
    require(len(values) == n)
    keys, rec_owner, identities = set(), {}, {}
    groups = defaultdict(lambda: defaultdict(list))
    invalid = False
    for i, m in enumerate(meta):
        k, rec = m['key'], m['recording']
        ident = (m['city'], m['day'], m['vehicle'], m['date'])
        require(k not in keys and bool(rec) and ident[0] in day.CITIES and bool(ident[1]))
        keys.add(k)
        require(rec_owner.setdefault(rec, ident) == ident)
        require(identities.setdefault(ident[1], ident) == ident)
        if keep[i]:
            x = values[i]
            if x is None or not isfinite(float(x)):
                invalid = True
            groups[ident][rec].append(x)
    counts = dict(windows=int(keep.sum()), recordings=sum(map(len,groups.values())), days=len(groups))
    if invalid:
        return Daily((), counts, 'nonfinite or absent supported value')
    rows = []
    for key, records in groups.items():
        means = [fsum(map(float, xs))/len(xs) for xs in records.values()]
        rows.append(Day(*key, fsum(means)/len(means)))
    return Daily(tuple(day.validated(rows)), counts)


def _rows(x):
    rows = day.validated(x.rows)
    n, r, d = (x.counts[k] for k in ('windows','recordings','days'))
    require(n >= r >= d == len(rows) and (d > 0 or n == 0))
    return rows


def _ident(rows):
    return tuple((x.city,x.identity,x.vehicle,x.date) for x in rows)


def _aligned(a, b):
    # A missing day is distinct from an identity conflict on a shared day.
    seen = {}
    for r in (*a,*b):
        meta = r.city, r.vehicle, r.date
        require(seen.setdefault(r.identity,meta) == meta)
    return _ident(a) == _ident(b)


def merge3(series):
    """Require common windows upstream. Keep each constituent support."""
    require(len(series)==3)
    if any(x is None for x in series):
        return Daily((), {}, 'missing seed')
    counts = dict(series[0].counts, by_seed=[x.counts for x in series])
    if any(x.reason for x in series):
        return Daily((), counts, next(x.reason for x in series if x.reason))
    rows = [_rows(x) for x in series]
    if not all(_aligned(rows[0],r) for r in rows[1:]):
        return Daily((), counts, 'missing required day')
    return Daily(tuple(day.shared_mean(rows)), counts)


def subtract(a, b):
    """E[H] minus E[H prime], each already reduced on its own support."""
    counts = dict(a.counts, left=a.counts, right=b.counts)
    if a.reason or b.reason:
        return Daily((), counts, a.reason or b.reason)
    x, y = _rows(a), _rows(b)
    if not _aligned(x,y):
        return Daily((), counts, 'missing required day')
    return Daily(tuple(Day(r.city,r.identity,r.vehicle,r.date,r.value-s.value)
                       for r,s in zip(x,y)),counts)


def bind(v2_bindings, series):
    """Borrow entries unchanged. Allocate only signatures absent from v2."""
    result = dict(v2_bindings)
    extra = {}
    for x in series:
        if x is None or (isinstance(x,Daily) and x.reason):
            continue
        rows = _rows(x) if isinstance(x, Daily) else day.validated(x)
        if rows:
            sig = day.signature(rows)
            if sig not in result:
                extra.setdefault(sig, rows)
    if extra:
        result.update(v2.allocate(extra.values()))
    return MappingProxyType(result)


def _check_indices(bundle):
    h = sha256()
    h.update(b"stratified-bootstrap-index-v1\0PCG64\0")
    h.update(str(bundle.seed).encode("ascii")+b"\0"+str(bundle.replicates).encode("ascii")+b"\0")
    for city in bundle.cities:
        ix = bundle.indices[city]
        size = ix.shape[1]
        require(0 <= ix.min() and ix.max() < size)
        h.update(city.encode("utf-8")+b"\0"+str(size).encode("ascii")+b"\0")
        h.update(ix.tobytes(order='C'))
    require(bundle.sha256 == h.hexdigest())


def _student(rows, B, D, point, bindings):
    bundle = v2.check_bundle(rows, bindings)
    _check_indices(bundle)
    data = [dict(city=r.city,vehicle_day=r.identity,B=float(b),D=float(d))
            for r,b,d in zip(rows,B,D)]
    with np.errstate(divide='ignore', invalid='ignore'):
        raw = stat.analyze_effect(data, expected_cities=day.CITIES, replicates=day.REPLICATES,
                                  seed=day.SEED, bundle=bundle)
    require(np.isclose(raw['theta_hat'],point,rtol=1e-12,atol=1e-9))
    band = {k:raw[k] for k in ('usable','reasons','n_days','invalid_bootstrap_replicates')}
    band['index_sha256'] = bundle.sha256
    if raw['usable']:
        band.update(low=raw['ci_low'],high=raw['ci_high'],se=raw['se'])
    return band


def _band(fn,*args):
    try:
        z = fn(*args)
        if z['usable'] and not all(isfinite(z[k]) for k in ('low','high','se')):
            return v2.unavailable('nonfinite band')
        return z
    except Exception as exc:
        return dict(**v2.unavailable('band failure'),error_info=v2.failure(exc))


def effect(D, bindings, B=None, *, required=None, bands=True):
    """One signed mean or ratio of day means. No implicit day intersection."""
    support = dict(D=D.counts, B=D.counts if B is None else B.counts,
                   required=None if required is None else required.counts)
    def missing(why):
        return dict(**v2.absent(why),reason=why,support=support)
    for x in (D,B,required):
        if x is not None and x.reason:
            return missing(x.reason)
        if x is not None and any(not isfinite(r.value) for r in x.rows):
            return missing('nonfinite daily value')
    rows = _rows(D)
    base = rows if B is None else _rows(B)
    if required is not None:
        days = _rows(required)
        if not _aligned(days,rows) or not _aligned(days,base):
            return missing('missing required day')
    if not rows or not base:
        return missing('no support')
    if not _aligned(rows,base):
        return missing('missing required day')
    d = np.array([r.value for r in rows],dtype=float)
    b = np.ones(len(rows)) if B is None else np.array([r.value for r in base],dtype=float)
    require(np.all(b >= 0))
    den = fsum(b)
    if den == 0:
        return missing('zero denominator')
    point = fsum(d)/den
    if not isfinite(point):
        return missing('nonfinite point')
    out = dict(label=LABEL,point=point,reason=None,support=support,
               D_mean=fsum(d)/len(rows),B_mean=den/len(rows))
    if bands:
        out['day'] = _band(_student,rows,b,d,point,bindings)
        out['cluster'] = _band(v2.cluster,rows,b,d,point)
    else:
        out.update(day=v2.unavailable('point only'),cluster=v2.unavailable('point only'))
    return out
