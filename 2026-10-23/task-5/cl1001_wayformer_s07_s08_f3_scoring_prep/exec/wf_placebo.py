"""CL1001 supplement 01 (P7): Wayformer truth-placebo donor ratio, ported from cl240_core.py (00ddbf73, CL240's frozen
core as reused unchanged by CL243). Pure functions; reads no file. The core is imported and its own functions do every
numerical step (ade_mm, gains, window_hw, stream, donor_pools, scaled_donor_fields), in the core's order
(analyze_window lines 179-205), so the window-level quantities are the core's.

Differences from the core's constants, governed by the registered Wayformer scoring (wfledger/scoring.py):
 - Top-1 rule: the mode index stored in the ledger (ledger 'top1', which the registered loss_row uses) replaces the
   core's argmax of the stored probabilities (core top1_xy). The window_top1 function reports where the two differ.
 - Frames and coordinates: identical (registered FRAMES = 30, x/y of the stored trajectory, metres, same frame as the
   label; core SCORE_FRAMES = 30).
 - J: the registered loss sums the 30 per-frame norms with math.fsum, the core with numpy .sum. The module keeps the core
   (port requirement); the anchor of P9 item 2 (relative difference <= 1e-9 against the registered S0 Top-1 ADE) bounds
   the difference.
 - Action kinds: ledger 'S0' / 'D' / 'R' -> core A_S0 / A_DEL / A_REP. L_w = number of replacement candidates per
   occupied slot (R count / D count), 0 when the window has no replacement action; deletions count only when L_w >= 1
   (core window_hw line 90).
Only the quantities the supplement asks for are computed (J0, H, Hdel, H', Hdel', the identity check, the donor-scale
deviation); the core's sign/rotation placebos, PT-1 and PT-3 are not computed (they consume nothing from the donor stream
before the 20 donor draws, so H' is unaffected)."""
import numpy as np

import cl240_core as core

KINDS = {'S0': core.A_S0, 'D': core.A_DEL, 'R': core.A_REP}


def window_top1(trajectory, probability, top1):
    """Y (n, 30, 2) float64 from the ledger's stored Top-1 index; also the count of actions whose stored index differs
    from the core's argmax rule."""
    t = np.asarray(trajectory)
    k = np.asarray(top1).astype(np.int64)
    Y = t[np.arange(len(k)), k, :core.SCORE_FRAMES, :2].astype(np.float64)
    differs = int(np.sum(k != np.argmax(np.asarray(probability, dtype=np.float64), axis=1)))
    return Y, differs


def window_kinds(actions):
    kind = np.array([KINDS[a['kind']] for a in actions], dtype=np.int64)
    if kind[0] != core.A_S0 or np.sum(kind == core.A_S0) != 1:
        raise ValueError('the native action must be the first and only S0')
    n_del, n_rep = int(np.sum(kind == core.A_DEL)), int(np.sum(kind == core.A_REP))
    L_w = n_rep // n_del if n_del and n_rep else 0
    if L_w and n_rep != L_w * n_del:
        raise ValueError('replacement count is not a multiple of the occupied slots')
    return kind, L_w


def native(Y, y):
    """J0 = J(S0) in mm and e = y0 - y (the native error field, metres). s0 is row 0."""
    y0 = Y[0]
    return float(core.ade_mm(y0, y)), y0 - y


def window_quantities(Y, kind, L_w, y, seed_no, window_no, pool, donor_e):
    """Core analyze_window lines 179-205 for s0 = 0: returns dict(J0, H, W, Hdel, Wdel, id_maxabs_D,
    donor_scale_max_rel_dev, Hp_donor, Wp_donor, Hdelp_donor, Wdelp_donor). donor_e(idx) -> (R, 30, 2) stacked e."""
    s0 = 0
    y0 = Y[s0]
    e = y0 - y
    J0 = float(core.ade_mm(y0, y))
    out = {'L_w': int(L_w), 'J0': J0}
    D = core.gains(Y, s0, y)
    out['H'], out['W'], out['Hdel'], out['Wdel'] = core.window_hw(D, kind, L_w)
    Did = core.gains(Y, s0, y0 - e)
    out['id_maxabs_D'] = float(np.max(np.abs(Did - D)))
    rng = core.stream(seed_no, window_no)
    draws = rng.integers(0, len(pool), size=core.R_DONOR) if len(pool) else np.zeros(0, dtype=np.int64)
    if len(pool):
        dons = pool[draws]
        ep = core.scaled_donor_fields(donor_e(dons), J0)
        out['donor_scale_max_rel_dev'] = float(np.max(np.abs(1000.0 * np.linalg.norm(ep, axis=-1).mean(axis=-1) - J0))
                                               / J0) if J0 > 0 else 0.0
        Dd = core.gains(Y, s0, y0[None] - ep)
        h, w_, hd, wd = core.window_hw(Dd, kind, L_w)
        donor = (float(np.mean(h)), float(np.mean(w_)), float(np.mean(hd)), float(np.mean(wd)))
    else:
        out['donor_scale_max_rel_dev'] = None
        donor = (None, None, None, None)
    out['Hp_donor'], out['Wp_donor'], out['Hdelp_donor'], out['Wdelp_donor'] = donor
    return out


def pools(speeds, days, J0, window_ids, n_nearest=core.N_NEAREST):
    """Core donor_pools over the windows given (the scorable windows of one seed), tiers from the core's speed_tier."""
    tiers = [core.speed_tier(v) for v in speeds]
    return core.donor_pools(tiers, days, J0, window_ids, n_nearest=n_nearest), tiers


def run_seed(windows, seed_no):
    """windows: list of dicts with window_no, window_id, vehicle_day, speed, Y, kind, L_w, y (scorable windows only, in
    formal-ledger order). Returns per-window rows (no truth, no e) and the pool list."""
    J0, E = [], []
    for w in windows:
        j, e = native(w['Y'], w['y'])
        J0.append(j)
        E.append(e)
    E = np.stack(E) if E else np.zeros((0, core.SCORE_FRAMES, 2))
    J0 = np.array(J0, dtype=np.float64)
    pool_list, tiers = pools([w['speed'] for w in windows], [w['vehicle_day'] for w in windows], J0,
                             [w['window_id'] for w in windows])
    rows = []
    for k, w in enumerate(windows):
        q = window_quantities(w['Y'], w['kind'], w['L_w'], w['y'], seed_no, w['window_no'], pool_list[k],
                              lambda idx: E[idx])
        q.update(window_id=w['window_id'], window_no=w['window_no'], vehicle_day=w['vehicle_day'],
                 recording_id=w['recording_id'], tier=tiers[k], pool_size=int(len(pool_list[k])))
        rows.append(q)
    return rows
