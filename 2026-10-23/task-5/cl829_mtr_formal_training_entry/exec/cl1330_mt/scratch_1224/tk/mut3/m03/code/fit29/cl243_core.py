"""CL243 core (SPEC_CL243_v1_0.md 12523913...): speed-stratum error priors, prior-based action scores and the direct
correction.  Pure functions; no file, truth or ledger access.

Notation (spec 0): y0 = Top-1 trajectory under S0, Yhat[a] under action a, delta_a = Yhat[a] - y0, e = y0 - y (m, 30 x 2).
Prior-based predicted gain D^(a) = 1000 * (mean_t |ebar_t| - mean_t |ebar_t + delta_a,t|) (mm) = cl240_core.gains with the
stand-in truth y' = y0 - ebar.  Direct correction C-PI: prediction y0 - c; gain = J(S0) - 1000 * mean_t |e_t - c_t|.
"""
import numpy as np

from . import cl240_core as C

DECILES = tuple(k / 10.0 for k in range(1, 10))


def stratum_p3(v0):
    return np.array([C.speed_tier(v) for v in np.asarray(v0, dtype=np.float64)], dtype=np.int64)


def decile_cuts(v0_train):
    """Cut points of v0 deciles on the training windows (numpy default linear quantile, window-equal)."""
    return np.quantile(np.asarray(v0_train, dtype=np.float64), DECILES)


def stratum_p10(v0, cuts):
    """Layer 0..9: number of cut points <= v0 (searchsorted right)."""
    return np.searchsorted(np.asarray(cuts), np.asarray(v0, dtype=np.float64), side='right').astype(np.int64)


def three_level_mean(E, members, day, rec):
    """Window -> recording -> vehicle-day equal-weight mean of E[members] (each (30, 2)); members: index array."""
    members = np.asarray(members, dtype=np.int64)
    if len(members) == 0:
        return None
    by_rec = {}
    for k in members:
        by_rec.setdefault(int(rec[k]), []).append(k)
    by_day = {}
    for r, ks in by_rec.items():
        by_day.setdefault(int(day[ks[0]]), []).append(E[ks].mean(axis=0))
    return np.mean([np.mean(v, axis=0) for v in by_day.values()], axis=0)


def build_prior(E, v0, day, rec, eligible, kind, assign=None):
    """Prior table for one exclusion set.

    eligible: boolean mask of windows that may enter the prior (replaceable windows of the allowed days).
    kind 'P3' | 'P10'.  Returns {'strata': per-window stratum (all windows), 'prior': {stratum: (30, 2)},
    'count': {stratum: windows}, 'cuts': cut points (P10) or None}.
    """
    if kind == 'P3':
        st = stratum_p3(v0)
        cuts = None
    else:
        cuts = decile_cuts(np.asarray(v0)[eligible])
        st = stratum_p10(v0, cuts)
    prior, count = {}, {}
    for s in sorted(set(st[eligible].tolist())):
        m = np.flatnonzero(eligible & (st == s))
        prior[s] = three_level_mean(E, m, day, rec)
        count[s] = int(len(m))
    return {'strata': st, 'prior': prior, 'count': count, 'cuts': None if cuts is None else [float(c) for c in cuts]}


def dhat(Y, s0, ebar):
    """Predicted gains D^ (mm) for every action of one window; ebar (30, 2) or a stack (P, 30, 2) -> (P, n)."""
    ebar = np.asarray(ebar, dtype=np.float64)
    if ebar.ndim == 2:
        return C.gains(Y, s0, Y[s0] - ebar)
    return C.gains(Y, s0, Y[s0][None] - ebar)


def best_first(scores):
    """First maximum (ledger order on ties) of a 1-D score vector -> (index, value)."""
    k = int(np.argmax(scores))
    return k, float(scores[k])


def cpi_gain(e, c, J0):
    """Direct correction: prediction y0 - c; realized gain (mm) = J(S0) - 1000 mean_t |e_t - c_t|."""
    return J0 - 1000.0 * float(np.linalg.norm(np.asarray(e) - np.asarray(c), axis=-1).mean())


def cpi_pred(ebar, c):
    """Prior-predicted gain of the correction c under stand-in error ebar: 1000 (mean|ebar| - mean|ebar - c|)."""
    ebar = np.asarray(ebar, dtype=np.float64)
    return 1000.0 * float(np.linalg.norm(ebar, axis=-1).mean() - np.linalg.norm(ebar - np.asarray(c), axis=-1).mean())


def x_only(ebar):
    out = np.zeros_like(np.asarray(ebar, dtype=np.float64))
    out[..., 0] = np.asarray(ebar)[..., 0]
    return out
