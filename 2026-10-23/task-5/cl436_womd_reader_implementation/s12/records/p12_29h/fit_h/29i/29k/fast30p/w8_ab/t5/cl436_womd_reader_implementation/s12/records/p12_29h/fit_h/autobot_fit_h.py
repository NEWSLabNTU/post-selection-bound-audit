"""P12 AutoBot first fit stage, using one common already-generated target bank."""

from types import SimpleNamespace

import numpy as np

from autobot_p12 import VIEWS, need


TAGS = ('06', '07', '08')
ALPHAS = (0.1, 10.0, 1e3, 1e5, 1e7)


def all_window_utility(keep, positions, increments):
    """CL436 scene-equal mean of fitted increments zero-extended to all windows."""
    keep = np.asarray(keep)
    rows = np.asarray(positions, dtype=np.intp)
    increments = np.asarray(increments)
    need(keep.ndim == 1 and keep.dtype.kind == 'b' and keep.any(), 'utility_support')
    need(rows.ndim == 1 and increments.shape == rows.shape and np.isfinite(increments).all()
         and len(np.unique(rows)) == len(rows) and ((0 <= rows) & (rows < keep.size)).all(),
         'utility_rows')
    full = np.zeros(keep.size)
    full[rows] = increments
    return float(full[keep].mean())


def _array(values, shape, code):
    need(type(values) is np.ndarray and values.dtype == np.float64
         and values.shape == shape and np.isfinite(values).all(), code)
    return values


def _shared_mm(cell, targets):
    need(type(targets) is tuple and len(targets) == len(cell.keys), 'shared_target_support')
    need(tuple(row[0] for row in targets) == cell.keys, 'shared_target_order')
    need(all(type(pin) is str and pin and not y.flags.writeable for _, pin, y in targets),
         'shared_target_origin')
    return np.stack([_array(y, (30, 2), 'shared_target_shape') for _, _, y in targets])


def _validate(cell, rep):
    need(cell.name == 'AutoBot' and cell.columns == VIEWS['all'], 'all_view')
    need(set(rep) == {'columns', 'positions', 'keys', 'folds', 'seeds'}
         and rep['columns'] == VIEWS['replacement'], 'replaceable_view')
    need(rep['positions'] == cell.live and tuple(cell.keys[i] for i in cell.live) == rep['keys']
         and tuple(cell.records[0][i].fold for i in cell.live) == rep['folds'], 'replaceable_support')
    need(tuple(tag for tag, _ in rep['seeds']) == TAGS and len(cell.records) == len(TAGS)
         and len(cell.live) > 0, 'seed_or_empty_support')


def _fit_one(rows, keys, live, rep, target_mm, math):
    n = len(keys)
    fold = np.array([r.fold for r in rows], dtype=np.int64)
    eligible_mask = np.zeros(n, dtype=bool)
    eligible_mask[live] = True
    v0col = VIEWS['all'].index(('v0', 'm/s'))
    v0 = np.array([r.x[v0col] for r in rows])
    need(np.array_equal(v0[live], rep[:, VIEWS['replacement'].index(('v0', 'm/s'))]),
         'replaceable_speed_binding')
    native = np.stack([_array(r.native, (30, 2), 'native_mm') for r in rows])
    error = (native - target_mm) / 1000.
    pos = np.arange(n)
    dev = SimpleNamespace(n=n, fold=fold, v0=v0, repl=eligible_mask, day=pos, rec=pos)
    exclusions = math.z.all_keys(3)
    train = {k: eligible_mask & ~np.isin(fold, sorted(k)) for k in exclusions}
    need(all(mask.any() for mask in train.values()), 'calibration_training_support')
    try:
        tables = math.corrections(dev, error, exclusions, train, True)
    except ValueError:
        raise ValueError('calibration_lookup_support') from None
    outer_keys = tuple(frozenset({int(g)}) for g in fold)
    correction = np.stack([tables[k][i] for i, k in enumerate(outer_keys)])
    residual = error - correction
    folds_live = fold[live]
    cache = {}

    def fit_for(k, alpha):
        key = k, alpha
        if key not in cache:
            mask = ~np.isin(folds_live, sorted(k))
            positions = live[mask]
            fitted_to = np.stack([error[i] - tables[math.z.resid_key(k, fold[i])][i] for i in positions])
            cache[key] = math.q.Ridge(rep[mask], fitted_to.reshape(len(positions), 60), alpha)
        return cache[key]

    priors = {}
    for a in range(5):
        priors[a] = {}
        for alpha in ALPHAS:
            field = np.empty((len(live), 30, 2))
            for g in set(folds_live):
                at = folds_live == g
                key = math.z.model_key(a, g)
                field[at] = fit_for(key, alpha).predict(rep[at]).reshape(-1, 30, 2)
            priors[a][alpha] = field
    p10cuts = {a: math.p.decile_cuts(v0[train[frozenset({a})]]) for a in range(5)}
    p10 = np.array([math.p.stratum_p10(v0[i:i + 1], p10cuts[int(fold[i])])[0] for i in pos])
    return dict(fold=fold, speed_mps=v0, speed_p3=math.p.stratum_p3(v0), speed_p10=p10,
                native_error_m=error, correction_m=correction, calibrated_mm=native - correction * 1000.,
                residual_m=residual, replaceable_prior_m=priors)


def fit_shared_target(cell, rep, targets, math):
    """Compute fold-out calibration and original ridge prior on the two declared supports."""
    _validate(cell, rep)
    target_mm = _shared_mm(cell, targets)
    live = np.asarray(cell.live, dtype=np.intp)
    fold0 = tuple(row.fold for row in cell.records[0])
    result = []
    for (tag, rows), (_, matrix) in zip(zip(TAGS, cell.records), rep['seeds']):
        need(tuple(r.key for r in rows) == cell.keys and tuple(r.fold for r in rows) == fold0
             and tuple(i for i, r in enumerate(rows) if r.positions) == cell.live, 'fit_axis')
        matrix = _array(matrix, (len(live), 36), 'replaceable_feature_shape')
        result.append((tag, _fit_one(rows, cell.keys, live, matrix, target_mm, math)))
    return dict(axis=cell.keys, replaceable_positions=cell.live, seeds=tuple(result))
