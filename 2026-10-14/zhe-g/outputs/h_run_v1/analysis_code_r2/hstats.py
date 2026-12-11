"""h_run_v1 frozen statistics (registration sections 4-6). Pure functions, numpy + stdlib only.

Conventions
- Every gain-type quantity is "J before minus J after" in metres (positive = J went down).
- E_M(v): expectation of max(0, max of a uniformly drawn M-subset without replacement) of the N values v.
- Every reported cell is a ratio of window sums  sum_w a_w / sum_w b_w  over the windows of the cell
  (window-equal weights). A mean is the case b_w = 1; a relative value is the case b_w = J_1(S0)_w.
- Intervals: recording-level cluster bootstrap, B = 10000, one draw of recordings per replicate shared by
  all cells of a model; percentile interval numpy.quantile(reps, [0.025, 0.975], method='linear').
"""
import math
import numpy as np

SEED = 20261013
B = 10000
CI_PROBS = (0.025, 0.975)
QUANTILE_METHOD = 'linear'
DELTAS = (0.024, 0.05, 0.10, 0.115, 0.20)
FIXED_M = (8, 16, 32, 64)
STRATA = ((1, 15), (16, 31), (32, 47), (48, 63), (64, 64))
M_CAP = 64

_WEIGHTS = {}


def em_weights(N, M):
    """w_j = C(N-j, M-1) / C(N, M) for j = 1..N: probability that the j-th largest value is the maximum of a
    uniformly drawn M-subset. Exact integer binomials; the integer quotient is correctly rounded to float64."""
    key = (int(N), int(M))
    if key not in _WEIGHTS:
        N, M = key
        if not (1 <= M <= N):
            raise ValueError('E_M needs 1 <= M <= N, got N=%d M=%d' % (N, M))
        den = math.comb(N, M)
        _WEIGHTS[key] = np.array([math.comb(N - j, M - 1) / den for j in range(1, N + 1)], np.float64)
    return _WEIGHTS[key]


def E_M(values, M):
    """E_M(v) = sum_j max(0, v_(j)) * C(N-j, M-1) / C(N, M), v_(1) >= ... >= v_(N)."""
    v = np.sort(np.asarray(values, np.float64))[::-1]
    if not np.isfinite(v).all():
        raise ValueError('non-finite value in E_M')
    w = em_weights(len(v), M)
    return math.fsum(float(x) * float(y) for x, y in zip(np.maximum(v, 0.0), w))


def diversity_expectation(n, counts, m):
    """Exact expected number of distinct agents among m actions drawn uniformly without replacement from the
    n legal swaps of a window: sum_o [1 - C(n - c_o, m) / C(n, m)], c_o = number of legal swaps of agent o."""
    n = int(n); m = int(m)
    if not (1 <= m <= n) or sum(int(c) for c in counts) != n:
        raise ValueError('bad diversity arguments')
    den = math.comb(n, m)
    return math.fsum(1.0 - math.comb(n - int(c), m) / den for c in counts)


def bootstrap_draws(R, B_=B, seed=SEED):
    """Third stream of SeedSequence(seed).spawn(3): B x R recording indices drawn with replacement."""
    child = np.random.SeedSequence(seed).spawn(3)[2]
    return np.random.Generator(np.random.PCG64(child)).integers(0, R, size=(B_, R))


def draw_counts(draws, R):
    """(B, R) matrix: how many times each recording was drawn in each replicate (multiplicity is kept)."""
    Bn = draws.shape[0]; C = np.zeros((Bn, R), np.int64)
    np.add.at(C, (np.repeat(np.arange(Bn), draws.shape[1]), draws.ravel()), 1)
    return C


def eval_cell(a, b, mask, rec, R, C):
    """Point estimate and bootstrap interval of sum(a[mask]) / sum(b[mask]).
    Rules of registration 4.8: a cell with no window in the full sample reports counts only; a full-sample
    denominator of 0 is 'undefined' (sums are reported); replicates with no window in the cell or with a zero
    denominator are counted, and then the cell gets no interval. No replicate is ever dropped."""
    a = np.asarray(a, np.float64); b = np.asarray(b, np.float64); m = np.asarray(mask, bool); rec = np.asarray(rec)
    nwin = int(m.sum()); A = math.fsum(a[m].tolist()); Bv = math.fsum(b[m].tolist())
    out = dict(n_windows=nwin, n_recordings=int(len(set(rec[m].tolist()))), sum_num=A, sum_den=Bv)
    if nwin == 0:
        out.update(status='no_windows', point=None)
    elif Bv == 0:
        out.update(status='undefined', point=None)
    else:
        out.update(status='ok', point=A / Bv)
    Ar = np.bincount(rec[m], weights=a[m], minlength=R); Br = np.bincount(rec[m], weights=b[m], minlength=R)
    Nr = np.bincount(rec[m], minlength=R).astype(np.float64)
    num = C @ Ar; den = C @ Br; nn = C @ Nr
    no_w = int((nn == 0).sum()); zero = int(((nn > 0) & (den == 0)).sum())
    out.update(boot_replicates=int(C.shape[0]), boot_no_windows=no_w, boot_zero_denominator=zero)
    if out['status'] == 'ok' and no_w == 0 and zero == 0:
        lo, hi = np.quantile(num / den, CI_PROBS, method=QUANTILE_METHOD)
        out.update(ci_low=float(lo), ci_high=float(hi))
    else:
        out.update(ci_low=None, ci_high=None)
    return out


def position(lo, hi, ref):
    """Where the interval lies relative to the reference value."""
    if lo is None or hi is None:
        return None
    return 'below' if hi < ref else ('above' if lo > ref else 'includes')


def stratum_of(M_w):
    for s, (lo, hi) in enumerate(STRATA):
        if lo <= M_w <= hi:
            return s
    raise ValueError('M_w outside strata: %r' % (M_w,))


def decile(j, c):
    """In-candidate relative position decile: floor(10 j / c) + 1 for the j-th candidate (0-based) of c."""
    return (10 * int(j)) // int(c) + 1
