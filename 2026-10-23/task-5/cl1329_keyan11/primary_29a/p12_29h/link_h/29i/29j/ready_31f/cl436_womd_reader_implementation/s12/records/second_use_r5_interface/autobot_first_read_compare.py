"""Compare a recomputed AutoBot arm_results event with bound first-read products."""

import numpy as np

from womdr.arms import strip_choice
from womdr.common import Stop, ids_digest


INCREMENT_COLUMNS = {
    'S|F0': 'S_F0_increment_mm',
    'CG|F0': 'CG_F0_increment_mm',
    'N6|F0': 'N6_F0_increment_mm',
    'C|F0': 'C_F0_increment_mm',
}


def fold_choices(rows):
    by_fold = {row['outer_fold']: row['chosen'] for row in rows}
    if len(rows) != 5 or set(by_fold) != set(range(5)):
        raise Stop('first_read_choices', 'expected one selected row for each outer fold')
    return by_fold


def compare_first_read(first_read_rows, first_read_final, first_read_aggregates, *,
                       dev, increments, acted, chosen, s_ledger_row):
    """Compare one seed in RAM, raising Stop on the first mismatch.

    The caller supplies the same seed's verified ARM_GAINS.csv, FINAL_IDS.json
    and SEED_AGGREGATES.json objects from the original Products reader. All
    keyword arguments come from the candidate arm_results event.
    """
    ids = list(dev.window_id)
    if (first_read_final['ids'] != ids or first_read_final['n'] != dev.n
            or first_read_final['ordered_ids_sha256'] != ids_digest(ids)
            or len(first_read_rows) != dev.n):
        raise Stop('first_read_axis', 'final scene roster or count differs')

    for i, row in enumerate(first_read_rows):
        original = (row['scenario_id'], int(row['compact_ordinal']),
                    int(row['fold']), int(row['replaceable']))
        if original != (ids[i], i, dev.fold[i], int(dev.repl[i])):
            raise Stop('first_read_axis', 'scene order, fold or replaceability differs')

    first_read_arms = first_read_aggregates['arms']
    for arm, column in INCREMENT_COLUMNS.items():
        expected = np.array([float(row[column]) for row in first_read_rows], dtype=np.float64)
        if not np.isfinite(expected).all() or not np.array_equal(expected, increments[arm]):
            raise Stop('first_read_increment', arm)
        old_chosen = fold_choices(first_read_arms['per_fold'][arm])
        new_chosen = fold_choices(strip_choice(chosen[arm]))
        if new_chosen != old_chosen:
            raise Stop('first_read_choices', arm)

    old_s_rows = np.array([int(row['S_F0_action_row']) for row in first_read_rows], dtype=np.int64)
    if (not np.array_equal(old_s_rows, s_ledger_row)
            or not np.array_equal(old_s_rows >= 0, acted['S|F0'])):
        raise Stop('first_read_gate', 'S|F0')
    old_c_acted = np.array([row['replaceable'] == '1' for row in first_read_rows], dtype=bool)
    if not np.array_equal(old_c_acted, acted['C|F0']):
        raise Stop('first_read_gate', 'C|F0')
    for arm in ('CG|F0', 'N6|F0'):
        if int(np.count_nonzero(acted[arm])) != first_read_arms['acted_counts'][arm]:
            raise Stop('first_read_gate_count', arm)
