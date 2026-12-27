"""Frozen items 1-8 on the formal roster (spec rows 001-128, 268; B:65-78; CL197 statistics_core / score_and_analyze).

Reuse: statistics_core.additive, candidate_alignment and pair_probability are called unchanged (bound bytes ccbc5d38...).
Registered changes, each logged in FROZEN_CORE_TOUCHES (report section "changes to frozen cores"):
  T1  stream index = compact ordinal k (Eligibility:5-7; A:210; X A1a) - passed as the `index` argument, no code change.
  T2  label_values: absolute main statistic compares |selected| > |unselected| on BOTH sides (B:74-76; spec line 77).
      Implemented in `label_values_formal`, a copy of statistics_core.label_values (lines 59-98) with only the two
      absolute lines changed (side 'in' passed for the absolute probability).
  T3  bootstrap: indices = shared M[0:2000] from PCG64(20261115) instead of PCG64(20261114) (B:78; A:400; X A2/A3).
      `cl197_bootstrap` is statistics_core.bootstrap (lines 100-138) with the generator line replaced by the argument.
  T4  E_over_nuPlan is not computed (Disposition 3); the gate uses model_minus_CV ci95 upper < 0 strictly (B:66; A:529).
"""
import math

import numpy as np

FROZEN_CORE_TOUCHES = [
    ('statistics_core.py', 'additive/candidate_alignment', 'index argument = compact ordinal k', 'spec 50, 75; X A1a'),
    ('statistics_core.py', 'label_values -> label_values_formal', 'absolute probability direction on outgoing side',
     'spec 77; B:74-76'),
    ('statistics_core.py', 'bootstrap -> cl197_bootstrap', 'indices = M[0:2000] (PCG64(20261115))', 'spec 71; A:400; B:78'),
    ('score_and_analyze.py', 'analyze -> window_row_items18', 'no E_over_nuPlan; compact k; formal inputs', 'Disposition 3'),
]


def _pos_max(values):
    return max(0.0, float(np.max(values))) if len(values) else 0.0


# ------------------------------------------------------------------------------------------------ per-window quantities
def cl152_quantities(J, Jpw, Jmin, kind, n_occ, L, A_S0=0, A_DEL=1, A_REP=2):
    """CL152 window_row scalars (cl152_desc.py:236-249) for the three metrics on one original ledger."""
    s0 = int(np.flatnonzero(kind == A_S0)[0])
    swap, dele = kind == A_REP, kind == A_DEL
    legal_del = L >= 1
    out = {}
    for name, X in (('top1', J), ('pw', Jpw), ('min', Jmin)):
        D = X[s0] - X
        out['S0_' + name] = float(X[s0])
        out['H_' + name] = _pos_max(D[swap])
        out['W_' + name] = _pos_max(-D[swap])
        out['Hdel_' + name] = _pos_max(D[dele]) if legal_del else 0.0
        out['Hdelall_' + name] = _pos_max(D[dele])
        out['Hcomb_' + name] = _pos_max(D[swap | dele]) if legal_del else 0.0
    D = J[s0] - J
    Ds = D[swap]
    out['E_rand'] = math.fsum(Ds.tolist()) / len(Ds) if len(Ds) else 0.0
    return out


def boundary_swap(stage0_row, n_occ, L, kind, o, ii, D):
    """CL152 boundary swap (cl152_desc.py:145-184, 265-272) with anchor distance/validity from the stage-0 object list
    (W:56). Returns (b_D, b_absD) or (None, None) when either endpoint is undefined (Disposition 1)."""
    if L == 0:
        return None, None
    ctx, out = stage0_row['context'], stage0_row['outside']
    ob = n_occ                                 # last occupied slot = natively farthest context object
    # the formal Stage-A writer emits current_distance = None for an invalid anchor (window_candidates_cl250.py:97);
    # validity is tested before any conversion (CL152:156-170; finite iff valid is checked in census preflight)
    if not ctx[ob - 1]['current_valid']:
        return None, None
    valid = [(i, float(x['current_distance'])) for i, x in enumerate(out) if x['current_valid']]
    if not valid:
        return None, None
    dmin = min(d for _, d in valid)
    ib = min(i for i, d in valid if d == dmin)                 # exact ties: native (ledger) order
    jb = [j for j in range(len(kind)) if kind[j] == 2 and o[j] == ob and ii[j] == ib]
    if len(jb) != 1:
        from .common import Stop
        raise Stop('boundary_identity', 'boundary swap not unique')
    bD = float(D[jb[0]])
    return bD, abs(bD)


def window_row_items18(k, L, n_occ, J, order_J, cv, cl152, b, SC, w_objects, selected_ids, cuts):
    """One scene's frozen item 1-8 row (score_and_analyze.analyze lines 88-112 with formal inputs).
    J: original ledger Top-1 ADE per action (ledger order); order_J: order-control ADEs; cv: CV ADE or None."""
    J = np.asarray(J, dtype=np.float64)
    deletions = J[0] - J[1:1 + n_occ]
    D = (J[0] - J[1 + n_occ:]).reshape(31, L) if L else np.zeros((31, 0))
    best = tuple(map(int, np.unravel_index(int(np.argmax(D)), D.shape))) if L and D.max() > 0 else None
    oj = J[0] - np.asarray(order_J, dtype=np.float64)
    row = dict(window_index=k, L=L, n_occ=n_occ, E=cl152['S0_top1'], H=cl152['H_top1'], Hdel=cl152['Hdel_top1'],
               Hdelall=cl152['Hdelall_top1'], Hcomb=cl152['Hcomb_top1'], W=cl152['W_top1'], random_swap=cl152['E_rand'],
               boundary=b[0], boundary_absolute=b[1], CV=cv,
               model_minus_CV=None if cv is None else cl152['S0_top1'] - cv,
               order_mean=float(oj.mean()) if n_occ else None,
               order_absolute_mean=float(np.abs(oj).mean()) if n_occ else None,
               order_max=float(oj.max()) if n_occ else None, swap_best=cl152['H_top1'])
    av, fit = SC.additive(D, k)
    row.update(av)
    row.update(SC.candidate_alignment(D, deletions, k))
    if selected_ids is not None:
        row.update(label_values_formal(SC, w_objects, selected_ids, fit, cuts, k, D, deletions, best, L > 0))
    flags = dict(best=best, deletion_abstain=bool(not L or not len(deletions) or deletions.max() <= 0),
                 full_fit_undefined=bool(L >= 2 and av.get('R2') is None), fit=fit is not None)
    return row, flags


def label_values_formal(SC, w, selected_ids, fit, cuts, index, D, deletions, best_swap, legal_delete):
    """statistics_core.label_values (lines 59-98) with the formal absolute direction (T2). Everything else unchanged."""
    if selected_ids is None or fit is None:
        return {}
    pair_probability = SC.pair_probability
    out = {}
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114, 1973, index])))
    for side, objects, effect in [('in', w['outside'], fit['beta']), ('out', w['context'], fit['alpha'])]:
        selected = np.array([o['track_id'] in selected_ids for o in objects], bool)
        ranks = np.array([o['rank'] for o in objects])
        nv = np.array([o['history_valid_frames'] for o in objects])
        prefix = 'label_' + side + '_'
        out[prefix + 'selected_rate'] = float(selected.mean())
        out[prefix + 'main'] = pair_probability(effect, selected, side)
        out[prefix + 'matched'] = pair_probability(effect, selected, side, matched=True, ranks=ranks)
        out[prefix + 'distance'] = pair_probability(-ranks, selected, side)
        out[prefix + 'distance_matched'] = pair_probability(-ranks, selected, side, matched=True, ranks=ranks)
        # T2: P(|selected| > |unselected|) on both sides (B:74-76): orientation of side 'in' for the absolute statistics.
        out[prefix + 'absolute'] = pair_probability(np.abs(effect), selected, 'in')
        out[prefix + 'absolute_matched'] = pair_probability(np.abs(effect), selected, 'in', matched=True, ranks=ranks)
        for typ in ['VEHICLE', 'PEDESTRIAN', 'CYCLIST']:
            subset = np.array([o['object_type'] == typ for o in objects])
            out[prefix + 'type_' + typ] = pair_probability(effect, selected, side, subset)
        for j, subset in enumerate([nv < cuts[0], (nv >= cuts[0]) & (nv < cuts[1]), nv >= cuts[1]]):
            out[prefix + 'history_' + str(j + 1)] = pair_probability(effect, selected, side, subset)
        if out[prefix + 'main'] is not None:
            out[prefix + 'permutation'] = float(np.mean([pair_probability(effect, rng.permutation(selected), side)
                                                         for _ in range(200)]))
        else:
            out[prefix + 'permutation'] = None
        if best_swap is not None:
            endpoint = best_swap[1] if side == 'in' else best_swap[0]
            hit = float(selected[endpoint]) if side == 'in' else float(not selected[endpoint])
            baseline = float(selected.mean()) if side == 'in' else float((~selected).mean())
            out[prefix + 'swap_endpoint_hit'] = hit
            out[prefix + 'swap_hit_difference'] = hit - baseline
        else:
            out[prefix + 'swap_hit_difference'] = None
            out[prefix + 'swap_endpoint_hit'] = None
        endpoint = int(np.argmin(ranks) if side == 'in' else np.argmax(ranks))
        hit = float(selected[endpoint]) if side == 'in' else float(not selected[endpoint])
        base = float(selected.mean()) if side == 'in' else float((~selected).mean())
        out[prefix + 'distance_endpoint_hit'] = hit
        out[prefix + 'distance_endpoint_difference'] = hit - base
        if side == 'out':
            if legal_delete and len(deletions) and deletions.max() > 0:
                idx = int(np.argmax(deletions))
                out[prefix + 'deletion_endpoint_hit'] = float(not selected[idx])
                out[prefix + 'deletion_hit_difference'] = float(not selected[idx]) - base
            else:
                out[prefix + 'deletion_hit_difference'] = None
                out[prefix + 'deletion_endpoint_hit'] = None
    return out


def history_tertile_cuts(stage0_rows):
    """Linear 1/3 and 2/3 quantiles of history_valid_frames over context and outside objects of the final roster."""
    v = [o['history_valid_frames'] for r in stage0_rows for o in list(r['context']) + list(r['outside'])]
    if not v:
        return [math.nan, math.nan]
    return [float(x) for x in np.quantile(np.asarray(v, dtype=np.float64), [1 / 3, 2 / 3])]


# ------------------------------------------------------------------------------------------------ CL197 reducer (T3)
def cl197_bootstrap(rows, indices):
    """statistics_core.bootstrap (lines 100-138) with `indices` = shared M[0:2000] (T3). Returns the frozen output
    dict (n, mean, ci95, median, q25, q75; H_over_E, Hcomb_over_E, top_5pct_H_share, median_ci95)."""
    N = len(rows)
    keys = sorted({k for r in rows for k, v in r.items() if isinstance(v, (int, float)) or v is None})
    exclude = {'window_index', 'L', 'n_occ'}
    keys = [k for k in keys if k not in exclude]
    values = np.array([[np.nan if r.get(k) is None else r[k] for k in keys] for r in rows], float)
    indices = np.asarray(indices)
    if indices.shape != (2000, N):
        raise ValueError('frozen reducer needs the (2000, n) prefix')
    counts = np.array([np.bincount(idx, minlength=N) for idx in indices], dtype=float)
    finite = np.isfinite(values)
    den = counts @ finite.astype(float)
    with np.errstate(divide='ignore', invalid='ignore'):
        boot = (counts @ np.nan_to_num(values, nan=0)) / den
    out = {}
    for j, key in enumerate(keys):
        good = finite[:, j]
        n = int(good.sum())
        if not n:
            out[key] = dict(n=0, mean=None, ci95=None)
            continue
        lo, hi = np.nanquantile(boot[:, j], [.025, .975])
        vals = values[good, j]
        out[key] = dict(n=n, mean=float(vals.mean()), ci95=[float(lo), float(hi)],
                        median=float(np.median(vals)), q25=float(np.quantile(vals, .25)), q75=float(np.quantile(vals, .75)))
        if key.startswith('label_'):
            out[key]['support'] = '无法判断' if n < 150 else '至少150窗口'
    E = keys.index('E')
    H = keys.index('H')
    HC = keys.index('Hcomb')
    for key, j in [('H_over_E', H), ('Hcomb_over_E', HC)]:
        ratio = boot[:, j] / boot[:, E]
        val = values[:, j].mean() / values[:, E].mean() if values[:, E].mean() != 0 else float('nan')
        band = np.quantile(ratio, [.025, .975]).tolist() if np.isfinite(ratio).all() else None   # Disposition 2
        out[key] = dict(n=N, value=float(val) if math.isfinite(val) else None, ci95=band)
    h = values[:, H]
    m = max(1, int(np.ceil(.05 * N)))
    totals = h[indices].sum(axis=1)
    top = np.sort(h[indices], axis=1)[:, -m:].sum(axis=1)
    with np.errstate(divide='ignore', invalid='ignore'):
        shares = top / totals
    out['top_5pct_H_share'] = dict(n=N, top_scenarios=m, value=float(np.sort(h)[-m:].sum() / h.sum()) if h.sum() else None,
                                   ci95=(np.nanquantile(shares, [.025, .975]).tolist()
                                         if h.sum() and np.isfinite(shares).any() else None))
    for key in ['E', 'H', 'Hdel', 'W', 'R2', 'holdout_R2']:
        j = keys.index(key) if key in keys else None
        if j is None or not finite[:, j].any():
            continue
        with np.errstate(invalid='ignore'):
            med = np.nanmedian(values[indices, j], axis=1)
        out[key]['median_ci95'] = np.nanquantile(med, [.025, .975]).tolist()
    out['resampling'] = dict(generator='shared M[0:2000], numpy.random.Generator(PCG64(20261115))', replicates=2000,
                             scenarios=N, indices_sha256=__import__('hashlib').sha256(
                                 np.ascontiguousarray(indices, dtype='<i8').tobytes()).hexdigest())
    return out


# ------------------------------------------------------------------------------------------------ gate and grades
def usability_gate(stats):
    """Item 2 (row 007): pass iff the finite upper 95% limit of model_minus_CV is strictly below zero."""
    s = stats.get('model_minus_CV') or {}
    ci = s.get('ci95')
    passed = bool(ci is not None and ci[1] is not None and math.isfinite(ci[1]) and ci[1] < 0)
    return {'n': s.get('n', 0), 'point': s.get('mean'), 'low': ci[0] if ci else None, 'high': ci[1] if ci else None,
            'pass': passed}


SIGNED_GRADE = ('criterion met; two-tail veto not registered; grade not assigned', 'no signal', 'cannot judge')


def signed_grade(stat):
    """Rows 104/126 (Disposition 4): distance-rank-matched signed quantity with F95."""
    n = (stat or {}).get('n', 0)
    p, ci = (stat or {}).get('mean'), (stat or {}).get('ci95')
    if n < 150:
        return SIGNED_GRADE[2], 'n<150'
    if p is None or ci is None:
        return SIGNED_GRADE[2], 'point or interval unavailable'
    if ci[0] > 0.5 and p >= 0.55:
        return SIGNED_GRADE[0], None
    if ci[0] >= 0.47 and ci[1] <= 0.53:
        return SIGNED_GRADE[1], None
    return SIGNED_GRADE[2], 'neither criterion'


def absolute_grade(stat):
    """Rows 105/127 (B:74-76): magnitude-only grade on the matched absolute quantity."""
    n = (stat or {}).get('n', 0)
    p, ci = (stat or {}).get('mean'), (stat or {}).get('ci95')
    if n < 150:
        return 'cannot judge', 'n<150'
    if p is None or ci is None:
        return 'cannot judge', 'point or interval unavailable'
    if ci[0] > 0.5 and p >= 0.55:
        return 'positive (magnitude only)', None
    if ci[0] >= 0.47 and ci[1] <= 0.53:
        return 'no signal', None
    return 'cannot judge', 'neither criterion'
