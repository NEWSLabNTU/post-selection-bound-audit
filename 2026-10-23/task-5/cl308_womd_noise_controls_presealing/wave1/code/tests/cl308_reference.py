"""Independent reference for CL308 gates T, U, K, V and the identity map (spec v0.2 sections 3-4).

Written apart from cl308_forward.py: it does not import that module, nor cl131.semantics / cl131.ledger, and does not
call any production sampler, displacement routine, row builder or action enumerator.  Constants are typed from the
frozen registration (b3245ac1...) section 1 items 2-3 and addendum 01 (ddf33b5f...) item 3 as fixed in
SPEC_CL308_v0_2.md section 3:
  stream  Generator(PCG64(SeedSequence([20261117, experiment, amplitude index, w]))), w = lexical ordinal
  N1 = 1, N2 = 2, N1b = 3; N1/N1b 0.1, 0.3, 1.0, 3.0 m; N2 0.01, 0.1 m
  angle   one scalar random() per angle, theta = 2 pi u, delta = a (cos theta, sin theta), float64
  order   N1: slot o = 1..k, r = 0..L-1; N1b: q, then slot 1..k; N2: slots 1..k, then candidates 0..L-1
Expected rows are assembled from an object-id -> native-row table built from a separate read of the cache.
"""
import hashlib
import io
import json

import numpy as np

REG_ROOT = 20261117
REG_EXP = {'N1': 1, 'N2': 2, 'N1b': 3}
REG_AMPS = {'N1': [0.1, 0.3, 1.0, 3.0], 'N1b': [0.1, 0.3, 1.0, 3.0], 'N2': [0.01, 0.1]}
FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
N_SLOTS = 15


# ------------------------------------------------------------------------------------------------ roster
def ref_lexical(windows_jsonl_bytes):
    """Lexical ordinal w of every scenario id (literal UTF-8 bytes ascending), computed from the raw index bytes."""
    ids = [json.loads(l)['scenario_id'] for l in windows_jsonl_bytes.decode('utf-8').splitlines() if l.strip()]
    assert len(set(ids)) == len(ids)
    enc = sorted(x.encode('utf-8') for x in ids)
    return {b.decode('utf-8'): i for i, b in enumerate(enc)}


def ref_counts(slot_ids, cand_ids):
    occ = [x for x in slot_ids[1:] if x is not None]
    return len(occ), len(cand_ids)


# ------------------------------------------------------------------------------------------------ U: vectors
def ref_vectors(method, a, w, n):
    """n registered vectors in draw order: scalar draws, per-scalar cos/sin."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([REG_ROOT, REG_EXP[method], a, w])))
    amp = np.float64(REG_AMPS[method][a])
    out = np.empty((n, 2), dtype=np.float64)
    two, pi = np.float64(2.0), np.float64(np.pi)
    rnd, cos, sin = rng.random, np.cos, np.sin
    for j in range(n):
        th = (np.float64(rnd()) * two) * pi
        out[j, 0] = amp * cos(th)
        out[j, 1] = amp * sin(th)
    return out


def ref_keys(method, k, L):
    """Registered key order: N1 (q, o, r) per vector; N1b (q, o) per vector; N2 (n, slot-or-candidate)."""
    if method == 'N1':
        return [((o - 1) * L + r, o, r) for o in range(1, k + 1) for r in range(L)]
    if method == 'N1b':
        return [(q, o) for q in range(k * L) for o in range(1, k + 1)]
    if method == 'N2':
        return [('slot', o) for o in range(1, k + 1)] + [('cand', i) for i in range(L)]
    raise ValueError(method)


# ------------------------------------------------------------------------------------------------ T: rows
def ref_load(npz_bytes):
    with np.load(io.BytesIO(npz_bytes), allow_pickle=False) as z:
        return {k: np.array(z[k]) for k in z.files}


def id_table(arrays, slot_ids, cand_ids):
    t = {}
    for j, x in enumerate(slot_ids):
        if x is not None:
            t[x] = {f: np.array(arrays['s0_' + f][j]) for f in FIELDS}
    for i, x in enumerate(cand_ids):
        assert x not in t, 'candidate is also a slot id'
        t[x] = {f: np.array(arrays['cand_' + f][i]) for f in FIELDS}
    return t


def ref_shift_many(row, D):
    """One object's four fields under each vector in D (n, 2): float64 sum per component, one cast back."""
    n = D.shape[0]
    valid = np.asarray(row['obj_trajs_mask']) != 0                       # (F,)
    out = {'obj_trajs_mask': np.broadcast_to(row['obj_trajs_mask'], (n,) + row['obj_trajs_mask'].shape)}
    for f in ('obj_trajs', 'obj_trajs_pos'):
        src = row[f]                                                       # (F, C)
        new = np.repeat(src[None], n, axis=0)
        for c in (0, 1):
            col = src[:, c].astype(np.float64)[None, :] + D[:, c][:, None]  # (n, F)
            new[:, :, c] = np.where(valid[None, :], col.astype(src.dtype), src[None, :, c])
        out[f] = new
    lp = np.repeat(row['obj_trajs_last_pos'][None], n, axis=0)
    for c in (0, 1):
        lp[:, c] = (np.float64(row['obj_trajs_last_pos'][c]) + D[:, c]).astype(lp.dtype)
    out['obj_trajs_last_pos'] = lp
    return out


def ref_unshifted(table, ids):
    proto = next(iter(table.values()))
    out = {f: np.zeros((N_SLOTS,) + proto[f].shape, dtype=proto[f].dtype) for f in FIELDS}
    for p, x in enumerate(ids):
        if x is not None:
            for f in FIELDS:
                out[f][p] = table[x][f]
    return out


def ref_noise_rows(table, slot_ids, method, k, L, q0, q1, V):
    """Expected rows q0..q1-1.  V: reference vectors of the window in draw order (None = zero amplitude)."""
    base = ref_unshifted(table, slot_ids)
    b = q1 - q0
    E = {f: np.repeat(base[f][None], b, axis=0) for f in FIELDS}
    if V is None:
        return E
    q = np.arange(q0, q1)
    if method == 'N1':
        slot = q // L + 1
        for o in sorted(set(slot.tolist())):
            sel = np.flatnonzero(slot == o)
            sh = ref_shift_many(table[slot_ids[o]], V[q[sel]])
            for f in FIELDS:
                E[f][sel, o] = sh[f]
    else:
        for o in range(1, k + 1):
            sh = ref_shift_many(table[slot_ids[o]], V[q * k + (o - 1)])
            for f in FIELDS:
                E[f][:, o] = sh[f]
    return E


def ref_actions(slot_ids, cand_ids):
    nv = 0
    while nv < len(slot_ids) and slot_ids[nv] is not None:
        nv += 1
    acts = [(0, -1, -1)] + [(1, o, -1) for o in range(1, nv)]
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


class N2Reference:
    """Gathers expected N2 action rows from a stacked object table (row 0 = native zero padding)."""

    def __init__(self, table, slot_ids, cand_ids, vectors):
        self.slot_ids, self.cand_ids = slot_ids, cand_ids
        objs = [x for x in slot_ids if x is not None] + list(cand_ids)
        self.pos = {x: j + 1 for j, x in enumerate(objs)}
        proto = table[objs[0]]
        self.stack = {f: np.zeros((len(objs) + 1,) + proto[f].shape, dtype=proto[f].dtype) for f in FIELDS}
        for x in objs:
            row = table[x]
            if vectors is not None and x in vectors:
                row = {f: v[0] for f, v in ref_shift_many(row, vectors[x][None]).items()}
            for f in FIELDS:
                self.stack[f][self.pos[x]] = row[f]

    def rows(self, actions):
        idx = np.zeros((len(actions), N_SLOTS), dtype=np.int64)
        post = []
        for j, (t, o, i) in enumerate(actions):
            ids = ref_post_ids(self.slot_ids, self.cand_ids, t, o, i)
            post.append(ids)
            idx[j] = [0 if x is None else self.pos[x] for x in ids]
        return {f: self.stack[f][idx] for f in FIELDS}, post


def digest4(rows):
    h = hashlib.sha256()
    for f in FIELDS:
        a = np.ascontiguousarray(rows[f])
        h.update(f.encode() + str(a.dtype).encode() + str(a.shape).encode() + a.tobytes())
    return h.hexdigest()


def same_bits(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and \
        np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()


# ------------------------------------------------------------------------------------------------ prefix masks
def ref_prefix_mask(method, k, L):
    """Rows marked for the aligned 32-candidate prefix: N1 r < 32 for each slot, N1b q < 448 (= 14 x 32)."""
    if L < 32:
        return None
    q = np.arange(k * L)
    return (q % L < 32) if method == 'N1' else (q < 448)
