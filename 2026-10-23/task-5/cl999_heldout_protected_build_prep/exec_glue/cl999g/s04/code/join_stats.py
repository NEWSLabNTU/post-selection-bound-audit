"""CL999G supplement 04: small statistics helpers of the label-join entry (pure functions, no file access).

Three-level means go through the bound cl162 core.agg3 (passed in as PC); everything here is arithmetic on arrays the
caller gives.  Registration sections cited per function (HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md).
"""

import math
from collections import Counter, defaultdict

import numpy as np

SHOW_W, SHOW_D = 30, 5
L_BANDS = (('L=1-26', 1, 26), ('L=27-52', 27, 52), ('L>=53', 53, 10 ** 9))
V_BANDS = (('v0<0.5', -math.inf, 0.5), ('0.5<=v0<5', 0.5, 5.0), ('v0>=5', 5.0, math.inf))
QPROBS = (0.2, 0.4, 0.6, 0.8)


class NA(Exception):
    """A registered quantity that is not available; the message is the reason."""


def shown(counts):
    """11.5: at least 30 windows and at least 5 vehicle-days (equality passes)."""
    return counts['windows'] >= SHOW_W and counts['days'] >= SHOW_D


def mean3(PC, dev, values, keep=None):
    """Three-level mean (window -> recording -> day, equal day weight) on keep; NaN mean on empty support.
    Raises NA when a kept value is non-finite (2.1: never dropped silently)."""
    values = np.asarray(values, dtype=np.float64)
    keep = np.ones(dev.n, dtype=bool) if keep is None else np.asarray(keep, dtype=bool)
    if not np.isfinite(values[keep]).all():
        raise NA('non-finite required value on the support')
    a = PC.agg3(dev, values, keep)
    return {'value': a['mean'] if a['n_days'] else None, 'windows': a['n_windows'], 'recordings': a['n_recordings'],
            'days': a['n_days'], '_days': a['day_values']}


def counts(dev, keep):
    keep = np.asarray(keep, dtype=bool)
    return {'windows': int(keep.sum()), 'recordings': len(set(dev.rec[keep].tolist())),
            'days': len(set(dev.day[keep].tolist()))}


def gated(q):
    """Point only when the support passes 11.5; otherwise counts only."""
    out = {k: q[k] for k in ('windows', 'recordings', 'days')}
    if q['value'] is None:
        out['value'] = None
        out['status'] = 'empty support'
    elif shown(q):
        out['value'] = q['value']
    else:
        out['status'] = 'counts only (fewer than 30 windows or 5 vehicle-days)'
    return out


def mean_of_three(entries, key='value'):
    """Arithmetic mean of three system values; None when any is missing or suppressed."""
    vals = [e.get(key) if isinstance(e, dict) else e for e in entries]
    if len(vals) != 3 or any(v is None or not math.isfinite(v) for v in vals):
        return None
    return math.fsum(vals) / 3.0


def quintile_cuts(PC, x):
    """11.4: window-equal Hyndman-Fan type 7 at 0.2/0.4/0.6/0.8 on the finite support; None when empty."""
    s = np.sort(np.asarray(x, dtype=np.float64))
    if len(s) == 0:
        return None
    return [PC.quantile7(s, p) for p in QPROBS]


def quintile_of(cuts, x):
    """Q1 x <= c1, Qk c(k-1) < x <= ck, Q5 x > c4 (ties to the lower class)."""
    return np.searchsorted(np.asarray(cuts, dtype=np.float64), np.asarray(x, dtype=np.float64), side='left') + 1


def l_band_index(L):
    L = np.asarray(L)
    return np.where(L > 0, np.searchsorted([26, 52], L, side='left'), -1)


def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind='mergesort')
    ranks = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


def spearman(x, y):
    """Average ranks; None with fewer than two pairs or a constant variable."""
    x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
    if len(x) < 2 or len(np.unique(x)) < 2 or len(np.unique(y)) < 2:
        return None
    rx, ry = avg_ranks(x), avg_ranks(y)
    rx -= rx.mean()
    ry -= ry.mean()
    den = math.sqrt(float(rx @ rx) * float(ry @ ry))
    return float(rx @ ry) / den if den > 0 else None


def rank_residual_corr(Ha, Hb, covariates, names):
    """11.7: regress rank(Ha) and rank(Hb) on intercept + ranks of the covariates (in order); drop constant columns and
    columns whose residual SS / centred SS <= 1e-10 against the kept columns; Pearson of the residuals when
    n >= p + 2, both responses non-constant and both residual variances positive."""
    n = len(Ha)
    ya, yb = avg_ranks(Ha), avg_ranks(Hb)
    cols, kept, dropped = [np.ones(n)], ['intercept'], []
    for name, c in zip(names, covariates):
        r = avg_ranks(c)
        centred = r - r.mean()
        css = float(centred @ centred)
        if css == 0.0:
            dropped.append((name, 'constant'))
            continue
        X = np.column_stack(cols)
        beta, *_ = np.linalg.lstsq(X, r, rcond=None)
        res = r - X @ beta
        if float(res @ res) / css <= 1e-10:
            dropped.append((name, 'collinear'))
            continue
        cols.append(r)
        kept.append(name)
    p = len(cols)
    out = {'n': n, 'p': p, 'kept_columns': kept, 'dropped_columns': dropped, 'value': None}
    if n < p + 2:
        out['reason'] = 'n < p + 2'
        return out
    if len(np.unique(ya)) < 2 or len(np.unique(yb)) < 2:
        out['reason'] = 'constant response'
        return out
    X = np.column_stack(cols)
    ra = ya - X @ np.linalg.lstsq(X, ya, rcond=None)[0]
    rb = yb - X @ np.linalg.lstsq(X, yb, rcond=None)[0]
    va, vb = float((ra - ra.mean()) @ (ra - ra.mean())), float((rb - rb.mean()) @ (rb - rb.mean()))
    if va <= 0 or vb <= 0:
        out['reason'] = 'zero residual variance'
        return out
    out['value'] = float((ra - ra.mean()) @ (rb - rb.mean())) / math.sqrt(va * vb)
    return out


def support_weights(dev, keep):
    """1.2 three-level window weights re-derived on the support keep (7.2): 1 / (days * recs of day * wins of rec)."""
    keep = np.asarray(keep, dtype=bool)
    idx = np.flatnonzero(keep)
    w = np.zeros(dev.n)
    if not len(idx):
        return w
    wins = Counter(dev.rec[idx].tolist())
    recs = defaultdict(set)
    for e in idx:
        recs[int(dev.day[e])].add(int(dev.rec[e]))
    n_days = len(recs)
    for e in idx:
        w[e] = 1.0 / (n_days * len(recs[int(dev.day[e])]) * wins[int(dev.rec[e])])
    return w


def weighted_auc(score, label, weight):
    """7.2: sum over (acted, abstained) pairs of w_i w_j [s_i > s_j] + 0.5 [s_i == s_j], over W_pos * W_neg."""
    score, label, weight = (np.asarray(score, dtype=np.float64), np.asarray(label, dtype=bool),
                            np.asarray(weight, dtype=np.float64))
    wp, wn = math.fsum(weight[label].tolist()), math.fsum(weight[~label].tolist())
    if wp == 0 or wn == 0:
        return None
    order = np.argsort(score, kind='mergesort')
    s, lab, w = score[order], label[order], weight[order]
    num, neg_below, i = [], 0.0, 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]:
            j += 1
        pos_here = math.fsum(w[i:j + 1][lab[i:j + 1]].tolist())
        neg_here = math.fsum(w[i:j + 1][~lab[i:j + 1]].tolist())
        num.append(pos_here * neg_below + 0.5 * pos_here * neg_here)
        neg_below += neg_here
        i = j + 1
    return math.fsum(num) / (wp * wn)


def connected_blocks(day_pairs):
    """Supplement 05 item 2: bipartite vehicle-ID x date graph, one edge per vehicle-day, over all sealed days.
    day_pairs: {day identity: (vehicle, date)}.  Returns (sizes sorted descending, {day identity: block number 1..}),
    size = number of vehicle-days (edges) in the component; equal sizes ordered by the smallest member day bytes."""
    parent = {}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for vehicle, date in day_pairs.values():
        for node in (('v', vehicle), ('d', date)):
            parent.setdefault(node, node)
        ra, rb = find(('v', vehicle)), find(('d', date))
        if ra != rb:
            parent[ra] = rb
    members = defaultdict(list)
    for day, (vehicle, _) in day_pairs.items():
        members[find(('v', vehicle))].append(day)
    comps = sorted(members.values(), key=lambda m: (-len(m), min(d.encode('utf-8') for d in m)))
    block = {d: b + 1 for b, m in enumerate(comps) for d in m}
    return [len(m) for m in comps], block


def day_median(days):
    v = sorted(days.values())
    return float(np.median(v)) if v else None


def trimmed_mean(days):
    """Stage 2 A13 4: drop floor(0.05 n_eff) days on each side."""
    v = sorted(days.values())
    n = len(v)
    k = int(math.floor(0.05 * n))
    kept = v[k:n - k]
    return math.fsum(kept) / len(kept) if kept else None


def top_days(days, names, k=5):
    """Stage 2 A13 4: the k days with the largest |Y_d - mean|, ties by vehicle_day string ascending."""
    if not days:
        return []
    m = math.fsum(days.values()) / len(days)
    order = sorted(days, key=lambda d: (-abs(days[d] - m), names[d].encode('utf-8')))
    return [{'vehicle_day': names[d], 'Y_d': days[d]} for d in order[:k]]


def positive_shares(days, unit_of):
    """Stage 2 A13 4: share of days with Y_d > 0, and per unit (vehicle ID or date) the share of units whose mean of
    their days' Y_d is > 0."""
    if not days:
        return {'days': None, 'units': None}
    by_unit = defaultdict(list)
    for d, y in days.items():
        by_unit[unit_of[d]].append(y)
    pos_units = sum(1 for ys in by_unit.values() if math.fsum(ys) / len(ys) > 0)
    return {'days': sum(1 for y in days.values() if y > 0) / len(days), 'units': pos_units / len(by_unit)}


def ratio_cluster_band(rows, t_ppf):
    """Supplementary ratio-type cluster band: linearise each day as (D - theta B) / mean(B) and apply the 4.3 two-way
    formula to the linearised values around zero.  rows: [(vehicle, date, day identity, B, D)]."""
    if not rows:
        return {'usable': False, 'reasons': ['no evaluable days']}
    B = np.array([r[3] for r in rows], dtype=np.float64)
    D = np.array([r[4] for r in rows], dtype=np.float64)
    if B.sum() <= 0 or not np.isfinite(B).all() or not np.isfinite(D).all():
        return {'usable': False, 'reasons': ['non-positive or non-finite denominator']}
    theta = float(D.sum() / B.sum())
    z = (D - theta * B) / B.mean()
    vehicles, dates, idents = [r[0] for r in rows], [r[1] for r in rows], [r[2] for r in rows]
    df = min(len(set(vehicles)), len(set(dates))) - 1
    if df < 1:
        return {'usable': False, 'reasons': ['fewer than two effective vehicles or dates'], 'theta': theta}
    n = len(rows)

    def comp(groups):
        g = defaultdict(float)
        for key, value in zip(groups, z):
            g[key] += value
        c = len(g)
        return None if c < 2 else c / (c - 1) * math.fsum((v / n) ** 2 for v in g.values())

    parts = [comp(vehicles), comp(dates), comp(idents)]
    if any(p is None or not math.isfinite(p) or p < 0 for p in parts):
        return {'usable': False, 'reasons': ['missing, non-finite or negative corrected variance component'], 'theta': theta}
    v = parts[0] + parts[1] - parts[2]
    fallback = v <= 0
    if fallback:
        v = max(parts)
    if v <= 0:
        return {'usable': False, 'reasons': ['maximum corrected variance component is nonpositive'], 'theta': theta}
    half = t_ppf(df) * math.sqrt(v)
    return {'usable': True, 'reasons': [], 'theta': theta, 'low': theta - half, 'high': theta + half,
            'se': math.sqrt(v), 'df': df, 'fallback': fallback}
