"""Synthetic-only acceptance of AutoBot selection and the exact shared alignment."""

import sys
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent.parent)]

from autobot_actions_29i import _choice, fit_actions
from check_autobot_fit_h import ROOT, approved_intake, check, synthetic
from original_math import _bind
from original_selection import bind_selection


def alignment():
    target = sys.modules['shared_target']
    blocks = _bind(ROOT, 'cl1329_keyan11/primary_29a/block_29g/blocks_29g.py',
                   'f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4', 'GRID')
    return _bind(ROOT, 'cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py',
                 '78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae',
                 'need field mask check_arm Outer object_sentinel align', dataclass=dataclass,
                 Window=target.Window, _fixed=target._fixed, blocks=blocks, TAGS=('06', '07', '08')).align


def reject(label, expect, invoke):
    try:
        invoke()
    except ValueError as exc:
        check(label, str(exc), expect)
    else:
        raise AssertionError(label)


def main():
    intake = approved_intake()
    cell, rep, target, _ = synthetic(intake)
    ops = bind_selection(ROOT)
    fit = fit_actions(cell, target, rep, ops)
    aligned = tuple(alignment()(cell, target, lambda proposed, bank: fit.blocks))
    check('common_exact_shape', [len(aligned), all(len(b.windows) == 6 and b.arms[-1] is None for b in aligned)],
          [15, True])
    check('target_is_same_object', all(row['target'] is target[i][2]
                                      for _, _, rows in fit.blocks for i, row in enumerate(rows)), True)
    check('full_utility_sparse_training', [aligned[1].selection('S'), aligned[1].training('F0', 2)],
          [(0, 2, 3, 4, 5), (0, 2, 3)])
    check('first_equal_action_physical', all(arms['pick'] == 0 and window.actions[0] == ('local-1', 'local-candidate')
                                             for b in aligned for window, arms in zip(b.windows, b.arms) if arms), True)
    check('reuse_gate_for_actual_delta', all(np.array_equal(arms['s'], window.delta[0]) if arms['s_on']
                                           else not arms['s'].any()
                                           for b in aligned for window, arms in zip(b.windows, b.arms) if arms), True)
    check('swapped_donor_menu_identity', all(q['donor_position'] is not None and q['donor_position'] != q['position']
                                            and q['t_cross']['original_row'] == 15 and q['s_cross']['original_row'] == 15
                                            for _, _, block in fit.traces for q in block['rows']), True)
    check('n6_gate_matches_returned_field', all(a['nh'] or not a['n6'].any()
                                                 for b in aligned for a in b.arms if a is not None), True)

    row = cell.records[0][0]
    fixed = dict(score=np.array([[2.]]), pick=np.array([[0]]))
    equal = _choice(fixed, dict(parameter=0, tau=2.), 0, row)
    open_ = _choice(fixed, dict(parameter=0, tau=1.5), 0, row)
    check('hand_gate_strict_and_original_row',
          [equal['on'], equal['displacement'].any().item(), open_['on'], open_['original_row'],
           open_['displacement'][0].tolist()], [False, False, True, 15, [1000., 0.]])
    miss = _choice(fixed, dict(parameter=0, tau=1.5), 0, None)
    check('missing_donor_no_winner', [miss['on'], miss['pick'], miss['physical']], [False, None, None])

    changed = list(cell.records[0])
    held = rep['folds'].index(0)
    changed[held] = replace(changed[held], native=changed[held].native + 9000.)
    changed_cell = replace(cell, records=(tuple(changed), *cell.records[1:]))
    changed_fit = fit_actions(changed_cell, target, rep, ops)
    check('held_residual_not_seen_by_selection', changed_fit.traces[0][2]['selection'],
          fit.traces[0][2]['selection'])
    wrong_pick = list(fit.blocks)
    tag, a, rows = wrong_pick[0]
    bad = list(rows)
    bad[0] = dict(bad[0], arms=dict(bad[0]['arms'], pick=1))
    wrong_pick[0] = tag, a, tuple(bad)
    reject('single_wrong_physical_pick', 'pick-score',
           lambda: tuple(alignment()(cell, target, lambda c, bank: tuple(wrong_pick))))
    reject('single_wrong_replaceable_fold', 'replaceable_support',
           lambda: fit_actions(cell, target, dict(rep, folds=tuple(reversed(rep['folds']))), ops))


if __name__ == '__main__':
    main()
