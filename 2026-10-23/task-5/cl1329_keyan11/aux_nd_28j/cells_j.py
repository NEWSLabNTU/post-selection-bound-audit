"""Adapters for aligned second-batch Cells. No file access or draw generation.
Use the 28I and 28I_key module directories on sys.path. An Axis is the original
reference, not one reconstructed from group counts. Supply (seed, Cell) pairs
from zip(SEEDS,raw[model]) after the original alignment, with failed seeds kept.
"""
import numpy as np
import aux_i as old
import aux_i_key as revised

need = old.need
same = revised._same_id


def aligned(axis, pairs):
    axis.validate()
    pairs = tuple(pairs)
    need(same(tuple(s for s, c in pairs), axis.seeds), 'seed-order')
    cells = tuple(c for s, c in pairs)
    for c, passed in zip(cells, axis.passed):
        need(same(tuple(c.ids), axis.keys), 'window-order')
        need(type(c.gate) is bool and c.gate == passed, 'seed-pass')
    return cells


def column(a, cells, name):
    rows = []
    for c in cells:
        need(name in c.a, 'missing-' + name)
        rows.append(old.checked(c.a[name], (len(a.keys),), 'iufb', name))
    return np.stack(rows).astype(float)


def bits(x, name):
    need(((x == 0) | (x == 1)).all(), name)
    return x.astype(bool)


def shared(a, cells, name):
    v = column(a, cells, name)
    need((v == v[:1]).all(), 'seed-' + name)
    return v[0]


def increment(a, cells, label):
    if label == 'CG':
        return column(a, cells, 'G:CG|F0') - column(a, cells, 'B')
    need(label in ('S', 'N6'), 'arm')
    return column(a, cells, 'W1' if label == 'S' else 'W4')


def arm(a, cells, label, *, rates=True):
    x = increment(a, cells, label)
    def build(kind='missing', flags=None):
        return revised.Arm(label, a.keys, a.seeds, x, kind, flags)
    if not rates:
        return build()
    if label == 'CG':
        if all('CG|F0' in c.extra.get('acted_counts', {}) for c in cells):
            return build('count_only')
        return build()
    name = 'sact' if label == 'S' else 'nact'
    kinds = [c.extra.get(name + '_kind') for c in cells]
    # A bit is never synthesized from gains. Preserve only sanctioned proxies.
    if any(k is None or name not in c.a for c,k in zip(cells,kinds)):
        return build()
    if a.model == 'NDPNet' and label == 'N6' and 'increment_nonzero' in kinds:
        return build()
    expected = {'AutoBot': ('record_row','increment_nonzero'),
                'NDPNet': ('record_flag','record_flag'),
                'Wayformer': ('increment_nonzero','increment_nonzero')}[a.model][label=='N6']
    need(all(k == expected for k in kinds), 'origin-' + name)
    flags = bits(column(a, cells, name), name)
    return build('proxy' if expected == 'increment_nonzero' else 'record', flags)


def from_g(axis, pairs, k='N6', *, prior_g=None, recorded=None):
    """A25: only the revised function. Optional recorded Arm must be independently
    bound. Strong requires the original picked per-seed arm, never a joint mean.
    """
    cells = aligned(axis, pairs)
    s = arm(axis, cells, 'S')
    need(k in ('N6','CG','strong'), 'comparator')
    if recorded is not None:
        need(k in ('CG','strong') and recorded.label == k and recorded.source == 'record', 'record-only')
        if k == 'CG':
            need(np.array_equal(recorded.increment_mm, increment(axis,cells,k)), 'CG-baseline')
        target = recorded
    elif k == 'strong':
        need(prior_g is None, 'G-unproven')
        return dict(comparator=k, missing='per-seed-selected-arm-and-flags', G_matched=False)
    else:
        target = arm(axis, cells, k)
    return revised.a25(axis, s, target, prior_g=prior_g)


def from_h_split(axis, pairs, group_keys, common, other):
    """A26: pass the original four-model H masks before aggregation."""
    cells = aligned(axis, pairs)
    need(same(tuple(group_keys), axis.keys), 'group-order')
    own = bits(shared(axis,cells,'repl'), 'repl')
    arms = [arm(axis,cells,k,rates=False) for k in ('S','CG','N6')]
    return old.a26(axis, *arms, group_keys=axis.keys, own=own, common4=common, other=other)


def from_h_layers(axis, pairs, group_keys, lay, *, cg_record=None):
    """A27: lay is the raw second output of terciles, not a speed group.
    nR is float64 in Cell.finish even though it counts discrete actions.
    """
    cells = aligned(axis, pairs)
    need(same(tuple(group_keys), axis.keys), 'group-order')
    own = bits(shared(axis,cells,'repl'), 'repl')
    n = shared(axis,cells,'nR')
    need(((n >= 0) & (n < 2**63) & (np.floor(n) == n)).all(), 'nR-integer')
    raw = old.checked(lay, own.shape, 'iu', 'raw-layer')
    labels = np.where(own, raw.astype(np.int64), -1)
    s,cg,n6 = [arm(axis,cells,k) for k in ('S','CG','N6')]
    if cg_record is not None:
        need(cg_record.label == 'CG' and cg_record.source == 'record', 'record-only')
        need(same(cg_record.keys,axis.keys) and same(cg_record.seeds,axis.seeds), 'CG-axis')
        need(np.array_equal(cg_record.increment_mm,cg.increment_mm), 'CG-baseline')
        cg = cg_record
    return old.a27(axis,s,cg,n6,group_keys=axis.keys,nR=n.astype(np.int64),
                   own=own,old_layers=labels)
