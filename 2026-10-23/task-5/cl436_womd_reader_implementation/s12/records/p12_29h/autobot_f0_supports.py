"""Supply the established full and replaceable CL279 views without padding."""

import numpy as np

from autobot_p12 import (
    CONTEXT, COUNTS, EGO, FEATURE_WRITER, HISTORY, S0_COLUMNS, SEEDS, VIEWS,
    _axis, _csv, _feature_numbers, _ordered, load_prediction_rows, need,
)


def attach_views(source, axis, batches):
    """Return (common all-window payload, compact replaceable feature sidecar).

    Only the all-window payload uses the common row contract. The sidecar
    indexes its replaceable rows by original position, key and fold.
    """
    axis = _axis(axis)
    need(tuple(tag for tag, _ in batches) == ('06', '07', '08'), 'seed_order')
    reference = batches[0][1]
    positions = tuple(i for i, row in enumerate(reference) if row['outside'])
    folds = tuple(row['fold'] for row in reference)
    for _, rows in batches:
        need(tuple(row['key'] for row in rows) == axis
             and tuple(row['fold'] for row in rows) == folds, 'view_axis')
        need(tuple(i for i, row in enumerate(rows) if row['outside']) == positions, 'view_support')

    raw = source.get(None, 'FEATURES_WOMD_HISTORY.csv', 'history', FEATURE_WRITER)
    history = list(_csv(raw, HISTORY))
    _ordered(history, axis)
    all_keys = tuple(name for name, _ in EGO + COUNTS)
    rep_keys = (*(f'ctx_{name}' for name, _ in CONTEXT), *(name for name, _ in COUNTS))
    s0_keys = tuple(name for name, _ in S0_COLUMNS)
    shared_all, shared_rep = [], []
    for i, (row, hist) in enumerate(zip(reference, history)):
        outside = len(row['outside'])
        pool = sum(x is not None for x in row['slots'][1:]) + outside
        need(int(hist['L_w']) == outside and int(hist['N_w']) == pool
             and float(hist['L_w_div_100']) == outside / 100
             and float(hist['N_w_div_100']) == pool / 100, 'feature_pool')
        shared_all.append(_feature_numbers(hist, all_keys))
        if outside:
            shared_rep.append((i, _feature_numbers(hist, rep_keys)))

    all_seeds, rep_seeds = [], []
    for seed, (tag, rows) in zip(SEEDS, batches):
        raw = source.get(seed, f'FEATURES_WOMD_S0_s{seed}.csv', 's0_features', FEATURE_WRITER)
        summaries = list(_csv(raw, ('scenario_id', *s0_keys)))
        _ordered(summaries, axis)
        s0 = [_feature_numbers(row, s0_keys) for row in summaries]
        all_rows = tuple(dict(row, x=np.concatenate((head, tail)))
                         for row, head, tail in zip(rows, shared_all, s0))
        matrix = np.empty((len(positions), len(VIEWS['replacement'])), dtype=np.float64)
        for j, (i, head) in enumerate(shared_rep):
            matrix[j] = np.concatenate((head, s0[i]))
        all_seeds.append((tag, all_rows))
        rep_seeds.append((tag, matrix))
    all_payload = dict(cell='AutoBot', axis=axis, columns=VIEWS['all'], seeds=tuple(all_seeds))
    sidecar = dict(columns=VIEWS['replacement'], positions=positions, keys=tuple(axis[i] for i in positions),
                   folds=tuple(folds[i] for i in positions), seeds=tuple(rep_seeds))
    return all_payload, sidecar


def load_autobot_views(source, axis, cache_sha256, tools_sha256):
    """Load prediction, original fold and both feature supports in one pass."""
    return attach_views(source, axis, load_prediction_rows(source, axis, cache_sha256, tools_sha256))
