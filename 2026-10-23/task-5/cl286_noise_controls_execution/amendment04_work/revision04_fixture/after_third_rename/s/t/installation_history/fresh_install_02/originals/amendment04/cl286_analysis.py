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


# Frozen roster and paper language, Addendum 03.
SEEDS = ('20261006', '20261007', '20261008')
METHODS = ('N1', 'N1b')
EPS = (0.01, 0.1)
HIGH = "For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits)."
QUALIFICATION = "If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count."
LOW = "With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits)."
NEG_S = "For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation."
NEG_PRIME = "For checkpoint {B} at 0.1 m, the nominal 98.75% band for S′ has an upper limit below zero; this comparison indicates R below T′ and requires investigation."
RETAIN_80 = "At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation."
RETAIN_HALF = "At the nominal 98.75% lower limits, each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation."
NEAR_ZERO = "Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale."


def finite(value):
    return value is not None and math.isfinite(value)


def valid_band(band):
    return band is not None and len(band) == 2 and all(finite(x) for x in band) and band[0] <= band[1]


def read_n1(rho_bands):
    bands = [[rho_bands.get(m, {}).get(s) for s in SEEDS] for m in METHODS]
    if not all(valid_band(b) for group in bands for b in group):
        return 'N1-3', None
    high = [m for m, group in zip(METHODS, bands) if all(b[0] > 0.50 for b in group)]
    if high:
        return 'N1-1', high
    if all(b[1] <= 0.20 for group in bands for b in group):
        return 'N1-2', None
    return 'N1-3', None


def read_n2(V_ok, R_points, S_bands, prime_bands):
    bad = []
    for seed in SEEDS:
        early, late = (R_points.get(seed, {}).get(e) for e in EPS)
        if not (finite(early) and finite(late) and early >= late):
            bad.append(seed)
    if not V_ok or bad:
        return 'N2-0', {'V_ok': bool(V_ok), 'monotone_failed_or_NA': bad}
    bands = [(s, label, group.get(s)) for s in SEEDS for label, group in [('S', S_bands), ('S′', prime_bands)]]
    negative = [(s, label) for s, label, b in bands if valid_band(b) and b[1] < 0]
    if negative:
        return 'N2-1', negative
    if all(valid_band(b) for _, _, b in bands):
        limits = [b for _, _, b in bands]
        if all(l >= 0.80 for l, u in limits):
            return 'N2-2', None
        if all(l >= 0.50 for l, u in limits):
            return 'N2-3', None
        if all(l <= 0 <= u <= 0.20 for l, u in limits):
            return 'N2-4', None
    return 'N2-5', None


def sentences(decision):
    rule, detail = decision
    if rule == 'N1-1':
        labels = {'N1': 'single-object', 'N1b': 'all-object'}
        lines = [HIGH.replace('[single-object / all-object]', labels[m]) for m in detail]
        return lines + ([QUALIFICATION] if detail == ['N1b'] else [])
    if rule == 'N2-1':
        return [(NEG_S if label == 'S' else NEG_PRIME).format(B=s) for s, label in detail]
    return {'N1-2': [LOW], 'N2-2': [RETAIN_80], 'N2-3': [RETAIN_HALF], 'N2-4': [NEAR_ZERO]}.get(rule, [])


def number(value):
    if value in ('', None):
        return None
    x = float(value)
    return x if math.isfinite(x) else None


def keyed(rows, label):
    out = {}
    for row in rows:
        key = row['window_id']
        if not key or key in out:
            raise ValueError(f'{label}: missing or duplicate window_id {key!r}')
        out[key] = row
    if not out:
        raise ValueError(f'{label}: empty roster')
    return out


def check_roster(reference, rows, label):
    if rows.keys() != reference.keys():
        raise ValueError(f'{label}: window_id roster mismatch {min(rows.keys() ^ reference.keys())}')
    for wid, row in rows.items():
        for f in ('recording_id', 'vehicle_day', 'L_w'):
            if str(row[f]) != str(reference[wid][f]):
                raise ValueError(f'{label}: {wid} {f} differs')


def winner(row, side):
    word, headroom = row['a_' + side], number(row['H_' + side])
    if word == '' and headroom == 0:
        return None
    if not isinstance(word, str) or '|' not in word or headroom is None or headroom <= 0:
        raise ValueError(f"invalid a_{side} / H_{side} on {row['window_id']}")
    slot, candidate = word.split('|', 1)
    if not slot.isascii() or not slot.isdecimal() or str(int(slot)) != slot or not 1 <= int(slot) <= 14 or not candidate:
        raise ValueError(f'invalid winner {word!r}')
    return int(slot), candidate


def incoming_winner_gains(target, pairs, retest, windows, actions):
    """Join two other original winners, the original-target reference, and own B→B′ retest by identity."""
    reference = keyed(retest, 'retest')
    wrows = keyed(windows, 'target windows')
    check_roster(reference, wrows, 'target windows')
    sources = []
    for other in SEEDS:
        if other == target:
            continue
        pair = tuple(sorted((other, target)))
        source_side = 's' if other == pair[0] else 't'
        original = keyed(pairs[pair], str(pair))
        check_roster(reference, original, str(pair))
        sources.append((source_side, original))
    result, required = {}, {}
    for wid, rt in reference.items():
        H, Hp = number(rt['H_s']), number(rt['H_t'])
        if Hp != number(wrows[wid]['H_w_mm']):
            raise ValueError(f'{wid}: perturbed target H differs')
        row = {k: rt[k] for k in ('window_id', 'vehicle_day', 'recording_id')}
        row.update(H=H, Hp=Hp, own=number(rt['g_st']))
        required[wid] = {}
        for i, (side, original) in enumerate(sources):
            orig = original[wid]
            dest = 't' if side == 's' else 's'
            if number(orig['H_' + dest]) != H:
                raise ValueError(f'{wid}: original target H differs')
            row[f'old{i}'] = number(orig['g_' + side + dest])
            key = winner(orig, side)
            if key is None:
                row[f'new{i}'] = 0.0
            else:
                required[wid].setdefault(key, []).append(f'new{i}')
        result[wid] = row
    found = set()
    for act in actions:
        wid = act['window_id']
        if wid not in reference:
            raise ValueError(f'{wid}: unexpected target action window')
        if int(act['a_type']) != 2:
            continue
        key = int(act['o_slot']), act['i_id']
        if key not in required[wid]:
            continue
        if (wid, key) in found:
            raise ValueError(f'{wid}: duplicate target action {key}')
        found.add((wid, key))
        gain = number(act['D_mm'])
        for name in required[wid][key]:
            result[wid][name] = gain
    for wid, keys in required.items():
        for key in keys:
            if (wid, key) not in found:
                raise ValueError(f'{wid}: missing target action {key}')
    return list(result.values())


def summarize_n2_target(D, ES, db, rows, epsilon):
    def ratio(n, d):
        if any(r[n] is None or r[d] is None for r in rows):
            return {'point': None, 'star': np.full(db.replicates, np.nan), 'band': None}
        return paired_ratios(M(D, ES, rows, n), M(D, ES, rows, d), db)

    rt = ratio('own', 'Hp')
    prime = trs(ratio('new0', 'Hp'), ratio('new1', 'Hp'), rt)
    head = None
    if all(r['H'] is not None and r['Hp'] is not None for r in rows):
        h = M(D, ES, rows, 'H')['total']
        head = M(D, ES, rows, 'Hp')['total'] / h if h else None
    original = None
    if epsilon == 0.1:
        original = trs(ratio('old0', 'H'), ratio('old1', 'H'), rt)
    return prime, original, head


def estimate(point, band=None, point_only=False):
    if point_only:
        return {'point': point, 'status': 'available' if finite(point) else 'undefined denominator or missing input'}
    return {'point': point, 'band': band, 'point_status': 'available' if finite(point) else 'undefined denominator or missing input',
            'band_status': 'nominal 98.75%' if valid_band(band) else 'unavailable: undefined input or replicate'}


def report_noise_controls(D, ES, db, pairs, shares, search, V_ok, provenance):
    """All files supplied by the authenticated caller are scored scalars or their metadata."""
    rp, sb, pb = {}, {}, {}
    n2 = {}
    for seed in SEEDS:
        rp[seed] = {}
        n2[seed] = {}
        for epsilon in EPS:
            data = shares[seed, epsilon]
            rows = incoming_winner_gains(seed, pairs, data['retest'], data['windows'], data['actions'])
            prime, orig, head = summarize_n2_target(D, ES, db, rows, epsilon)
            entry = {k: estimate(prime[name], prime[name + '_band']) for k, name in [('R', 'R'), ('T′', 'T'), ('S′', 'S')]}
            entry['H̄′/H̄'] = estimate(head, point_only=True)
            rp[seed][epsilon] = prime['R']
            if orig is not None:
                for name in ('T', 'S'):
                    entry[name] = estimate(orig[name], orig[name + '_band'])
                entry['1−R'] = orig['one_minus_R']
                entry['R−T'] = orig['R_minus_T']
                sb[seed], pb[seed] = orig['S_band'], prime['S_band']
            n2[seed][str(epsilon)] = entry
    rho = {m: {s: search.get(s, {}).get(m, {}).get('0.1', {}).get('rho', {}).get('band')
               for s in SEEDS} for m in METHODS}
    search_rule, retest_rule = read_n1(rho), read_n2(V_ok, rp, sb, pb)
    return {'search': search, 'retest': n2, 'source_identities': provenance, 'day_index_sha256': db.bundle.sha256,
            'search_rule': search_rule, 'retest_rule': retest_rule, 'search_sentences': sentences(search_rule),
            'retest_sentences': sentences(retest_rule)}
