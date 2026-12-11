"""CL286 analysis (spec v0.3 section 7): draw scoring, reduce_draws, paired_ratios, T / R / S and the reading rules.

Everything here is label-free code; truth only enters through score_draws' arguments in the truth stage.
  - M(x): three-level day-equal mean = cl152_desc.agg (ego_scorer.aggregate), window -> recording -> vehicle-day.
  - mean bands: cl152_desc.band (stat_inference.analyze_effect, nominal 98.75 %), called directly.
  - ratio bands: one stat_inference.make_index_bundle (default seed 20261021, 10,000 replicates) over the city strata;
    days ordered inside a city as analyze_effect does (UTF-8 of city, then of vehicle_day); every numerator and
    denominator of one replicate uses the same index table, multiplicities kept; percentile band
    numpy.quantile linear at 0.00625 / 0.99375; any replicate with a zero denominator -> that band NA.
"""
import math

import numpy as np

PCT = (0.00625, 0.99375)
N_ALIGNED = 32          # candidate-count aligned version: r = 0..31 per slot (N1) / q < 14 * 32 (N1b), L_w >= 32
A_S0 = 0


# ------------------------------------------------------------------------------------------------ per window
def score_draws(ES, formal_arrays, noise_arrays, gt, mask):
    """(J0, g) with J0 = Top-1 ADE (mm) of the seed's formal S0 and g_j = J0 - J(draw j); None if not scorable.

    Same scorer path as cl131.scoring.score_window: first 30 frames all valid, ES.multimodal_metrics top1_ade."""
    m30 = np.asarray(mask)[:30]
    if not np.all(m30.astype(bool)):
        return None
    kind = formal_arrays['a_type']
    s0 = np.flatnonzero(kind == A_S0)
    if len(s0) != 1:
        raise ValueError('formal shard has %d S0 rows' % len(s0))
    s0 = int(s0[0])
    if int(np.argmax(formal_arrays['probs'][s0])) != int(formal_arrays['top1'][s0]):
        raise ValueError('formal S0 Top-1 differs from argmax')
    J0 = ES.multimodal_metrics(formal_arrays['traj'][s0][..., :2], formal_arrays['probs'][s0], gt, m30)['top1_ade']
    n = len(noise_arrays['probs'])
    if not np.array_equal(np.argmax(noise_arrays['probs'], axis=-1).astype(np.int16), noise_arrays['top1']):
        raise ValueError('stored draw Top-1 differs from argmax')
    g = np.empty(n, dtype=np.float64)
    for j in range(n):
        g[j] = J0 - ES.multimodal_metrics(noise_arrays['traj'][j][..., :2], noise_arrays['probs'][j], gt, m30)['top1_ade']
    return J0, g


def aligned_mask(method, k, Lw, n=N_ALIGNED):
    """Draws of the candidate-count aligned version (only defined for L_w >= n): N1 r < n for every slot o;
    N1b the first k * n draws of the window's sequence."""
    if Lw < n:
        return None
    q = np.arange(k * Lw)
    if method == 'N1':
        return (q % Lw) < n
    if method == 'N1b':
        return q < k * n
    raise ValueError(method)


def reduce_draws(g, method, k, Lw):
    """Per window: P = max(0, max g), signed mean, worst loss max(0, -min g), aligned P32 (None outside L_w >= 32).

    L_w = 0 (no draws): P = mean = worst = 0 (zero extension, registration section 1 item 6)."""
    if Lw == 0:
        return {'P': 0.0, 'mean': 0.0, 'worst': 0.0, 'P32': None, 'n': 0}
    g = np.asarray(g, dtype=np.float64)
    if len(g) != k * Lw:
        raise ValueError('window has %d draws, expected %d' % (len(g), k * Lw))
    m = aligned_mask(method, k, Lw)
    return {'P': max(0.0, float(g.max())), 'mean': math.fsum(g.tolist()) / len(g), 'worst': max(0.0, -float(g.min())),
            'P32': None if m is None else max(0.0, float(g[m].max())), 'n': int(len(g))}


# ------------------------------------------------------------------------------------------------ day means
def M(D152, ES, rows, field):
    """Day-equal three-level mean over `rows` (dicts with window_id, vehicle_day, recording_id, field)."""
    return D152.agg(ES, rows, field)


def mean_band(D152, SI, agg, city):
    return D152.band(SI, agg, city)


def utf8(s):
    return str(s).encode('utf-8')


class DayBundle:
    """One stratified day resampling shared by every ratio of one seed (or one target seed)."""

    def __init__(self, SI, city_of_day, days, bundle=None):
        self.days = sorted(set(days), key=utf8)
        by_city = {}
        for d in self.days:
            by_city.setdefault(city_of_day[d], []).append(d)
        self.city_days = {c: sorted(v, key=utf8) for c, v in by_city.items()}
        sizes = {c: len(v) for c, v in self.city_days.items()}
        self.bundle = SI.make_index_bundle(sizes) if bundle is None else bundle
        if set(self.bundle.cities) != set(sizes):
            raise ValueError('index bundle cities differ from the day table')
        for c in self.bundle.cities:
            if self.bundle.indices[c].shape[1] != sizes[c]:
                raise ValueError('index bundle size differs for %s' % c)
        self.N = len(self.days)
        self.replicates = self.bundle.indices[self.bundle.cities[0]].shape[0]

    def replicate_means(self, day_values):
        """M*(x) for every replicate: sum over cities of (n_c / N) * mean of the drawn days (multiplicities kept)."""
        if set(day_values) != set(self.days):
            raise ValueError('quantity is not on the bundle day set')
        out = np.zeros(self.replicates, dtype=np.float64)
        for c in self.bundle.cities:
            v = np.array([day_values[d] for d in self.city_days[c]], dtype=np.float64)
            out += (len(v) / self.N) * np.mean(v[self.bundle.indices[c]], axis=1)
        return out


def _band(x):
    if x is None or np.any(~np.isfinite(x)):
        return None
    lo, hi = np.quantile(x, PCT)
    return float(lo), float(hi)


def paired_ratios(num, den, db):
    """Point M(num) / M(den) from the two aggregates; replicate ratios on db; NaN marks a zero replicate denominator."""
    p = None if den['total'] == 0 else num['total'] / den['total']
    ns, ds = db.replicate_means(num['days']), db.replicate_means(den['days'])
    with np.errstate(divide='ignore', invalid='ignore'):
        rs = np.where(ds == 0, np.nan, ns / np.where(ds == 0, 1.0, ds))
    return {'point': p, 'star': rs, 'band': _band(rs), 'zero_den_replicates': int(np.sum(ds == 0)),
            'num_point': num['total'], 'den_point': den['total']}


def trs(in1, in2, rt):
    """T = mean of the two inbound ratios, R = retest ratio, S = (R - T) / (1 - T); each NA on its own causes."""
    T = None if in1['point'] is None or in2['point'] is None else (in1['point'] + in2['point']) / 2.0
    R = rt['point']
    S = None if T is None or R is None or T == 1 else (R - T) / (1.0 - T)
    Ts = (in1['star'] + in2['star']) / 2.0
    Rs = rt['star']
    with np.errstate(divide='ignore', invalid='ignore'):
        Ss = np.where(Ts == 1, np.nan, (Rs - Ts) / np.where(Ts == 1, 1.0, 1.0 - Ts))
    return {'T': T, 'R': R, 'S': S, 'R_minus_T': None if T is None or R is None else R - T,
            'one_minus_R': None if R is None else 1.0 - R,
            'T_band': _band(Ts), 'R_band': _band(Rs), 'S_band': _band(Ss), 'star': {'T': Ts, 'R': Rs, 'S': Ss}}


# ------------------------------------------------------------------------------------------------ readings (section 5)
def read_n1(rho_bands):
    """rho_bands[method][seed] = (l, u) or None (NA) at 0.1 m.  Returns (rule, detail) of the first rule that holds."""
    seeds = sorted({s for m in rho_bands.values() for s in m})
    hit = [m for m in ('N1', 'N1b') if all(rho_bands[m].get(s) is not None and rho_bands[m][s][0] > 0.50 for s in seeds)]
    if hit:
        return 'N1-1', hit
    if all(rho_bands[m].get(s) is not None and rho_bands[m][s][1] <= 0.20 for m in ('N1', 'N1b') for s in seeds):
        return 'N1-2', None
    return 'N1-3', None


def read_n2(V_ok, R_points, S_bands):
    """R_points[seed] = {0.01: R or None, 0.1: R or None}; S_bands[seed] = (l, u) or None at 0.1 m."""
    seeds = sorted(S_bands)
    bad = [s for s in seeds if R_points[s].get(0.01) is None or R_points[s].get(0.1) is None
           or not R_points[s][0.01] >= R_points[s][0.1]]
    if not V_ok or bad:
        return 'N2-0', {'V_ok': bool(V_ok), 'monotone_failed_or_NA': bad}
    neg = [s for s in seeds if S_bands[s] is not None and S_bands[s][1] < 0]
    if neg:
        return 'N2-1', neg
    ok = lambda f: all(S_bands[s] is not None and f(*S_bands[s]) for s in seeds)
    if ok(lambda l, u: l >= 0.80):
        return 'N2-2', None
    if ok(lambda l, u: l >= 0.50):
        return 'N2-3', None
    if ok(lambda l, u: l <= 0 and u <= 0.20):
        return 'N2-4', None
    return 'N2-5', None
