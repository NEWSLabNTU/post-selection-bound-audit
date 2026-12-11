"""CL715 supplement 01: the packing certificate of READING_RULE_CL716 (a0d1b29a) sections 1-3. Pure numpy; unit-tested by
cl715_k_selftest.py.

e(a) (rule section 1): mean over the 30 scored frames of the Euclidean distance between the Top-1 trajectory each ledger selects
(formal: its stored Top-1 index; batch-1 ledger: its own), in mm. Computed also when the two Top-1 indices differ.

Per-window bounds (rule section 2, triangle inequality on the 30-frame mean displacement; |dJ(a)| <= e(a) for every action):
  gain of a (D(a) = J(S0) - J(a)) .................................. e(S0) + e(a)
  difference of two gains D(a) - D(b) (S0 cancels) ................. e(a) + e(b)
  headroom H_w = max(0, max_swaps D) ................................ e(S0) + max_swaps e      (0 on windows without swaps)
  R_swap exact expectation mean_swaps D ............................. e(S0) + mean_swaps e     (0 on windows without swaps)
  acted swap policy (H_cv, G_direct) or acted P_del ................. e(S0) + e(chosen action) (0 when abstaining)
  theta2 term g [G_del(o*) - mean_j G_del(j)] = g [mean_j J(del j) - J(del o*)] (S0 cancels) ... e(del o*) + mean_j e(del j)
  theta3 term g [D(o*,i*) - mean_i D(o*,i)]   = g [mean_i J(o*,i) - J(o*,i*)]   (S0 cancels) ... e(o*,i*) + mean_i e(o*,i)
  theta4 term g [D(o*,i*) - G_del(o*)]        = g [J(del o*) - J(o*,i*)]        (S0 cancels) ... e(del o*) + e(o*,i*)
  theta1 = U of P_del (as acted P_del).
A reading's bound b is the same three-level mean (window -> recording -> vehicle-day, equal weights, every scorable window) of the
per-window bounds as the reading itself (rule section 3 item 3); the three-system mean's bound is the mean of the system bounds.
"""
from collections import OrderedDict

import numpy as np


def e_per_action(f_traj, f_top1, n_traj, n_top1):
    """f_traj (n, M, >=30, >=2) formal; n_traj (n, M, >=30, >=2) batch-1; Top-1 indices per action. Returns e in mm (n,)."""
    idx = np.arange(len(f_top1))
    a = np.asarray(f_traj)[idx, np.asarray(f_top1, dtype=np.int64), 0:30, 0:2].astype(np.float64)
    b = np.asarray(n_traj)[idx, np.asarray(n_top1, dtype=np.int64), 0:30, 0:2].astype(np.float64)
    return np.sqrt(((a - b) ** 2).sum(-1)).mean(-1) * 1000.0


def agg3(values, recordings, days):
    """Three-level mean: windows -> recording mean -> vehicle-day mean of recordings -> mean of days (equal weights)."""
    rec_sum, rec_n, rec_day = OrderedDict(), {}, {}
    for v, r, d in zip(values, recordings, days):
        rec_sum[r] = rec_sum.get(r, 0.0) + float(v)
        rec_n[r] = rec_n.get(r, 0) + 1
        rec_day[r] = d
    day_vals = OrderedDict()
    for r, s in rec_sum.items():
        day_vals.setdefault(rec_day[r], []).append(s / rec_n[r])
    return float(np.mean([np.mean(v) for v in day_vals.values()])) if day_vals else float('nan')


def certificate(D_swaps, e_swaps, best_pos, e_s0):
    """Rule section 3 item 2 for one window. D_swaps, e_swaps: stored gains and e of the legal swaps in ledger order;
    best_pos: position (within the swaps) of the stored best swap (ties: first in ledger order, as stored).
    Returns dict(kind, certified, competitors). Windows without swaps: kind 'no_swaps', certified (vacuous)."""
    D = np.asarray(D_swaps, dtype=np.float64)
    e = np.asarray(e_swaps, dtype=np.float64)
    if D.size == 0:
        return {'kind': 'no_swaps', 'certified': True, 'competitors': 0, 'abstain_competes': False}
    if D.max() > 0:
        a = int(best_pos)
        others = np.ones(D.size, dtype=bool); others[a] = False
        sep = D[a] - D[others] > e[a] + e[others]
        abst = D[a] > e_s0 + e[a]
        comp = int((~sep).sum())
        return {'kind': 'best_swap', 'certified': bool(sep.all() and abst), 'competitors': comp + (0 if abst else 1),
                'abstain_competes': bool(not abst)}
    ok = D < -(e_s0 + e)
    return {'kind': 'best_abstain', 'certified': bool(ok.all()), 'competitors': int((~ok).sum()), 'abstain_competes': False}


def flags(x, delta):
    return (bool(x > 0), bool(x > delta))


def reading_check(point, low, high, b, delta):
    """Rule section 3 item 3: widen the stored band by b at both ends; the registered reading (positions of the band ends relative to
    0 and Delta, strict >) is unchanged or not. Also reported (own addition): whether the point's position relative to 0 and Delta can
    change within +-b."""
    out = {'point': point, 'band_low': low, 'band_high': high, 'b': b, 'widened_low': None, 'widened_high': None}
    if low is not None and high is not None:
        wl, wh = low - b, high + b
        out['widened_low'], out['widened_high'] = wl, wh
        out['band_reading_unchanged'] = flags(low, delta) == flags(wl, delta) and flags(high, delta) == flags(wh, delta)
    else:
        out['band_reading_unchanged'] = None
    out['point_reading_unchanged'] = flags(point, delta) == flags(point - b, delta) == flags(point + b, delta)
    return out


def pairs_within(D_swaps, threshold):
    """Number of unordered pairs (a < b) of swaps with |D_a - D_b| <= threshold (conservative K4: threshold = 2 max e)."""
    D = np.sort(np.asarray(D_swaps, dtype=np.float64))
    n = D.size
    if n < 2:
        return 0, 0
    hi = np.searchsorted(D, D + threshold, side='right')
    within = int(np.sum(hi - np.arange(n) - 1))
    return within, n * (n - 1) // 2


def pairs_within_bruteforce(D_swaps, e_swaps):
    """Exact per-pair count |D_a - D_b| <= e(a) + e(b); for tests and small windows only."""
    D, e = np.asarray(D_swaps, float), np.asarray(e_swaps, float)
    n, c = D.size, 0
    for i in range(n):
        for j in range(i + 1, n):
            if abs(D[i] - D[j]) <= e[i] + e[j]:
                c += 1
    return c, n * (n - 1) // 2


def quantiles(x):
    x = np.asarray(x, dtype=np.float64)
    if x.size == 0:
        return {'n': 0}
    q = np.quantile(x, [0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 1.0])
    return {'n': int(x.size), 'min': q[0], 'p05': q[1], 'p25': q[2], 'p50': q[3], 'p75': q[4], 'p95': q[5], 'p99': q[6],
            'max': q[7], 'mean': float(x.mean()), 'n_gt_0p01': int(np.sum(x > 0.01)), 'n_gt_0p1': int(np.sum(x > 0.1)),
            'n_gt_1': int(np.sum(x > 1.0))}


def batch_groups(n_actions, batch=128):
    """Per action index j in a window: (in_full_batch, last_row_of_full_batch). The last batch is full when n % batch == 0."""
    j = np.arange(n_actions)
    nb = (n_actions + batch - 1) // batch
    k = j // batch
    full = (k < nb - 1) | (n_actions % batch == 0)
    last_row = full & (j % batch == batch - 1)
    return full, last_row
