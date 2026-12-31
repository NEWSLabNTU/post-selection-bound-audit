"""Seed-local scoring (spec Order of operations step 4-5; W:42, 51-53, 63; Z:51).

All ADEs come from the bound kernels, unchanged:
  cl131.scoring.score_window (3c8b4678...)  canonical per-ledger J, D = J0 - J, H_w, best_swap, max_G_del
  ego_scorer.multimodal_metrics / ade (2c422b83...)  per-mode ADE, Top-1 (lowest index on ties), minADE
  reference_predictors.references (c742eae5...)  CV baseline from the ego history in the cache
Truth (gt, mask) is passed in from seed RAM and never stored.
"""
import math

import numpy as np

from .common import Stop
from .items18 import cl152_quantities

A_S0, A_DEL, A_REP = 0, 1, 2


def m30_of(mask):
    m = np.asarray(mask)[:30]
    if m.shape != (30,) or not np.all(m.astype(bool)):
        raise Stop('scoring_mask', 'final scene without 30 valid scoring frames')
    return m


def score_ledger_window(SCORING, ES, arrays, scenario_id, slot_ids, cand_ids, gt, mask, per_mode=False,
                        endpoint_rows=None):
    """Canonical score of one ledger window. Returns dict with J (A,), D (A,), kind/o/ii, wrow, and (optionally)
    per-mode ADEs (A,6), pw (A,), minade (A,), top1 (A,)."""
    side = {'window_id': scenario_id, 'slot_ids': list(slot_ids), 'cand_ids': list(cand_ids)}
    rows, wrow = SCORING.score_window(ES, arrays, side, gt, mask)
    if rows is None or not wrow['scorable']:
        raise Stop('unscorable', 'final scene not scorable')
    J = np.array([r['J_top1_mm'] for r in rows], dtype=np.float64)
    out = {'J': J, 'D': J[0] - J if int(arrays['a_type'][0]) == A_S0 else None, 'rows': rows, 'wrow': wrow,
           'kind': np.asarray(arrays['a_type']).astype(np.int64), 'o': np.asarray(arrays['o_slot']).astype(np.int64),
           'ii': np.asarray(arrays['i_index']).astype(np.int64),
           'top1': np.asarray(arrays['top1']).astype(np.int64)}
    s0 = np.flatnonzero(out['kind'] == A_S0)
    if len(s0) != 1 or s0[0] != 0:
        raise Stop('ledger_identity', 'S0 must be the unique first action')
    out['D'] = J[0] - J
    if per_mode:
        m30 = m30_of(mask)
        traj, probs = arrays['traj'][..., :2], arrays['probs']
        n = len(J)
        pm = np.empty((n, 6))
        pw = np.empty(n)
        mn = np.empty(n)
        best_rep = best_del = 0.0
        for j in range(n):
            met = ES.multimodal_metrics(traj[j], probs[j], gt, m30)
            if met['top1_ade'] != J[j] or met['top1_mode'] != int(rows[j]['top1_mode']):
                raise Stop('scorer_identity', 'per-mode path differs from score_window')
            pm[j] = met['per_mode_ade']
            p = np.asarray(probs[j], dtype=np.float64)
            if abs(math.fsum(p.tolist()) - 1.0) > 1e-6:                              # CL152:53,213-216
                raise Stop('ledger_values', 'stored probabilities do not sum to one')
            pw[j] = math.fsum(float(p[k]) * float(pm[j, k]) for k in range(6))       # CL152:224 / CL152 211-224
            mn[j] = met['min_ade']
            if endpoint_rows is not None:
                kind = out['kind'][j]
                if kind == A_S0 or kind == A_REP or (kind == A_DEL and len(cand_ids) > 0):
                    distance = float(met['fde_top1_last_valid'])
                    if not math.isfinite(distance):
                        raise Stop('fde_support', 'nonfinite original endpoint')
                    if kind == A_S0:
                        native = distance
                    elif kind == A_REP:
                        best_rep = max(best_rep, native - distance)
                    else:
                        best_del = max(best_del, native - distance)
        out.update(per_mode=pm, pw=pw, minade=mn)
        if endpoint_rows is not None:
            endpoint_rows.append((native, best_rep, best_del))
    return out


def order_control_ades(ES, order_traj, order_probs, gt, mask):
    m30 = m30_of(mask)
    return [ES.multimodal_metrics(tr[..., :2], pr, gt, m30)['top1_ade'] for tr, pr in zip(order_traj, order_probs)]


def cv_ade(ES, s0_obj_trajs, s0_obj_trajs_mask, gt, mask):
    """Item 2 CV (score_and_analyze.py:59-60): references on the cached ego history, ADE vs the same truth."""
    ref = ES.RP.references(np.asarray(s0_obj_trajs)[0, :, :2], np.asarray(s0_obj_trajs_mask)[0])
    if not ref['available']:
        return None
    return ES.ade(ref['cv'], np.asarray(gt, dtype=float), m30_of(mask))


def draw_row_ades(ES, traj, probs, gt, mask):
    """N1/N1b draw rows: Top-1 ADE of each stored row (same primitive as score_window)."""
    m30 = m30_of(mask)
    return np.array([ES.multimodal_metrics(traj[j][..., :2], probs[j], gt, m30)['top1_ade'] for j in range(len(probs))],
                    dtype=np.float64)


# ------------------------------------------------------------------------------------------------ projections
def actions_projection(scored, slot_ids, cand_ids):
    """CL168 actions.csv projection (W:51): window_id,a_type,o_slot,o_id,i_id,J_top1_mm,D_mm (+ formal i_index key)."""
    out = []
    for r, ii in zip(scored['rows'], scored['ii']):
        out.append((r['window_id'], int(r['a_type']), int(r['o_slot']), r['o_id'], r['i_id'], int(ii),
                    float(r['J_top1_mm']), float(r['D_mm'])))
    return out


def windows_projection(scored, L, n_occ):
    """CL168 windows.csv projection (W:52) keyed by scenario: L_w,n_occ,H_w_mm,J_S0_mm,max_G_del_mm,best_swap."""
    w = scored['wrow']
    if w['L_w'] != L or w['n_occ'] != n_occ:
        raise Stop('ledger_identity', 'window structure differs from the cache')
    return dict(L_w=L, n_occ=n_occ, H_w_mm=float(w['H_w_mm']), J_S0_mm=float(w['J_S0_mm']),
                max_G_del_mm=float(w['max_G_del_mm']), best_swap=int(w['best_swap']))


def t1_targets(H_values, Hdel_values):
    """CL152-format T1_B1 targets (W:53): all-final-scene scenario-equal means of H and policy-legal Hdel (mm)."""
    H = np.asarray(H_values, dtype=np.float64)
    Hd = np.asarray(Hdel_values, dtype=np.float64)
    return {'H (oracle headroom)': math.fsum(H.tolist()) / len(H),
            'H^del (policy-legal deletion oracle)': math.fsum(Hd.tolist()) / len(Hd)}


def store_projection(scored):
    """CL169-format store columns (W:63): top1_ade, pw_ade, min_ade, top1_mode per action (no order controls)."""
    return dict(top1_ade=scored['J'], pw_ade=scored['pw'], min_ade=scored['minade'], top1_mode=scored['top1'])


def window_cl152(scored, n_occ, L):
    return cl152_quantities(scored['J'], scored['pw'], scored['minade'], scored['kind'], n_occ, L)
