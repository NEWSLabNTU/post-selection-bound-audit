"""Second calculation in the authorized process from the same read-only arrays.
No file access, reference to first-pass intermediates or scalar debug output.
"""
import math
import numpy as np


def require(ok):
    if not ok:
        raise ValueError('HOLD')


def middle(a):
    b = np.sort(a, axis=0)
    l, r = (len(b)-1)//2, len(b)//2
    return b[l] if l == r else (b[l] + b[r]) / 2


def mode(values):
    seq = sorted(map(float, values))
    while len(seq) > 2:
        w = len(seq) - len(seq)//2
        j = min(range(len(seq)-w+1), key=lambda k: seq[k+w-1] - seq[k])
        seq = seq[j:j+w]
    return sum(seq) / len(seq)


def quantile(seq, k):
    at = (len(seq)-1) * (k/10.0)
    lo, hi = math.floor(at), math.ceil(at)
    frac = at - lo
    x, y = seq[lo], seq[hi]
    # End-point interpolation in the same direction as NumPy's linear method.
    return x + (y-x)*frac if frac < 0.5 else y - (y-x)*(1-frac)


def verify(r, result):
    speeds = r['v0']
    fast = sorted(float(x) for x in speeds if x >= 0.5)
    cuts = [quantile(fast, k) for k in range(1, 10)]
    groups = [[] for _ in range(10)]
    cells = {'P3_'+str(k)+suffix: [] for k in range(3) for suffix in ('','_a0','_a1','_a2')}
    missing = 0
    for i, (v, a) in enumerate(zip(speeds, r['a0'])):
        if v >= 0.5:
            groups[sum(x <= v for x in cuts)].append(i)
        p = 0 if v < 0.5 else 1 if v < 5 else 2
        key = 'P3_'+str(p)
        cells[key].append(i)
        z = -1 if math.isnan(a) else 0 if a < -0.5 else 2 if a > 0.5 else 1
        require(p == r['tier_p3'][i] and z == r['a0_tier'][i])
        if z == -1:
            missing += 1
        else:
            cells[key+'_a'+str(z)].append(i)
    require(tuple(result) == (20261006,20261007,20261008))
    for seed, (q, values, counts, profile) in result.items():
        require(np.array_equal(q, cuts) and np.array_equal(counts, list(map(len, groups))))
        top = r['e_%d' % seed]
        for k, indices in enumerate(groups):
            require(len(indices) >= 5 and np.array_equal(middle(top[indices]), values[k]))
        ref = {}
        for name, ids in cells.items():
            out = ref[name] = {'n': len(ids)}
            if len(ids) < 5:
                continue
            for tag, a in [('top1',top), ('mix',r['e_mix_%d'%seed]), ('u',r['u']), ('cv',r['u'])]:
                out[tag] = {}
                for sec in range(1,4):
                    x = a[ids,10*sec-1,0]
                    if tag == 'cv':
                        x = np.negative(x)
                    point = dict(mean=float(np.sum(x, dtype=np.float64)/len(x)), median=float(middle(x)))
                    if tag == 'u':
                        point['hsm'] = mode(x)
                    out[tag][str(sec)] = point
        require(profile == {'cells':ref, 'a0_unavailable':missing})
