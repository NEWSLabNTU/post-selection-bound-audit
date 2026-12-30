"""PC-only, in-memory AutoBot A26 support adapter for one_pass_k.

The keeper supplies independently authenticated evidence for the old H split.
This module compares evidence and proposed routing before take(), not signatures.
No readers, credentials, fitted quantities or additional data requests here.
"""
from dataclasses import dataclass

import numpy as np
import one_pass_k as op


@dataclass(frozen=True)
class SameLayer:
    """Historical whole-mask comparison to the AutoBot legal-count layer."""
    bound: op.Bound
    reference: str
    layer: int
    same_set: bool


@dataclass(frozen=True)
class OriginalH:
    """Independent keeper projection. 'groups' is op.Masks or SameLayer."""
    models: tuple
    groups: object


def _bits(values, n):
    v = np.asarray(values)
    op.need(v.shape == (n,) and v.dtype.kind == 'b', 'H-original-bits')
    return tuple(map(bool, v))


def admit(scope, original, proposal=None):
    """Return support= for op.reduce_once. Missing evidence keeps A26 missing.

    When a downstream proposal already exists, compare it with the keeper's
    independently supplied original. Never resolve a disagreement by retry.
    The keeper binds every SameLayer to this batch's original eligibility,
    legal R counts, key order, passing seeds and draw table before calling.
    """
    if original is None:
        op.need(proposal is None, 'H-unverified')
        return None
    op.need('A26' in scope.items and scope.bound.axis.model == 'AutoBot', 'H-purpose')
    op.need(type(original) is OriginalH and type(original.models) is tuple
            and len(original.models) == 4 and set(original.models) ==
            {'NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer'}, 'H-original-family')
    h = original.groups
    op.need(type(h) in (op.Masks, SameLayer), 'H-original-route')
    op._match(scope.bound, h.bound)
    n = len(h.bound.axis.keys)
    if type(h) is SameLayer:
        op.need(type(h.reference) is str and h.reference.strip()
                and h.same_set is True and type(h.layer) is int and h.layer == 0,
                'H-same-layer')
        if proposal is not None:
            op.need(type(proposal) is op.SameSet, 'H-route')
            op._match(h.bound, proposal.bound)
            op.need(op.same(h.reference, proposal.reference), 'H-reference')
        return op.SameSet(h.bound, h.reference)
    common, other = (_bits(t, n) for t in (h.common4, h.other))
    op.need(not any(x and y for x, y in zip(common, other)), 'H-overlap')
    if proposal is not None:
        op.need(type(proposal) is op.Masks, 'H-route')
        op._match(h.bound, proposal.bound)
        op.need(common == _bits(proposal.common4, n), 'H-common')
        op.need(other == _bits(proposal.other, n), 'H-other')
    # Immutable copies. aux_i.a26 still checks their union against actual own.
    return op.Masks(h.bound, common, other)
