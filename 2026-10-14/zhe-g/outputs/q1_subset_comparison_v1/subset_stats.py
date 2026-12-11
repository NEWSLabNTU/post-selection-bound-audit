"""Pure, input-free statistics for the registered Q1 subset comparison.

All errors/headrooms retain the input unit. Intervals are paired cluster
percentile intervals, with the supplied frozen table used without regeneration.
No record, cache, or result file is opened by this module.
"""
import math
from collections import defaultdict

import numpy as np


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def em(values, M):
    """Expected max(0, max(sample)) over uniform M-subsets without replacement.

    If v_(j) is the j-th largest of n gains, its probability of being the
    sample maximum is C(n-j, M-1)/C(n, M). Zero is the always-available noop.
    """
    v = np.asarray(values, dtype=np.float64)
    _require(v.ndim == 1 and v.size > 0 and np.isfinite(v).all(),
             'em requires a nonempty finite one-dimensional array')
    _require(isinstance(M, (int, np.integer)) and not isinstance(M, (bool, np.bool_)),
             'M must be an integer')
    n, m = len(v), int(M)
    _require(1 <= m <= n, 'em requires 1 <= M <= n')
    den = math.comb(n, m)
    ordered = np.sort(v)[::-1]
    return float(math.fsum(max(0.0, float(value)) *
                           (math.comb(n-j, m-1)/den)
                           for j, value in enumerate(ordered, 1)))


def evaluate_cell(rows, num_key, den_key, weighting, groups, draws):
    """Evaluate a ratio of sums after the registered within-recording means.

    rows: dictionaries containing 'rec', 'group', num_key and den_key.
    weighting='recording': average each quantity over this cell's windows in
    each recording, then take the ratio of recording sums.
    weighting='window': sum the quantities over this cell's windows.
    groups contains every frozen target group, even groups absent from rows.
    draws is B x len(groups), indexing groups; duplicate indices count twice.

    A bootstrap sample with no cell window or zero denominator is counted and
    suppresses the entire cell's percentile interval. Samples are never dropped.
    Returned values are only Python scalars, strings and None (JSON-safe).
    """
    _require(weighting in ('recording', 'window'), 'unknown weighting')
    group_names = list(groups)
    _require(len(group_names) > 0 and all(isinstance(g, str) for g in group_names),
             'groups must be nonempty strings')
    _require(len(set(group_names)) == len(group_names), 'duplicate frozen group')
    group_index = {g: i for i, g in enumerate(group_names)}
    d = np.asarray(draws)
    G = len(group_names)
    _require(d.ndim == 2 and d.shape[0] > 0 and d.shape[1] == G,
             'draws must have shape B x G with B > 0')
    _require(np.issubdtype(d.dtype, np.integer) and not np.issubdtype(d.dtype, np.bool_),
             'draws must contain integer indices')
    _require(np.all(d >= 0) and np.all(d < G), 'draw index outside frozen groups')
    d = d.astype(np.int64, copy=False)
    C = np.zeros((len(d), G), dtype=np.int64)
    np.add.at(C, (np.repeat(np.arange(len(d)), G), d.ravel()), 1)

    by_recording = defaultdict(list)
    recording_group = {}
    row_count = 0
    for row in rows:
        _require('rec' in row and 'group' in row and num_key in row and den_key in row,
                 'missing cell row field')
        rec, group = row['rec'], row['group']
        _require(isinstance(rec, str) and len(rec) > 0, 'invalid recording identifier')
        _require(group in group_index, 'cell row group absent from frozen groups')
        _require(rec not in recording_group or recording_group[rec] == group,
                 'one recording maps to multiple dependency groups')
        try:
            a, b = float(row[num_key]), float(row[den_key])
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError('nonnumeric cell row') from exc
        _require(math.isfinite(a) and math.isfinite(b), 'nonfinite cell row')
        recording_group[rec] = group
        by_recording[rec].append((a, b))
        row_count += 1

    A = np.zeros(G, dtype=np.float64)
    D = np.zeros(G, dtype=np.float64)
    P = np.zeros(G, dtype=np.int64)
    for rec in sorted(by_recording):
        values = by_recording[rec]
        divisor = len(values) if weighting == 'recording' else 1
        index = group_index[recording_group[rec]]
        A[index] += math.fsum(v[0] for v in values) / divisor
        D[index] += math.fsum(v[1] for v in values) / divisor
        P[index] += len(values)
    _require(np.isfinite(A).all() and np.isfinite(D).all(), 'nonfinite aggregated cell')
    sum_num, sum_den = float(math.fsum(A.tolist())), float(math.fsum(D.tolist()))
    status = 'no_windows' if row_count == 0 else ('undefined' if sum_den == 0 else 'ok')
    point = sum_num/sum_den if status == 'ok' else None
    _require(point is None or math.isfinite(point), 'nonfinite cell ratio')

    bn, bd, bp = C @ A, C @ D, C @ P
    no_windows = bp == 0
    zero_den = (~no_windows) & (bd == 0)
    valid = ~(no_windows | zero_den)
    replicates = np.zeros(len(C), dtype=np.float64)
    np.divide(bn, bd, out=replicates, where=valid)
    _require(np.isfinite(replicates[valid]).all(), 'nonfinite bootstrap ratio')
    if status == 'ok' and bool(valid.all()):
        lo, hi = np.quantile(replicates, [.025, .975], method='linear')
        ci_low, ci_high = float(lo), float(hi)
    else:
        ci_low = ci_high = None
    if sum_den > 0 and bool(np.all(D >= 0)):
        shares = D/sum_den
        square_sum = float(shares @ shares)
        G_eff = float(1/square_sum)
        max_group_share = float(shares.max())
        group_weight_shares = {group_names[g]: float(shares[g])
                               for g in range(G) if P[g] > 0}
    else:
        G_eff = max_group_share = None
        group_weight_shares = {}
    G_c = int(np.count_nonzero(P))
    support_reference_pass = bool(G_c >= 20 and G_eff is not None and
                                  G_eff >= 10 and max_group_share <= .2)
    return dict(status=status, point=point, ci_low=ci_low, ci_high=ci_high,
                sum_num=sum_num, sum_den=sum_den, n_windows=row_count,
                n_recordings=len(by_recording), G_c=G_c, G_eff=G_eff,
                max_group_share=max_group_share, group_weight_shares=group_weight_shares,
                support_reference_pass=support_reference_pass,
                boot_replicates=int(len(C)), boot_no_windows=int(no_windows.sum()),
                boot_zero_denominator=int(zero_den.sum()))
