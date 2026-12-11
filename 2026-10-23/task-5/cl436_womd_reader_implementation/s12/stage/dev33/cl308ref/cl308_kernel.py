"""CL308 provisional Top-1 ADE / gain array kernel and its hand fixtures (spec v0.2 section 4, pseudo-truth row and
the constructed-fixture paragraph; ruling 5).  CPU only, in memory, no truth provider: H5Truth, the ledger-scoring
CLI and the CL197 truth-loading entry are never touched.  The per-action arithmetic is cl131.scoring.score_window
(the pure contract named in the spec) with the bound ego scorer; the per-scene N1/N1b reductions below are the
provisional kernel for P, signed mean gain, worst loss and the aligned-prefix maximum.
Production scorer equivalence is NOT established here: it is a reader-release prerequisite.
"""
import inspect
import os

import cl308_common as C
from cl308_common import np

from cl131 import scoring as SC            # noqa: E402
from cl131.model_adapter import top1 as top1_of   # noqa: E402


def load_scorer():
    return SC.load_ego_scorer(C.SCORER)


def kernel_identity():
    def where(fn):
        lines, start = inspect.getsourcelines(fn)
        return {'file': os.path.basename(inspect.getsourcefile(fn)), 'lines': [start, start + len(lines) - 1]}
    return {'score_window': where(SC.score_window), 'scoring_py_sha256': C.sha256_file(inspect.getsourcefile(SC)),
            'ego_scorer_sha256': SC.EGO_SCORER_SHA256, 'reference_predictors_sha256': SC.REFERENCE_PREDICTORS_SHA256,
            'n1_scene': where(n1_scene), 'prefix_mask': where(prefix_mask), 'top1_ade_rows': where(top1_ade_rows)}


def side_record(meta):
    return {'window_id': meta['scenario_id'], 'slot_ids': meta['slot_ids'], 'cand_ids': meta['cand_ids']}


def top1_ade_rows(ES, traj, probs, gt, mask):
    """Top-1 ADE in mm of each row (the same per-action call as score_window, scoring.py _J)."""
    m30 = np.asarray(mask)[:30]
    return np.array([ES.multimodal_metrics(traj[j][..., :2], probs[j], gt, m30)['top1_ade'] for j in range(len(probs))])


def prefix_mask(method, k, L):
    """Aligned 32-candidate prefix of the noise rows: N1 draws r < 32 of every slot, N1b draws q < 448."""
    if L < 32:
        return None
    q = np.arange(k * L)
    if method == 'N1':
        return (q - (q // L) * L) < 32
    return q < 14 * 32


def n1_scene(J0, J_draws, mask=None):
    """Per-scene noise summaries from the original S0 ADE J0 and the draws' ADEs (gain = J0 - J)."""
    g = J0 - np.asarray(J_draws, dtype=np.float64)
    if g.size == 0:                                      # L = 0: zero extension of the search quantities
        return {'P': 0.0, 'mean_gain': None, 'worst_loss': 0.0, 'prefix_max': None, 'n': 0}
    out = {'P': max(0.0, float(g.max())), 'mean_gain': float(g.mean()), 'worst_loss': max(0.0, float(-g.min())),
           'n': int(g.size), 'prefix_max': None}
    if mask is not None:
        out['prefix_max'] = max(0.0, float(g[mask].max()))
    return out


def pseudo_truth_window(ES, arrays, meta):
    """Substitute truth = the unique formal S0's stored Top-1 xy30, all-true mask; every original action scored."""
    n = len(arrays['probs'])
    s0 = np.flatnonzero(arrays['a_type'] == 0)
    if len(s0) != 1:
        return {'ok': False, 'msg': 'S0 rows %d' % len(s0), 'actions': n, 'scorable': False, 'max_D_mm': None}
    s0 = int(s0[0])
    m0 = int(arrays['top1'][s0])
    gt = np.array(arrays['traj'][s0, m0, :30, :2], copy=True)
    mask = np.ones(30, dtype=bool)
    rows, wrow = SC.score_window(ES, arrays, side_record(meta), gt, mask)
    if rows is None or not wrow.get('scorable'):
        return {'ok': False, 'msg': 'not scorable', 'actions': n, 'scorable': False, 'max_D_mm': None}
    keys = [(r['a_type'], r['o_slot']) for r in rows]
    ok_keys = len(rows) == n and keys == list(zip(arrays['a_type'].tolist(), arrays['o_slot'].tolist()))
    dmax = max(r['D_mm'] for r in rows)
    ok = ok_keys and wrow['J_S0_mm'] == 0.0 and dmax <= 0.0 and wrow['H_w_mm'] == 0.0
    return {'ok': bool(ok), 'msg': 'keys %s J0 %r maxD %r H %r' % (ok_keys, wrow['J_S0_mm'], dmax, wrow['H_w_mm']),
            'actions': n, 'scorable': True, 'max_D_mm': float(dmax)}


# ------------------------------------------------------------------------------------------------ hand fixtures
def _const(xy, frames=30):
    t = np.zeros((6, frames, 2), dtype=np.float32)
    t[:, :, 0], t[:, :, 1] = xy
    return t


def _probs(first=0):
    p = np.full(6, 0.1, dtype=np.float32)
    p[first] = 0.5
    return p


def run_fixtures(ES):
    res = []

    def chk(name, cond, detail=None):
        res.append({'name': name, 'passed': bool(cond), 'detail': detail})

    gt0 = np.zeros((30, 2), dtype=np.float32)
    m = np.ones(30, dtype=bool)
    # 1. 4 m native, draws at 1 m and 5 m, zero truth
    traj = np.stack([_const((4, 0)), _const((1, 0)), _const((5, 0))])
    probs = np.stack([_probs(), _probs(), _probs()])
    J = top1_ade_rows(ES, traj, probs, gt0, m)
    s = n1_scene(J[0], J[1:])
    chk('4m native ADE 4000 mm', abs(J[0] - 4000.0) < 1e-9, J.tolist())
    chk('gains +3000 / -1000 mm', np.allclose(J[0] - J[1:], [3000.0, -1000.0], atol=1e-9, rtol=0))
    chk('P 3000, mean gain 1000, worst loss 1000',
        abs(s['P'] - 3000) < 1e-9 and abs(s['mean_gain'] - 1000) < 1e-9 and abs(s['worst_loss'] - 1000) < 1e-9, s)
    # 2. equal-probability modes: lowest index wins
    t2 = _const((0, 0))
    t2[0, :, 0], t2[3, :, 0] = 2.0, 7.0
    p2 = np.full(6, 1.0 / 6, dtype=np.float32)
    J2 = top1_ade_rows(ES, t2[None], p2[None], gt0, m)
    chk('equal probabilities: Top-1 is mode 0', int(top1_of(p2[None])[0]) == 0 and abs(J2[0] - 2000.0) < 1e-9, J2.tolist())
    # 3. invalid scoring frame
    a3 = {'traj': np.stack([_const((1, 0)), _const((2, 0))]), 'probs': np.stack([_probs(), _probs()]),
          'top1': np.zeros(2, dtype=np.int16), 'a_type': np.array([0, 1], dtype=np.int8),
          'o_slot': np.array([-1, 1], dtype=np.int16), 'i_index': np.array([-1, -1], dtype=np.int32)}
    side3 = {'window_id': 'fx3', 'slot_ids': ['e', 'a'] + [None] * 13, 'cand_ids': []}
    bad = m.copy()
    bad[10] = False
    rows3, w3 = SC.score_window(ES, a3, side3, gt0, bad)
    chk('invalid scoring frame -> unscorable window', rows3 is None and w3['scorable'] is False, w3)
    # 4. changes after frame 30 do not enter the 30-frame ADE
    t4a, t4b = _const((3, 0), 60), _const((3, 0), 60)
    t4b[:, 30:, :] = 99.0
    J4 = top1_ade_rows(ES, np.stack([t4a, t4b]), np.stack([_probs(), _probs()]), gt0, m)
    chk('changes after frame 30 ignored', J4[0] == J4[1] == 3000.0, J4.tolist())
    # 5. L = 0 with a nonzero native error change; 6. own-S0 vs original-S0 subtraction
    side5 = {'window_id': 'fx5', 'slot_ids': ['e', 'a', 'b', 'c'] + [None] * 11, 'cand_ids': []}
    orig = {'traj': np.stack([_const((4, 0)), _const((3, 0)), _const((6, 0)), _const((4, 0))]),
            'probs': np.stack([_probs()] * 4), 'top1': np.zeros(4, dtype=np.int16),
            'a_type': np.array([0, 1, 1, 1], dtype=np.int8), 'o_slot': np.array([-1, 1, 2, 3], dtype=np.int16),
            'i_index': np.full(4, -1, dtype=np.int32)}
    pert = dict(orig, traj=np.stack([_const((2, 0)), _const((3, 0)), _const((6, 0)), _const((1, 0))]))
    r_o, w_o = SC.score_window(ES, orig, side5, gt0, m)
    r_p, w_p = SC.score_window(ES, pert, side5, gt0, m)
    chk('L=0: zero extension H = H\' = 0, native change |J(S0\')-J(S0)| = 2000 mm',
        w_o['zero_extension'] and w_p['zero_extension'] and w_o['H_w_mm'] == 0.0 and w_p['H_w_mm'] == 0.0 and
        abs(abs(w_p['J_S0_mm'] - w_o['J_S0_mm']) - 2000.0) < 1e-9, [w_o['J_S0_mm'], w_p['J_S0_mm']])
    chk('L=0: N1 / N1b zero draws -> P 0, worst 0, mean undefined', n1_scene(4000.0, []) ==
        {'P': 0.0, 'mean_gain': None, 'worst_loss': 0.0, 'prefix_max': None, 'n': 0})
    d_own = [r['D_mm'] for r in r_p]
    d_orig = [w_o['J_S0_mm'] - r['J_top1_mm'] for r in r_p]
    chk('perturbed ledger D uses its own S0 (D\'(slot 3) = +1000, vs original S0 +3000)',
        abs(d_own[3] - 1000.0) < 1e-9 and abs(d_orig[3] - 3000.0) < 1e-9, [d_own, d_orig])
    # 7. nonpositive ties among replacements: H = 0, first maximizing row is best_swap
    side7 = {'window_id': 'fx7', 'slot_ids': ['e'] + ['s%d' % i for i in range(1, 15)], 'cand_ids': ['c0', 'c1']}
    acts = [(0, -1, -1)] + [(1, o, -1) for o in range(1, 15)] + [(2, o, i) for o in range(1, 15) for i in range(2)]
    n7 = len(acts)
    t7 = np.stack([_const((2, 0))] * n7)
    for j, (kind, o, i) in enumerate(acts):
        if kind == 2 and not (o == 2 and i == 1) and not (o == 5 and i == 0):
            t7[j] = _const((3, 0))                       # worse than S0: D = -1000
    a7 = {'traj': t7, 'probs': np.stack([_probs()] * n7), 'top1': np.zeros(n7, dtype=np.int16),
          'a_type': np.array([x[0] for x in acts], dtype=np.int8), 'o_slot': np.array([x[1] for x in acts], dtype=np.int16),
          'i_index': np.array([x[2] for x in acts], dtype=np.int32)}
    r7, w7 = SC.score_window(ES, a7, side7, gt0, m)
    first = acts.index((2, 2, 1))
    chk('nonpositive ties: H = 0 and best_swap is the first tied maximum', w7['H_w_mm'] == 0.0 and
        w7['best_swap'] == first, [w7['H_w_mm'], w7['best_swap'], first])
    # 8. unequal N1 / N1b aligned prefixes at L = 40 > 32
    k8, L8 = 14, 40
    m1, m1b = prefix_mask('N1', k8, L8), prefix_mask('N1b', k8, L8)
    g = np.zeros(k8 * L8)
    g[35] = 500.0                                         # N1: r = 35 (outside); N1b: q = 35 (inside)
    s1 = n1_scene(0.0, -g, m1)
    s1b = n1_scene(0.0, -g, m1b)
    chk('L>32: prefix masks differ, both mark 448 rows', int(m1.sum()) == 448 == int(m1b.sum()) and
        not np.array_equal(m1, m1b))
    chk('L>32: prefix maxima differ (N1 0, N1b 500)', s1['prefix_max'] == 0.0 and s1b['prefix_max'] == 500.0,
        [s1['prefix_max'], s1b['prefix_max']])
    chk('L=32: prefixes equal the full sets', bool(prefix_mask('N1', 14, 32).all()) and bool(prefix_mask('N1b', 14, 32).all()))
    chk('L<32: no prefix', prefix_mask('N1', 14, 31) is None and prefix_mask('N1b', 14, 31) is None)
    return {'checks': res, 'n': len(res), 'passed': all(r['passed'] for r in res)}
