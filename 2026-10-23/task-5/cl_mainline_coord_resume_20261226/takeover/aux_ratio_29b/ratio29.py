"""29B: in-memory native ratio; no input readers or sampling.

Use the original one_pass_k.Bound. Supply columns from the single authorized
decode, before discarding the 28K projection. The custodian remains responsible
for field provenance, units, scope and batch. H is the existing native menu
oracle scalar in mm (including the option not to switch), never recalculated.
"""
from dataclasses import dataclass
import numpy as np
import aux_i as old
from aux_i_key import _same_id as same


@dataclass(frozen=True)
class Column:
    batch: str
    model: str
    keys: tuple
    seeds: tuple
    passed: tuple
    field: str
    values: object   # seed x scenario, in full registered order


def need(ok, message):
    if not ok:
        raise ValueError(message)


def checked(bound, col, name):
    a = bound.axis
    need(type(col) is Column and col.field == name, 'field')
    need(col.batch == bound.batch and col.model == a.model, 'source')
    need(same(col.keys, a.keys), 'key-order')
    need(same(col.seeds, a.seeds), 'seed-order')
    passed = np.asarray(col.passed)
    need(passed.dtype.kind == 'b' and np.array_equal(passed, a.passed), 'gate')
    x = np.asarray(col.values)
    need(x.shape == (len(a.seeds), len(a.keys)), 'coverage')
    if name == 'replaceable':
        need(x.dtype.kind == 'b' and np.all(x == x[0]), 'support')
        return x[0]
    need(x.dtype.kind in 'iuf' and np.isfinite(x).all(), 'mm')
    if name == 'H_native_mm':
        need(np.all(x >= 0), 'negative-H')
    return x.astype(np.float64, copy=False)


def ratio(bound, s, cg, h, eligible):
    """S and CG(F0) are increments relative to the same calibration, in mm."""
    if h is None:
        return dict(missing='H_native_mm')
    a = bound.axis
    gate, draws = a.validate()
    need(type(bound.batch) is str and bound.batch and
         a.model in ('AutoBot', 'NDPNet', 'Wayformer'), 'scope')
    delta = checked(bound, s, 'W1_mm') - checked(bound, cg, 'CG_F0_increment_mm')
    oracle = checked(bound, h, 'H_native_mm')
    own = checked(bound, eligible, 'replaceable')
    if not own.any():
        return dict(missing='no-replaceable-window')
    cols = np.column_stack((delta[gate].mean(axis=0), oracle[gate].mean(axis=0)))
    d, v = old._means(cols, own, draws).T
    out = np.full(d.shape, np.nan)
    np.divide(d, v, out=out, where=v > 0)
    return old._stat(out)
