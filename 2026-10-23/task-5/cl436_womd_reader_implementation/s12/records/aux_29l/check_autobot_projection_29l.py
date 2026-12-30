"""New local acceptance of AutoBot's original-format 29L adapter."""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
for relative in (
    'cl1329_keyan11/aux_nd_28k_pass', 'cl1329_keyan11/aux_nd_28k',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b',
):
    sys.path.insert(0, str(T5 / relative))
import autobot_projection_29l as ab
import aux_i
import numpy as np


KEYS = ('fictional-ab0', 'fictional-ab1', 'fictional-ab2', 'fictional-ab3')
SEEDS = ab.K.SEEDS
PASSED = (True, False, True)
BATCH = 'synthetic-CL436-batch'
ARM_HELD = ab.BASE | ab.GROUP | {ab.ROW, 'CG_F0_increment_mm'}
WINDOW_HELD = ab.ROSTER | ab.RATIO_WINDOW
ITEMS = ('A25', 'A26', 'A27')


def check(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise AssertionError(label)


def refuse(label, call, code):
    try:
        call()
    except ValueError as e:
        check(label, str(e), code)
    else:
        raise AssertionError(label)


def test_axis():
    return aux_i.Axis('AutoBot', KEYS, SEEDS, PASSED, ('fixture-draw-a', 'fixture-draw-b'),
                      np.array(([0, 1, 2, 3], [0, 0, 2, 3]), dtype=np.int64))


def row_tables(mutation):
    s = ((4, 2, 0, 0), (99, 99, 99, 0), (6, 0, 2, 0))
    n6 = ((1, 0, -1, 0), (88, 88, 88, 0), (0, 1, 0, 0))
    cg = ((1, 1, 0, 0), (77, 77, 77, 0), (2, 0, 0, 0))
    h = ((7, 0, 1, 0), (66, 66, 66, 0), (5, 0, 3, 0))
    act = ((15, 16, 16, -1), (15, 16, 16, -1), (15, -1, 16, -1))
    for i, seed in enumerate(SEEDS):
        arms, windows = [], []
        for j, key in enumerate(KEYS):
            b = 10 + j
            a = dict(scenario_id=key, fold=ab.K.fold_of(key),
                     C_eval_minus_S0_mm=b, replaceable=int(j < 3), S_F0_action_row=act[i][j],
                     S_F0_increment_mm=s[i][j], S_F0_total_mm=b+s[i][j],
                     N6_F0_increment_mm=n6[i][j], N6_F0_total_mm=b+n6[i][j],
                     CG_F0_increment_mm=cg[i][j], CG_F0_total_mm=b+cg[i][j])
            r = dict(window_id=key, L_w=(j+1 if j < 3 else 0), n_occ=(14 if j < 3 else 5), H_top1=h[i][j])
            if i == 0 and j == 1:
                if mutation == 'key':
                    a['scenario_id'] = 'fictional-shape-match-wrong-key'
                if mutation == 'fold':
                    a['fold'] = (a['fold'] + 1) % 5
                if mutation == 'eligibility':
                    a['replaceable'] = 0
                if mutation == 'action':
                    a['S_F0_action_row'] = 14
                if mutation == 'column':
                    a['CG_F0_increment_mm'] = a['N6_F0_increment_mm']
            arms.append({k: str(v) for k, v in a.items()})
            windows.append({k: str(v) for k, v in r.items()})
        yield seed, PASSED[i], tuple(reversed(arms)), tuple(reversed(windows))


def merge(mutation='', *, arm_columns=ARM_HELD, windows_columns=WINDOW_HELD, ratio=True):
    opens, seen = [], []
    bound = ab.one.Bound(BATCH, test_axis())
    scope = ab.one.Scope(ab.one.Bound(BATCH, test_axis()), frozenset(ITEMS),
                         ab.BASE | ab.GROUP | {ab.ROW, ab.COUNT})

    def take(arm_fields, window_fields):
        opens.append((arm_fields, window_fields))

        def rows(source, use, tag):
            for line in source:
                seen.append(tag)
                yield {name: line[name] for name in use}

        packets = []
        for seed, gate, a, r in row_tables(mutation):
            actual = 'wrong-same-shaped-member' if mutation == 'origin' and seed == SEEDS[0] else BATCH
            arm = ab.Rows(actual, seed, ab.ARM, rows(a, arm_fields, seed + '-arm'))
            window = ab.Rows(BATCH, seed, ab.WINDOW, rows(r, window_fields, seed + '-window')) if window_fields else None
            packets.append(ab.SeedRows(seed, bool(gate), arm, window))
        return tuple(packets)

    return scope, ab.AutoBotProjection(bound, arm_columns, windows_columns, take, ratio=ratio), opens, seen


def old_groups(bound):
    return ab.one.Masks(bound, np.array([False, True, True, False]),
                        np.array([True, False, False, False]))


def principal():
    scope, adapter, calls, reads = merge()
    out = ab.reduce_autobot(scope, adapter, ITEMS, support=old_groups(scope.bound))
    check('one_callback_with_original_columns', calls,
          [(ARM_HELD, WINDOW_HELD)])
    check('every_seed_member_row_once', len(reads), 24)
    check('A25_record_and_proxy_and_point',
          (out['A25']['sources'], out['A25']['S-N6']['point']), (('record', 'proxy'), 13 / 8))
    check('A26_original_partition', (out['A26']['common']['n'], out['A26']['other']['n']), (2, 1))
    layers = out['A27']['layers']
    check('A27_original_14_L_layers', [g['n'] for g in layers], [1, 1, 1])
    check('A27_zero_S_gain_still_selected', layers[2]['rates']['S'], {'source': 'record', 'rate': 1.0})
    check('A27_negative_N6_gain_is_proxy', layers[2]['rates']['N6'], {'source': 'proxy', 'rate': 0.5})
    check('CG_confirmed_increment_no_rate', layers[2]['rates']['CG'], {'source': 'missing', 'rate': None})
    ratio = out['menu_ratio']
    check('native_ratio_from_paired_means', ratio['point'], 5 / 8)
    lo, hi = 4 / 7, 5 / 8
    want = (lo + .025 * (hi - lo), lo + .975 * (hi - lo))
    check('paired_band_with_original_draw_multiplicity',
          (ratio['invalid_draws'], all(math.isclose(x, y, rel_tol=0., abs_tol=1e-14)
                                      for x, y in zip(ratio['A95'], want))), (0, True))


def unavailable():
    scope, adapter, calls, reads = merge(arm_columns=ARM_HELD - {ab.ROW},
                                        windows_columns=WINDOW_HELD - {'H_top1'})
    out = ab.reduce_autobot(scope, adapter, ITEMS)
    check('independent_missing_branches', (out['A25']['missing'], out['A26']['missing'], out['menu_ratio']['missing']),
          ((ab.ROW,), 'original-H-or-bound-same-set', ('H_native_mm',)))
    check('layer_increment_available_without_action_or_H',
          ([g['W1']['point'] for g in out['A27']['layers']], out['A27']['layers'][2]['rates']['S']),
          ([5., 1., 1.], {'source': 'missing', 'rate': None}))
    check('no_H_or_action_read_for_layer_only', calls, [(ab.BASE | ab.GROUP, ab.ROSTER)])
    scope, adapter, calls, reads = merge(windows_columns=(), ratio=False)
    out = ab.reduce_autobot(scope, adapter, ('A26',), support=old_groups(scope.bound))
    check('already_bound_H_groups_need_arm_only', (out['A26']['common']['n'], calls),
          (2, [(ab.BASE | ab.GROUP, frozenset())]))
    check('arm_only_skips_other_stream', len(reads), 12)


def negatives():
    for mutation, code in (
        ('key', 'ab-window-key'), ('fold', 'ab-fold'), ('eligibility', 'ab-eligibility-count'),
        ('action', 'ab-S-original-row'), ('column', 'ab-ratio-CG-column'), ('origin', 'ab-member-origin'),
    ):
        scope, adapter, calls, reads = merge(mutation)
        refuse(mutation, lambda: ab.reduce_autobot(scope, adapter, ITEMS, support=old_groups(scope.bound)), code)
        check(mutation + '_no_reopen', len(calls), 1)


if __name__ == '__main__':
    principal()
    unavailable()
    negatives()
