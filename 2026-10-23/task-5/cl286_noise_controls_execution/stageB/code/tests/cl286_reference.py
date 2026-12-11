"""Independent reference for CL286 gates T and U (spec v0.3 section 4).

Written apart from cl286_forward.py: it does not import that module and does not call its draw / shift / row-building
functions, nor cl131.semantics.build_actions / post_ids / enumerate_actions.  Constants are typed from the frozen
registration (b3245ac1...) section 1 items 2-3, sections 2-3, and addendum 01 (ddf33b5f...) item 3:
  stream  Generator(PCG64(SeedSequence([20261117, experiment, amplitude index, window index])))
  N1 = 1, N2 = 2, N1b = 3; amplitudes N1/N1b 0.1, 0.3, 1.0, 3.0 m; N2 0.01, 0.1 m
  angle  theta = 2 pi u, one scalar random() per angle; delta = amplitude (cos theta, sin theta) in float64
  order  N1: slot o = 1..k, draw r = 0..L-1;  N1b: draw q, then slot o = 1..k;  N2: slots 1..k, then cand 0..L-1
Rows are rebuilt from an object-id -> native-row table (never from an action tensor).
"""
import numpy as np

REG_ROOT = 20261117
REG_EXP = {'N1': 1, 'N2': 2, 'N1b': 3}
REG_AMPS = {'N1': [0.1, 0.3, 1.0, 3.0], 'N1b': [0.1, 0.3, 1.0, 3.0], 'N2': [0.01, 0.1]}
FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
N_SLOTS = 15


# ------------------------------------------------------------------------------------------------ U: vectors
class RefStream:
    """Scalar draws, one random() call per angle, computed here from the registered definition."""

    def __init__(self, method, a, w):
        self.rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([REG_ROOT, REG_EXP[method], a, w])))
        self.amp = np.float64(REG_AMPS[method][a])

    def next(self):
        u = np.float64(self.rng.random())
        th = (u * np.float64(2.0)) * np.float64(np.pi)
        return np.array([self.amp * np.cos(th), self.amp * np.sin(th)], dtype=np.float64)


def ref_keys(method, a, w, slot_ids, cand_ids):
    """Registered key order with the vector of each key.

    N1:  [((q, o, r), object_id, delta)]       N1b: [((q, o), object_id, delta)]       N2: [((n,), object_id, delta)]"""
    occ = [x for x in slot_ids[1:] if x is not None]
    k, Lw = len(occ), len(cand_ids)
    st = RefStream(method, a, w)
    out = []
    if method == 'N1':
        for o in range(1, k + 1):
            for r in range(Lw):
                out.append((((o - 1) * Lw + r, o, r), slot_ids[o], st.next()))
    elif method == 'N1b':
        for q in range(k * Lw):
            for o in range(1, k + 1):
                out.append(((q, o), slot_ids[o], st.next()))
    elif method == 'N2':
        n = 0
        for o in range(1, k + 1):
            out.append(((n,), slot_ids[o], st.next()))
            n += 1
        for i in range(Lw):
            out.append(((n,), cand_ids[i], st.next()))
            n += 1
    else:
        raise ValueError(method)
    return out


# ------------------------------------------------------------------------------------------------ T: rows
def id_table(npz_arrays, slot_ids, cand_ids):
    """object id -> {field: native row} from the cache arrays (s0_* rows by slot, cand_* rows by candidate)."""
    t = {}
    for j, x in enumerate(slot_ids):
        if x is not None:
            t[x] = {f: np.array(npz_arrays['s0_' + f][j], copy=True) for f in FIELDS}
    for i, x in enumerate(cand_ids):
        if x in t:
            raise AssertionError('candidate %r is also a slot id' % (x,))
        t[x] = {f: np.array(npz_arrays['cand_' + f][i], copy=True) for f in FIELDS}
    return t


def shifted(row, delta):
    """One object's four fields after the registered shift (float64 sum, one cast back), via np.where."""
    d = np.asarray(delta, dtype=np.float64)
    valid = np.asarray(row['obj_trajs_mask']) != 0
    out = {'obj_trajs_mask': row['obj_trajs_mask'].copy()}
    for f in ('obj_trajs', 'obj_trajs_pos'):
        src = row[f]
        xy64 = src[:, 0:2].astype(np.float64)
        moved = np.stack([xy64[:, 0] + d[0], xy64[:, 1] + d[1]], axis=1).astype(src.dtype)
        new = src.copy()
        new[:, 0:2] = np.where(valid[:, None], moved, src[:, 0:2])
        out[f] = new
    lp = row['obj_trajs_last_pos'].copy()
    lp64 = row['obj_trajs_last_pos'][0:2].astype(np.float64)
    lp[0:2] = np.array([lp64[0] + d[0], lp64[1] + d[1]], dtype=np.float64).astype(lp.dtype)
    out['obj_trajs_last_pos'] = lp
    return out


def ref_row(table, ids, shifts):
    """Agent tensors (15, ...) for the slot-ordered id list `ids` (None = native padding, zeros)."""
    proto = next(iter(table.values()))
    out = {f: np.zeros((N_SLOTS,) + proto[f].shape, dtype=proto[f].dtype) for f in FIELDS}
    for p, x in enumerate(ids):
        if x is None:
            continue
        r = table[x]
        if x in shifts and shifts[x] is not None:
            r = shifted(r, shifts[x])
        for f in FIELDS:
            out[f][p] = r[f]
    return out


def designated_count(table, ids, shifts):
    """Number of scalar positions the registered shift may change in a row (for the reference's own sanity check)."""
    n = 0
    for x in ids:
        if x is not None and x in shifts and shifts[x] is not None:
            nvalid = int(np.count_nonzero(np.asarray(table[x]['obj_trajs_mask']) != 0))
            n += 2 * nvalid * 2 + 2
    return n


def ref_actions(slot_ids, cand_ids):
    """S0, D(o) for occupied non-target slots, R(o, i) grid when candidates exist; (a_type, o, i) as in the ledger."""
    nv = 0
    while nv < len(slot_ids) and slot_ids[nv] is not None:
        nv += 1
    acts = [(0, -1, -1)]
    acts += [(1, o, -1) for o in range(1, nv)]
    if cand_ids:
        acts += [(2, o, i) for o in range(1, nv) for i in range(len(cand_ids))]
    return acts


def ref_post_ids(slot_ids, cand_ids, a_type, o, i):
    if a_type == 0:
        return list(slot_ids)
    ids = [x for p, x in enumerate(slot_ids) if p != o] + [None]
    if a_type == 2:
        last = max(p for p, x in enumerate(ids) if x is not None) + 1
        ids[last] = cand_ids[i]
    return ids
