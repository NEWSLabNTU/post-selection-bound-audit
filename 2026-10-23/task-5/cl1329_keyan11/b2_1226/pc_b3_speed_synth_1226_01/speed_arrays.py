"""B3 stationary contrast, in-memory array candidate. No readers or draw generation."""
from hashlib import sha256
import numpy as np

ARMS = ('S', 'CG', 'C', 'N6')
SEEDS = ('20261006', '20261007', '20261008')
TOL_MM = 1e-3


def need(ok, tag):
    if not ok:
        raise ValueError(tag)


def design(speed, fold, replaceable):
    """Mock of the published B3 ten-layer recipe. No gain, gate or target argument."""
    v, f, r = map(np.asarray, (speed, fold, replaceable))
    need(v.ndim == 1 and v.shape == f.shape == r.shape, 'shape')
    need(v.dtype.kind in 'fiu' and np.isfinite(v).all() and (v >= 0).all(), 'speed')
    need(f.dtype.kind in 'iu' and set(f.tolist()) == set(range(5)), 'fold')
    need(r.dtype.kind == 'b', 'replaceable')
    v = v.astype(np.float64)
    cuts, layers = [], np.empty(len(f), dtype=int)
    for a in range(5):
        use = (f != a) & r
        need(use.any(), 'cut support')
        c = np.quantile(v[use], [k / 10 for k in range(1, 10)], method='linear')
        cuts.append(c)
        layers[f == a] = np.searchsorted(c, v[f == a], side='right')
    return np.array(cuts), layers, {'P10': layers < 3, 'fixed': v < 0.05}


def seed_means(model, keys, rows):
    """rows must be independently bound in canonical order before use."""
    need(model in ('AutoBot', 'NDPNet'), 'model')
    need(len(set(keys)) == len(keys), 'keys')
    need(tuple(r['seed'] for r in rows) == SEEDS, 'seed')
    cols = {arm: [] for arm in ARMS}
    for r in rows:
        need(tuple(r['keys']) == tuple(keys) and r['model'] == model, 'order')
        need(r['usable'] is True, 'eligibility unconfirmed')
        need(r['unit'] == 'mm' and r['basis'] == 'S0 totals', 'unit')
        def column(k):
            v = np.asarray(r[k])
            need(v.shape == (len(keys),) and v.dtype.kind in 'fiu' and np.isfinite(v).all(), k)
            return v.astype(np.float64)
        base = column('B')
        inc = {arm: column(arm) - base for arm in ARMS}
        need(all(np.isfinite(x).all() for x in inc.values()), 'increment')
        for name, value in [('W1', inc['S']), ('W4', inc['N6'])]:
            need(np.max(np.abs(value - column(name))) <= TOL_MM, name)
        d = inc['S'] - inc['N6']
        if model == 'NDPNet':
            need('W2' in r, 'W2 missing')
            anchor = column('W2')
        else:
            # AutoBot's previous route derives W2 from the two stored increments.
            anchor = column('W1') - column('W4')
        need(np.max(np.abs(d - anchor)) <= TOL_MM, 'W2')
        for arm in ARMS:
            cols[arm].append(inc[arm])
    return np.column_stack([np.mean(cols[k], axis=0) for k in ARMS])


def true_bits(bits, source, reference):
    """Optional comparison for a separately evidenced original bit. Never infer from gain."""
    if source is None and bits is None and reference is None:
        return None
    need(source == 'original' and bits is not None and reference is not None, 'flag source')
    actual, ref = map(np.asarray, (bits, reference))
    need(actual.dtype.kind == ref.dtype.kind == 'b' and actual.ndim == 2
         and actual.shape[0] == 3 and np.array_equal(actual, ref), 'flag')
    return actual.copy()


def panel(x, low, indices):
    """Point row first, then same ordered draw rows. No pooling across seeds."""
    s, cg, c, _ = x.T
    gain = s - cg
    fallback = np.where(low[:, None], 0., x[:, [1, 2]])
    residual = s[:, None] - fallback
    columns = np.column_stack([low, ~low, low[:, None] * x, (~low)[:, None] * x,
                               low * gain, (~low) * gain, gain, residual])
    n = len(x)
    out = [columns.sum(axis=0, keepdims=True)]
    for i in range(0, len(indices), 128):
        block = indices[i:i+128]
        out.append(columns[block].sum(axis=1))
    totals = np.vstack(out)
    a, b = totals[:, 0], totals[:, 1]
    need(np.all(a + b == n), 'partition')
    def means(sums, count):
        return np.divide(sums, count[:, None], out=np.full_like(sums, np.nan),
                         where=count[:, None] > 0)
    lo, hi = means(totals[:, 2:6], a), means(totals[:, 6:10], b)
    groups = means(totals[:, 10:11], a)[:, 0], means(totals[:, 11:12], b)[:, 0]
    d0, d1 = groups
    out = {'n0': a.astype(int), 'n1': b.astype(int), 'D0': d0, 'D1': d1,
           'H': d0 - d1, 'contrib0': totals[:, 10]/n, 'contrib1': totals[:, 11]/n,
           'all': totals[:, 12]/n, 'R_CG': totals[:, 13]/n, 'R_C': totals[:, 14]/n}
    for k, arm in enumerate(ARMS):
        out[arm+'0'], out[arm+'1'] = lo[:, k], hi[:, k]
    # Sums also define the weighted identity when one group's conditional mean is missing.
    for label, z, w in [('contributions', out['contrib0']+out['contrib1'], out['all']),
                        ('CG fallback', (totals[:, 2]+totals[:, 11])/n, out['R_CG']),
                        ('C fallback', (totals[:, 2]+totals[:, 6]-totals[:, 8])/n, out['R_C'])]:
        need(np.all(np.abs(z-w) <= 1e-9*np.maximum(1., np.abs(w))), label)
    bands = {}
    for key, col in out.items():
        if key not in ('n0', 'n1'):
            d = col[1:]
            bands[key] = (np.quantile(d, [0.025, 0.975], method='linear')
                          if np.isfinite(d).all() else None)
    return {'fallback': fallback, 'residual': residual, 'rows': out, 'bands': bands}


def reduce_arrays(model, keys, speed, fold, replaceable, rows, draws, draw_sha):
    """Only normalized copies. Caller must separately bind the window order and draw identity."""
    need(len(speed) == len(keys), 'key count')
    z = np.asarray(draws)
    need(z.ndim == 2 and z.shape[1] == len(keys) and len(z) > 0 and z.dtype.kind in 'iu'
         and (z >= 0).all() and (z < len(keys)).all(), 'draw shape')
    need(sha256(np.ascontiguousarray(z, dtype='<i8').tobytes()).hexdigest() == draw_sha, 'draw identity')
    cuts, layers, masks = design(speed, fold, replaceable)
    x = seed_means(model, keys, rows)
    return cuts, layers, x, {key: panel(x, mask, z) for key, mask in masks.items()}
