"""Wayformer WOMD, training side only. Private in-memory calculations for review.
W lines 324-335, 409, 478-483. Rows retain WF-T order and equal mass.
"""
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
TIMES = (9, 19, 29)


def need(ok):
    if not ok:
        raise ValueError('HOLD')


def hsm(x):
    # CL254 §2. Ties go to the first (leftmost) shortest interval.
    y = np.sort(x, kind='stable')
    while len(y) > 2:
        half = (len(y) + 1) // 2
        i = int(np.argmin(y[half-1:] - y[:len(y)-half+1]))
        y = y[i:i+half]
    return float(y.mean())


def profile(v, t, e, mix, u):
    p = np.searchsorted([0.5, 5.0], v, side='right')
    cells = {}
    for speed in range(3):
        # Missing a0 remains in the P3 marginal, absent from the three joint cells.
        for accel in (None, 0, 1, 2):
            take = p == speed
            name = 'P3_%d' % speed
            if accel is not None:
                take &= (t == accel)
                name += '_a%d' % accel
            n = int(take.sum())
            cell = cells[name] = {'n': n}
            if n <= 4:
                continue
            for tag, a, sign in (('top1', e, 1), ('mix', mix, 1), ('cv', u, -1), ('u', u, 1)):
                points = cell[tag] = {}
                for second, index in enumerate(TIMES, 1):
                    x = sign * a[take, index, 0]
                    out = points[str(second)] = dict(mean=float(x.mean()), median=float(np.median(x)))
                    if tag == 'u':
                        out['hsm'] = hsm(x)
                    need(all(np.isfinite(val) for val in out.values()))
    return {'cells': cells, 'a0_unavailable': int((t == -1).sum())}


def produce(records):
    v, tier, u = records['v0'], records['a0_tier'], records['u']
    fast = v >= 0.5
    need(fast.any())
    # CL243 decile_cuts. Layer number is the count of cuts <= speed.
    cuts = np.quantile(v[fast], [k / 10.0 for k in range(1, 10)], method='linear')
    need(np.isfinite(cuts).all() and np.all(np.diff(cuts) >= 0))
    labels = np.searchsorted(cuts, v, side='right')
    rows = [np.flatnonzero(fast & (labels == k)) for k in range(10)]
    counts = np.array([len(g) for g in rows], dtype='int64')
    need(counts.min() >= 5 and counts.sum() == fast.sum())
    results = {}
    for seed in SEEDS:
        e = records['e_' + str(seed)]
        mix = records['e_mix_' + str(seed)]
        med = np.stack([np.median(e[g], axis=0) for g in rows])
        need(med.shape == (10, 30, 2) and np.isfinite(med).all())
        results[seed] = (cuts.copy(), med, counts.copy(), profile(v, tier, e, mix, u))
    return results
