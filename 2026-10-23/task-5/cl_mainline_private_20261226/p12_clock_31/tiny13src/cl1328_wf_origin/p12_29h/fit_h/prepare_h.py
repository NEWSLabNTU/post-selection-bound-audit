"""In-memory simulation only. Consume the outputs of intake_h.project and shared."""
from types import SimpleNamespace as NS

import numpy as np

from ..wf29h import COLUMNS, fold_of
from . import kernels as k

TAGS = ("06", "07", "08")


def _need(ok, why):
    if not ok:
        raise ValueError(why)


def _fixed(a, shape, name):
    _need(type(a) is np.ndarray and a.dtype == np.float64 and a.shape == shape
          and not a.flags.writeable and np.isfinite(a).all(), name)


def _axis(cell):
    keys, groups = cell.keys, cell.records
    _need(cell.name == "Wayformer" and cell.columns == COLUMNS, "wf-columns")
    _need(type(keys) is tuple and keys and all(type(s) is str and s for s in keys)
          and len(set(keys)) == len(keys), "wf-axis")
    n = len(keys)
    _need(type(groups) is tuple and len(groups) == len(TAGS) and
          all(type(g) is tuple and len(g) == n for g in groups), "wf-seeds")
    folds = np.array([fold_of(s) for s in keys], dtype=np.int64)
    _need(set(folds) == set(range(k.N_FOLDS)), "wf-fold-support")
    levels = np.empty(n, dtype=np.int64)
    speed = np.empty(n)
    for i, sid in enumerate(keys):
        orig = groups[0][i]
        for group in groups:
            r = group[i]
            _need(r.key == sid and type(r.fold) is int and r.fold == folds[i], "wf-fold-key")
            _need(r.positions == orig.positions and r.actions == orig.actions, "wf-seed-menu")
            size = len(r.positions)
            L = size // 31
            _need(size == 31*L and r.positions == tuple(range(32, 32+size))
                  and len(r.actions) == size, "wf-positions")
            # The common projection already matched the external roster. Here
            # preserve the exact R-axis and guard against reordered marginals.
            if L:
                a = tuple(j for j, _ in r.actions[::L])
                b = tuple(t for _, t in r.actions[:L])
                _need(len(set(a+b)) == 31+L and
                      r.actions == tuple((j, t) for j in a for t in b), "wf-R-order")
            _fixed(r.native, (30, 2), "wf-native-mm")
            _fixed(r.delta, (size, 30, 2), "wf-delta-mm")
            _fixed(r.x, (36,), "wf-F0")
            v = r.x[20]
            _need(np.array_equal(orig.x[:21], r.x[:21]), "wf-shared-history")
            _need(v >= 0 and r.x[19] == L/100. and
                  (r.x[18] == (31+L)/100. if L else
                   (not r.x[:18].any() and r.x[18] in tuple(j/100. for j in range(32)))),
                  "wf-L-history")
        levels[i] = L
        speed[i] = v
    repl = levels >= 1
    _need(cell.live == tuple(np.flatnonzero(repl)), "wf-live")
    ix = np.arange(n)
    return NS(n=n, window_id=keys, day=ix, rec=ix, fold=folds, v0=speed, L=levels, repl=repl)


def _common(dev, bank):
    _need(type(bank) is tuple and len(bank) == dev.n, "one-bank")
    for key, item in zip(dev.window_id, bank):
        _need(type(item) is tuple and len(item) == 3 and item[0] == key
              and type(item[1]) is str and item[1], "bank-order")
        _fixed(item[2], (30, 2), "bank-mm")
    mm = np.stack([item[2] for item in bank])
    mm.setflags(write=False)
    return mm


def _calibrate(rows, dev, allowed, train, target_m, target_mm):
    native = np.stack([r.native for r in rows]) / 1000.
    E = k.finite(native - target_m, (dev.n, 30, 2))
    tables = k.correction_tables(dev, E, allowed, train, strict=True)
    # For every training row also exclude its own fold from the correction.
    R = {K: np.stack([E[i] - tables[k.resid_key(K, g)][i]
                      for i, g in enumerate(dev.fold)]) for K in allowed if len(K) <= 2}
    et = np.stack([tables[frozenset({int(g)})][i] for i, g in enumerate(dev.fold)])
    cal = (native - et)*1000.
    u = target_mm - cal
    return NS(rows=rows, target_mm=target_mm, X=np.stack([r.x for r in rows]),
              Y0_m=native, E_m=E, calibration_m=et, residuals_m=R,
              cal_mm=cal, u_mm=u, baseline_mm=k.corr_gain(E, et))


def prepare(cell, bank):
    """One projected Wayformer cell and exactly one aligned synthetic bank.

    train[K] is for medians and fitting. keep[a] is the full non-a denominator.
    The return stays with the calling process, on the original full axis.
    """
    dev = _axis(cell)
    mm = _common(dev, bank)
    metres = mm / 1000.
    keys = k.all_keys(3)
    allowed = {K: ~np.isin(dev.fold, sorted(K)) for K in keys}
    train = {K: dev.repl & mask for K, mask in allowed.items()}
    _need(all(mask.any() for mask in train.values()), "wf-empty-training")
    cuts = {K: k.decile_cuts(dev.v0[t]) for K, t in train.items()}
    strata = {K: k.stratum_p10(dev.v0, c) for K, c in cuts.items()}
    tier = k.stratum_p3(dev.v0)
    seeds = {tag: _calibrate(rows, dev, allowed, train, metres, mm)
             for tag, rows in zip(TAGS, cell.records)}
    return NS(cell=cell, bank=bank, target_mm=mm, dev=dev, train=train,
              keep=tuple(allowed[frozenset({a})] for a in range(k.N_FOLDS)),
              cuts=cuts, strata=strata, tier=tier, seeds=seeds)


def project_and_prepare(data, world, generate):
    """Use only the common side's generator. No per-seed generation."""
    import intake_h
    cell = intake_h.project(data)
    return prepare(cell, intake_h.shared(cell, world, generate))
