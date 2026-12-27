"""CL245 core (SPEC_CL245_v1_0.md 097348a2...): residual keys, prior lookup, threshold candidates on custom
realized values.  Pure functions; no file, truth or ledger access.

Residual rule (new detail): the residual of window w seen by a model / prior whose exclusion set is K is
r_K(w) = e_w - etilde_{K u {fold(w)}}(w), where etilde_S is the C-med (P10) correction fitted on the days whose fold is
not in S (CL244).  For evaluation windows fold(w) is in K, so r_K(w) = e_w - etilde_K(w); for training windows the
residual is always out of sample with respect to etilde.  Hence exclusion sets of size 1, 2 and 3 are used.
"""
import itertools
import math

import numpy as np

N_FOLDS = 5


def all_keys(max_size=3):
    out = []
    for m in range(1, max_size + 1):
        out += [frozenset(c) for c in itertools.combinations(range(N_FOLDS), m)]
    return out


def resid_key(K, g):
    """Exclusion set of the correction that defines the residual of a window of fold g under a model with set K."""
    return frozenset(K) | {int(g)}


def model_key(a, g):
    """Model / prior exclusion set used for a window of fold g when a is the outer fold ({a} if g == a)."""
    return frozenset({int(a), int(g)})


def lookup(table, strata, k, fallback=None):
    """Prior value of window k from {stratum: (30, 2)}; an empty layer uses fallback(k)."""
    s = int(strata[k])
    if s in table:
        return table[s], False
    return fallback(k), True


def grid_candidates(PC, dev, sc, u, eidx, keep):
    """P6 12-point grid on the held-out scores sc (windows eidx); act iff sc > tau.  u: realized increment of each
    window's best action.  U and rate: zero-extended day-equal means over the windows marked by keep."""
    S = sc[np.isfinite(sc)]
    rows = []
    for grid, tau in PC.grid_thresholds(S):
        act = np.isfinite(sc) & (sc > tau)
        inc = np.zeros(dev.n); g = np.zeros(dev.n)
        inc[eidx[act]] = u[act]; g[eidx[act]] = 1.0
        rows.append({'T': None, 'grid': grid, 'tau': tau, 'U': PC.agg3(dev, inc, keep)['mean'],
                     'rate': PC.agg3(dev, g, keep)['mean'], 'acted': int(np.sum(g.astype(bool) & keep)), 'S_size': int(len(S))})
    return rows


def never_act_total(G):
    """Total gain of an S-PI-c that never acts: the baseline G_c itself (no arithmetic, bit for bit)."""
    return np.asarray(G, dtype=np.float64).copy()


def total_with_action(G, act, inc):
    """Window total = G_c + g * D_c(chosen)."""
    out = np.asarray(G, dtype=np.float64).copy()
    out[act] = out[act] + np.asarray(inc)[act]
    return out
