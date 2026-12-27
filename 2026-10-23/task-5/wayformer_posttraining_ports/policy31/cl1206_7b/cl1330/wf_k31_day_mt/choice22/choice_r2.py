"""Optional private aggregate. Invoke only after the original successful commit,
in the same authorized process while the original Host remains alive.
No reader, output writer, routing decision, retry or global random stream."""
from collections import defaultdict
from math import fsum, isfinite, isclose
import numpy as np

NAMES = ('B_S', 'D_I', 'G_U')
FIELDS = ('key', 'city', 'vehicle_day', 'vehicle', 'date', 'recording')


def require(ok):
    if not ok:
        raise ValueError('invalid aligned support')


def grouping(m, systems):
    rows = m.rows[systems[0]]
    require(m.complete and m.next == m.n == len(rows) == len(m.keys))
    require(tuple(m.packages) == systems and len(set(m.keys)) == m.n)
    require(m.coverage['totals']['qualified'] == m.n)
    g = defaultdict(lambda: defaultdict(list))
    meta, recs = {}, {}
    for i, r in enumerate(rows):
        require(r['key'] == m.keys[i])
        uid = r['city'], r['vehicle_day']
        pair = r['vehicle'], r['date']
        rec = r['recording']
        require(all((*uid, *pair, rec)))
        require(meta.setdefault(uid, pair) == pair and recs.setdefault(rec, uid) == uid)
        g[uid][rec].append(i)
    return [(uid + meta[uid], tuple(rs.values())) for uid, rs in g.items()]


def daily(groups, day, values):
    def avg(seq):
        return fsum(seq) / len(seq)
    return day.validated([day.Day(*key, avg([avg([values[i] for i in js]) for js in recs]))
                          for key, recs in groups])


def mean(days):
    return fsum(r.value for r in days) / len(days) if days else None


def flags(m, s, systems):
    rows = m.rows[s]
    require(len(rows) == m.n)
    pp = m.packages[s]['private']
    a, f = (np.asarray(pp[k]['acted']) for k in ('S', 'N6'))
    for z in (a, f):
        require(z.shape == (m.n,) and z.dtype.kind == 'b')
    for i, (r, base) in enumerate(zip(rows, m.rows[systems[0]])):
        require(all(r[k] == base[k] for k in FIELDS))
        require(type(r['s_acted']) is bool and r['s_acted'] == a[i])
        require(r['L'] > 0 or not (a[i] or f[i]))
    return a, f


def one(m, s, systems, day, groups):
    a, f = flags(m, s, systems)
    masks = {'U': a & ~f, 'I': a & f, 'Z': ~a & f}
    support = {k: daily(groups, day, z) for k, z in masks.items()}
    v = m.data[s]
    c, p, n = (np.asarray(v[k]) for k in ('C-med', 'S', 'N6'))
    require(all(x.shape == (m.n,) and x.dtype.kind == 'f' for x in (c, p, n)))
    require(len(m.issues[s]) == m.n)
    ok = np.fromiter((reason is None for reason in m.issues[s]), bool, m.n)
    finite = ok & np.isfinite(c) & np.isfinite(p) & np.isfinite(n)
    require(np.all(c[finite & ~a] == p[finite & ~a]))
    require(np.all(c[finite & ~f] == n[finite & ~f]))
    x, y = c - p, c - n
    def effect(z, values):
        if not np.all(ok[z] & np.isfinite(values[z])):
            return None
        return daily(groups, day, np.where(z, values, 0.0))
    u, i, z = masks.values()
    vals = dict(B_S=effect(u, x), D_I=effect(i, x-y), G_U=effect(u, np.abs(x)))
    if finite.all() and m.n:
        w2 = mean(daily(groups, day, n-p))
        o = mean(effect(z, -y))
        require(isclose(w2, fsum([mean(vals['B_S']), mean(vals['D_I']), o]),
                        abs_tol=1.e-9, rel_tol=1.e-12))
    return vals, masks, support


def summary(m, adapter):
    day, stat, pa = adapter.day, adapter.stat, adapter.pa
    systems = day.SYSTEMS
    groups = grouping(m, systems)
    raw = {}
    for s in systems:
        try:
            raw[s] = one(m, s, systems, day, groups)
        except (ValueError, TypeError, KeyError, IndexError, ArithmeticError):
            raw[s] = None
    if all(raw.values()):
        means = {k: day.shared_mean([raw[s][0][k] for s in systems]) for k in NAMES}
        hits = {k: np.add.reduce([raw[s][1][k] for s in systems], dtype=np.int8)
                for k in ('U','I','Z')}
        weights = {k: day.shared_mean([raw[s][2][k] for s in systems]) for k in hits}
        raw['average'] = means, hits, weights
    else:
        raw['average'] = None
    # Every estimable series uses the full ordered day population. Allocation
    # creates its own PCG64 stream, shared across the three systems and mean.
    bundles = day.allocate((r[0]['D_I'] for r in raw.values() if r), stat)
    result = {}
    for s, data in raw.items():
        k = str(s)
        if not data or not groups:
            result[k] = dict(status='unavailable', reason='invalid gate or support' if groups else 'empty population')
            continue
        values, hits, weights = data
        coverage = {arm: dict(windows=int(np.count_nonzero(hit)),
                              system_windows=int(hit.sum()),
                              days=sum(d.value > 0 for d in weights[arm]),
                              population_weight=mean(weights[arm])) for arm, hit in hits.items()}
        points = {key: mean(values[key]) for key in NAMES}
        if points['B_S'] is not None:
            require(abs(points['B_S']) <= points['G_U'] + 1.e-9)
        di = values['D_I']
        bands = dict(reference_mm=0, direction=None)
        if not coverage['I']['windows']:
            bands['reason'] = 'no common action support'
        elif not di:
            bands['reason'] = 'missing required loss'
        else:
            d = day.call(di, stat, bundles[day.signature(di)])
            c = pa.two_way(di)
            bands.update(day=d, cluster=c)
            if d['usable'] and c['usable']:
                if min(d['low'], c['low']) > 0:
                    bands['direction'] = 'positive'
                elif max(d['high'], c['high']) < 0:
                    bands['direction'] = 'negative'
        result[k] = dict(status='ok' if all(values.values()) else 'missing required loss',
                         points_mm=points, coverage=coverage, D_I_vs_zero=bands)
    return dict(label='Exploratory nominal 98.75%, unvalidated for this contrast; motivated by prior AutoBot results',
                windows=m.n, days=len(groups), pooled_counts='unique windows and days with any hit; system_windows counts all system hits',
                results=result)


def after_commit(host, adapter):
    """Only the caller with a confirmed main receipt invokes this function."""
    try:
        require(host.spent and host.main.complete and host.main.blocked)
        with np.errstate(over='ignore', invalid='ignore'):
            return summary(host.main, adapter)
    except Exception:
        return dict(status='unavailable', reason='supplement unavailable')


def complete(host, commit_or_raise, predictions, after_host22, adapter):
    primary = after_host22.complete(host, commit_or_raise, predictions)
    return primary, after_commit(host, adapter)
