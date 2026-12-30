"""Conditional A26 connection for old_g.fields' second return only.
The registered old AutoBot same_set evidence, axis and draw provenance must
already be bound by the custodian. No three-model intersection is an input.
"""
import numpy as np
from cells_j import aligned, same, need, old, bits, shared, from_h_split


def from_old_projection(axis, pairs, group_keys, nR, lay, split):
    pairs = tuple(pairs)
    cells = aligned(axis,pairs)
    need(axis.model == 'AutoBot' and same(tuple(group_keys),axis.keys), 'H-axis')
    own = bits(shared(axis,cells,'repl'),'repl')
    n = old.checked(nR,own.shape,'iuf','H-count')
    need(np.array_equal(n,shared(axis,cells,'nR')) and (n >= 0).all()
         and (n == np.floor(n)).all() and np.array_equal(n > 0,own),'H-count')
    labels = old.checked(lay,own.shape,'iu','H-layer')
    if own.any():
        lo,hi = np.quantile(n[own],[1/3,2/3])
        need(np.array_equal(labels[own],(n[own]>lo).astype(int)+(n[own]>hi).astype(int)), 'H-layer')
    common = old.checked(split,own.shape,'b','old-split')
    other = own & (labels == 0)
    need(np.array_equal(common,own & (labels != 0)), 'old-split')
    return from_h_split(axis,pairs,axis.keys,common,other)
