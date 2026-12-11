"""CL290 part 1 core (SPEC_CL290_PART1_v0_1.md 5ea0a50c..., SUPPLEMENT_01_CL290_PART1.md 048ed675...): pure functions only;
no file, truth or ledger access.

Label-free functions (scores of a menu, prefix winners over a donor pool, identities of the chosen actions, stage masks,
selection): menu_scores, pool_prefix_winners, stage_on, select_stage.  None of them takes truth, e, r or a label; their inputs
are stored outputs (Top-1 trajectories), ledger identities, window structure and fitted parameters (lam * rhat, c_6).
Evaluation functions (take the residual r of the target window, return realized gains relative to y_c): realized_ab,
realized_c.  stage_total assembles totals from already realized values.
"""
import math

import numpy as np

import cl244_core as Q
import cl245_core as Z
import cl253_core as K5
import cl259_core as K9

PREFIX_K = (1, 4, 16)                       # T1: number of donors (design section 2)
MODES = ('a', 'c', 'b')                     # tie order of supplement 01 item 6
MODE_RANK = {m: j for j, m in enumerate(MODES)}


# ------------------------------------------------------------------------------------------------ label-free
def menu_scores(Y, s0, sw, pri, chunk=64):
    """Score of every prior of pri (P, 30, 2) on one menu: cl259_core.pick_dhat as is (cl243_core.dhat, first maximum
    over the swap rows).  Returns (score (P,), j (P,) swap index in ledger order within the menu)."""
    return K9.pick_dhat(Y, s0, sw, pri, chunk=chunk)[0]


def pool_prefix_winners(menus, pri, prefixes=PREFIX_K, chunk=64):
    """Library winners for the donor prefixes.  menus: [(Y_d, s0_d, sw_d)] in pool order (at most max(prefixes)).
    Each menu is scored with menu_scores; across donors the current best is replaced only when a later donor's score is
    strictly larger (exact ties keep the earlier donor).  The winner after the first K donors is saved for every K in
    prefixes; a prefix longer than the pool reuses the winner of the whole pool; an empty pool gives score NaN, donor
    position -1, j -1.  Returns {K: (score (P,), donor position in the pool (P,), j (P,))}."""
    P_ = len(pri)
    best_s = np.full(P_, np.nan); best_d = np.full(P_, -1, dtype=np.int64); best_j = np.full(P_, -1, dtype=np.int64)
    out = {}
    for t, (Y, s0, sw) in enumerate(menus):
        sc, jj = menu_scores(Y, s0, sw, pri, chunk)
        if t == 0:
            upd = np.ones(P_, dtype=bool)
        else:
            upd = sc > best_s
        best_s = np.where(upd, sc, best_s); best_d = np.where(upd, t, best_d); best_j = np.where(upd, jj, best_j)
        if (t + 1) in prefixes:
            out[t + 1] = (best_s.copy(), best_d.copy(), best_j.copy())
    for K in prefixes:
        if K not in out:
            out[K] = (best_s.copy(), best_d.copy(), best_j.copy())
    return out


def stage_on(score, tau):
    """Stage switch: the window's maximum score is finite and strictly larger than tau (applied after the maximum)."""
    score = np.asarray(score, dtype=np.float64)
    return np.isfinite(score) & (score > tau)


def select_stage(rows, tol, use_K):
    """Supplement 01 item 6: one global tolerance set over the whole search domain (U within tol of the maximum), then
    the exactly smallest stage rate, then (T1 only) the smallest K, then the first mode in the order a, c, b; the rest
    goes to cl253_core.select_joint3 as is (smaller lam, larger alpha, lower rate, smaller grid point)."""
    umax = max(c['U'] for c in rows)
    kept = [c for c in rows if umax - c['U'] <= tol]
    rmin = min(c['rate'] for c in kept)
    kept = [c for c in kept if c['rate'] == rmin]
    if use_K:
        kmin = min(c['K'] for c in kept)
        kept = [c for c in kept if c['K'] == kmin]
    mbest = min(MODE_RANK[c['mode']] for c in kept)
    kept = [c for c in kept if MODE_RANK[c['mode']] == mbest]
    return K5.select_joint3(kept, tol)


# ------------------------------------------------------------------------------------------------ evaluation
def realized_ab(r, c6, delta):
    """Modes a and b: output y_c - c_6 + delta; realized gain relative to y_c = corr_gain(r, c_6 - delta)."""
    return Q.corr_gain(r, np.asarray(c6, dtype=np.float64) - np.asarray(delta, dtype=np.float64))


def realized_c(Y, s0, sw, res5):
    """Mode c: output y_c + delta; realized gains of every swap of the menu under the target's residuals of the five
    outer folds = cl259_core.window_realized as is (S / S_donor path) -> (5, n_swaps)."""
    return K9.window_realized(Y, s0, sw, res5)


def stage_total(fallback_total, on, G, u):
    """Total of a stage: a copy of the fallback total; where the stage is on, cl245_core.total_with_action(G, on, u)."""
    out = np.asarray(fallback_total, dtype=np.float64).copy()
    on = np.asarray(on, dtype=bool)
    out[on] = Z.total_with_action(G, on, u)[on]
    return out


def bits_differ_equal_value(a, b):
    """Number of entries equal as numbers but with different float64 bit patterns (e.g. +0.0 / -0.0)."""
    a = np.ascontiguousarray(a, dtype=np.float64); b = np.ascontiguousarray(b, dtype=np.float64)
    return int(np.sum((a == b) & (a.view(np.int64) != b.view(np.int64))))


def first_diff(a, b):
    """Index of the first entry where a and b differ (NaN == NaN counts as equal), -1 if none."""
    a = np.asarray(a); b = np.asarray(b)
    if a.shape != b.shape:
        return -2
    if a.dtype.kind == 'f' or b.dtype.kind == 'f':
        ne = ~((a == b) | (np.isnan(a.astype(np.float64)) & np.isnan(b.astype(np.float64))))
    else:
        ne = a != b
    ne = ne.reshape(len(a), -1).any(axis=1) if ne.ndim > 1 else ne
    idx = np.flatnonzero(ne)
    return int(idx[0]) if len(idx) else -1


def is_inf_str(x):
    return isinstance(x, str) and x in ('inf', '-inf', 'nan')


def from_json_num(x):
    """Inverse of cl244_run.strip for numbers (non-finite floats were written as repr strings)."""
    return float(x) if is_inf_str(x) else x


def same_choice(new, old):
    """Exact equality of a re-made per-fold choice and the stored one (every stored key; inf restored from repr)."""
    if set(new) != set(old):
        return False
    for k, v in old.items():
        a, b = from_json_num(new[k]), from_json_num(v)
        if isinstance(a, float) or isinstance(b, float):
            if not (a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))):
                return False
        elif a != b:
            return False
    return True
