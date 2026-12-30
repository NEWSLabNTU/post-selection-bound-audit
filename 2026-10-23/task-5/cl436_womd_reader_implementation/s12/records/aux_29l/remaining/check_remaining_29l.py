"""Exercise only the skipped 29L cases and the new single-cell integration."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
for directory in (
    HERE.parent,
    T5 / 'cl1329_keyan11/aux_29l',
    T5 / 'cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio',
):
    sys.path.insert(0, str(directory))

import check_autobot_projection_29l_r2 as old
import adapter29l
import bridge_ab29l
import entry29l
import request_ab29l

ab, np, check = old.ab, old.np, old.check
KEYS = ('new-ab-a', 'new-ab-b', 'new-ab-c', 'new-ab-d')
SEEDS, PASSED = old.SEEDS, old.PASSED
BATCH = 'fabricated-AB29L-single-cell'
DRAW_IDS = ('new-pair-a', 'new-pair-b', 'new-pair-c', 'new-pair-d')
DRAW_ROWS = ((0, 0, 0, 1), (1, 0, 0, 0), (0, 1, 1, 1), (1, 0, 1, 1))
ARM_FIELDS = ab.BASE | ab.GROUP | {ab.ROW}


def header():
    draws = np.array(DRAW_ROWS, dtype=np.int64)
    draws.setflags(write=False)
    return entry29l.Header(BATCH, 'AutoBot', 'fictional-version',
                           'fictional-order', 'fictional-draws',
                           SEEDS, PASSED, DRAW_IDS, draws, KEYS)


def new_tables(i):
    difference = ((1, 2), (80, 80), (3, 4))[i] + (0, 0)
    h = ((4, 0), (100, 0), (12, 0))[i] + (0, 0)
    arms, windows = [], []
    for j, key in enumerate(KEYS):
        base = 20 + j
        cg = (2, 1, 0, 0)[j]
        n6 = (0, 2, 0, 0)[j]
        student = cg + difference[j]
        arms.append(dict(
            scenario_id=key, fold=ab.K.fold_of(key),
            C_eval_minus_S0_mm=base, replaceable=int(j < 2),
            S_F0_action_row=(15, 16, -1, -1)[j],
            S_F0_increment_mm=student, S_F0_total_mm=base + student,
            N6_F0_increment_mm=n6, N6_F0_total_mm=base + n6,
            CG_F0_total_mm=base + cg,
        ))
        windows.append(dict(window_id=key, L_w=(1, 2, 0, 0)[j],
                            n_occ=(14, 14, 5, 5)[j], H_top1=h[j]))
    return arms, windows


def single_cell(native):
    expected, source = header(), header()
    bound = entry29l._bound(source, KEYS)
    allowed = request_ab29l.FIELDS
    calls, reads, events, outputs = [], [], [], []

    def raw(arm_fields, window_fields):
        calls.append((tuple(sorted(arm_fields)), tuple(sorted(window_fields))))
        events.append('decode')

        def read(rows, fields, seed, kind):
            for row in reversed(rows):
                reads.append((seed, kind, row.get('scenario_id', row.get('window_id'))))
                yield {name: str(row[name]) for name in fields}

        for i, seed in enumerate(SEEDS):
            arms, windows = new_tables(i)
            yield ab.SeedRows(
                seed, PASSED[i],
                ab.Rows(BATCH, seed, ab.ARM, read(arms, arm_fields, seed, ab.ARM)),
                ab.Rows(BATCH, seed, ab.WINDOW, read(
                    windows, window_fields | ({'H_top1'} if native else set()), seed, ab.WINDOW)),
            )

    held_window = ab.ROSTER | ({'H_top1'} if native else set())
    bridge = bridge_ab29l.single_cell_source(bound, ARM_FIELDS, held_window, raw, native=native)
    existing = None
    if native:
        existing = adapter29l.Existing(bound, bridge_ab29l.NATIVE, 'mm',
                                       adapter29l.DEFINITION, 'held-in-same-decoded-buffer')
    supports = ab.one.Masks(bound, np.array([True, False, False, False]),
                            np.array([False, True, False, False]))

    def confirm(want, obtained, items, fields, held):
        events.append('confirm')
        return (want is expected and obtained is source and not calls
                and items == old.ITEMS and fields == allowed and held == bridge.held)

    def keep(out):
        events.append('keep')
        outputs.append(out)

    entry29l._apply('AutoBot', expected, source, allowed, bridge.held, bridge.take,
                   confirm, keep, support=supports, existing=existing, n=len(KEYS))
    label = 'native' if native else 'no_H'
    check(label + '_confirm_decode_keep', events, ['confirm', 'decode', 'keep'])
    check(label + '_one_unchanged_column_request', calls,
          [(tuple(sorted(ARM_FIELDS)), tuple(sorted(ab.ROSTER)))])
    check(label + '_each_original_row_once', (len(reads), len(set(reads))), (24, 24))
    check(label + '_aggregate_keys', sorted(outputs[0]), sorted((*old.ITEMS, adapter29l.TAG)))
    return outputs[0]


def new_integration():
    check('new_registered_slots', DRAW_ROWS,
          ((0, 0, 0, 1), (1, 0, 0, 0), (0, 1, 1, 1), (1, 0, 1, 1)))
    plain, native = single_cell(False), single_cell(True)
    check('direct_flat_absence', plain[adapter29l.TAG], {'missing': 'H_native_mm'})
    check('legacy_tables_identical', [native[k] == plain[k] for k in old.ITEMS], [True] * len(old.ITEMS))
    # Passing-seed window means are (2, 3) and (8, 0). Using both eligible
    # windows gives (5/2)/4. The paired draw ratios are (3/8, 3/8, 11/8, 11/8).
    check('native_ratio_exact_paired_after_seed_means_including_zero_H',
          native[adapter29l.TAG], {'point': 5 / 8, 'A95': (3 / 8, 11 / 8), 'invalid_draws': 0})


if __name__ == '__main__':
    old.unavailable()
    old.negatives()
    new_integration()
