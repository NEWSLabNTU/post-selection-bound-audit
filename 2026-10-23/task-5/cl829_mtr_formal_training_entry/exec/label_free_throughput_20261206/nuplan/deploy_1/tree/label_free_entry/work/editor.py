"""v0.70 section 3 action semantics on one window, numpy only.

S0: the provenance slots (slot 0 = target, slots 1..n_valid-1 = native Top-K non-target objects, tail = native padding).
D(o): drop o, keep the others' native relative order, compact, pad the tail (native padding = zeros / mask False).
R(o,i): D(o), then i goes into the last occupied slot, i.e. the slot the compaction freed (index n_valid-1); its
         rows are the ones the native transform produced for i (same post-truncation transform, no new argsort).
The target (slot 0) is never deleted.  Derived per-slot quantities (history features, type one-hot, validity, mask,
pos, last_pos) move with the row, so nothing stale stays behind.
"""
import hashlib

import numpy as np

from cl131.common import AGENT_FIELDS, A_S0, A_DEL, A_REP, InvariantFailed

# Scoped MTR adaptation: upstream AutoBot constants remain untouched.
A = 32


def n_valid(slot_ids):
    n = 0
    for x in slot_ids:
        if x is None:
            break
        n += 1
    if any(x is not None for x in slot_ids[n:]):
        raise InvariantFailed('slot ids have a hole: %r' % (slot_ids,))
    return n


def enumerate_actions(slot_ids, cand_ids):
    """S0, one D(o) per occupied non-target slot, and the full K x L grid of R(o,i) (only when L > 0)."""
    nv = n_valid(slot_ids)
    acts = [(A_S0, -1, -1)]
    acts += [(A_DEL, o, -1) for o in range(1, nv)]
    if cand_ids:
        if nv != A:
            raise InvariantFailed('outside candidates exist but S0 is not full (n_valid=%d)' % nv)
        acts += [(A_REP, o, i) for o in range(1, nv) for i in range(len(cand_ids))]
    return acts


def post_ids(slot_ids, kind, o, cand_ids, i):
    ids = list(slot_ids)
    if kind == A_S0:
        return ids
    if o <= 0:
        raise InvariantFailed('the target (slot 0) is never deleted')
    nv = n_valid(slot_ids)
    if not 1 <= o < nv:
        raise InvariantFailed('slot %d is not an occupied non-target slot' % o)
    ids = ids[:o] + ids[o + 1:] + [None]
    if kind == A_REP:
        ids[nv - 1] = cand_ids[i]
    return ids


def check_identity(slot_ids, kind, o, cand_ids, i, center_id):
    """T4: candidate is not the centre, not already present; the post-action identity set is exactly S0 - {o} + {i}."""
    after = post_ids(slot_ids, kind, o, cand_ids, i)
    if after[0] != center_id or slot_ids[0] != center_id:
        raise InvariantFailed('T4: slot 0 is not the centre after %s' % ((kind, o, i),))
    present = [x for x in after if x is not None]
    if len(set(present)) != len(present):
        raise InvariantFailed('T4: duplicate ids after %s: %r' % ((kind, o, i), after))
    before = set(x for x in slot_ids if x is not None)
    expect = set(before)
    if kind != A_S0:
        expect.discard(slot_ids[o])
    if kind == A_REP:
        c = cand_ids[i]
        if c == center_id or c in before:
            raise InvariantFailed('T4: candidate %r is the centre or already in S0' % (c,))
        expect.add(c)
    if set(present) != expect:
        raise InvariantFailed('T4: identity set after %s differs' % ((kind, o, i),))
    return after


def build_actions(s0, cand, actions):
    """Stack the agent tensors of `actions` -> dict field -> (n, A, ...).  s0[f]: (A, ...); cand[f]: (L, ...)."""
    n = len(actions)
    out = {f: np.empty((n,) + s0[f].shape, dtype=s0[f].dtype) for f in AGENT_FIELDS}
    for j, (kind, o, i) in enumerate(actions):
        for f in AGENT_FIELDS:
            src, dst = s0[f], out[f][j]
            if kind == A_S0:
                dst[...] = src
                continue
            dst[:o] = src[:o]
            dst[o:A - 1] = src[o + 1:]
            dst[A - 1] = 0
            if kind == A_REP:
                dst[A - 1] = cand[f][i]   # n_valid == A whenever candidates exist
    return out


def writeback(deleted, o, row):
    """T2: put o's rows back at its original slot; the shifted tail drops the padding row added by D(o)."""
    out = {}
    for f in AGENT_FIELDS:
        d = deleted[f]
        r = np.empty_like(d)
        r[:o] = d[:o]
        r[o] = row[f]
        r[o + 1:] = d[o:A - 1]
        out[f] = r
    return out


def tensor_digest(arrays, j=None):
    h = hashlib.sha256()
    for f in AGENT_FIELDS:
        a = arrays[f] if j is None else arrays[f][j]
        h.update(f.encode() + str(a.dtype).encode() + str(a.shape).encode())
        h.update(np.ascontiguousarray(a).tobytes())
    return h.hexdigest()


def arrays_equal(a, b):
    """Bitwise equality (also for NaN), with dtype and shape."""
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()
