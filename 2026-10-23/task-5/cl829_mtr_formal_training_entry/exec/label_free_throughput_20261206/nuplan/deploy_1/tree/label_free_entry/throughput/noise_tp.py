"""TP noise construction for the throughput measurement only (new code; C04/C05 have no noise path).

Construction follows the text of the signature candidate v2 section 8.6.3-4 (dispatch C02): translations of
delta metres; N1 moves one non-target object per try, N1b moves all 31 non-target objects with independent
directions, both with 31L tries per window; N2 is a full replacement ledger (S0, D, R menu) on a window whose
non-target native rows and outside candidate rows were translated by epsilon metres.  The registered random
numbering and output field list live in the noise registrations that C02 cites (cl275 / cl337); those files are
outside this dispatch's access block and were not read.  The numbering below is therefore a declared stand-in:
directions are uniform on [0, 2*pi) from numpy PCG64 seeded by SHA-256 of 'seed|window|method|stream'.
A translation moves x,y of the history feature block [..., 0:2], of obj_trajs_pos and of obj_trajs_last_pos, on
valid frames only, so padded frames stay zero.  Labels/futures are never touched.
"""
import hashlib

import numpy as np

from cl131.common import AGENT_FIELDS

A = 32


def rng_for(seed, window_id, method, stream):
    key = hashlib.sha256(('%d|%s|%s|%s' % (seed, window_id, method, stream)).encode('utf-8')).digest()
    return np.random.Generator(np.random.PCG64(int.from_bytes(key[:16], 'little')))


def translate_rows(rows, slot_index, dxdy):
    """rows: dict field -> array with a leading object axis; moves object `slot_index` by dxdy on valid frames."""
    mask = rows['obj_trajs_mask'][slot_index]
    for f in ('obj_trajs', 'obj_trajs_pos'):
        a = rows[f][slot_index]
        a[mask, 0] += dxdy[0]
        a[mask, 1] += dxdy[1]
    if mask.any():
        rows['obj_trajs_last_pos'][slot_index, 0] += dxdy[0]
        rows['obj_trajs_last_pos'][slot_index, 1] += dxdy[1]


def n1_tries(n_valid, n_cand, seed, window_id):
    """31L single-object tries: slot o in 1..n_valid-1, draw u in 0..L-1; one angle per try."""
    slots = np.repeat(np.arange(1, n_valid, dtype=np.int16), n_cand)
    draws = np.tile(np.arange(n_cand, dtype=np.int32), n_valid - 1)
    angles = rng_for(seed, window_id, 'N1', 'angles').uniform(0.0, 2 * np.pi, size=len(slots))
    return slots, draws, angles


def n1b_tries(n_valid, n_cand, seed, window_id):
    """31L all-object tries: independent angle per (try, non-target slot)."""
    n = (n_valid - 1) * n_cand
    angles = rng_for(seed, window_id, 'N1b', 'angles').uniform(0.0, 2 * np.pi, size=(n, n_valid - 1))
    return np.arange(n, dtype=np.int32), angles


def build_n1(s0, slots, angles, delta, start, stop):
    n = stop - start
    out = {f: np.repeat(s0[f][None], n, axis=0) for f in AGENT_FIELDS}
    for j in range(n):
        th = angles[start + j]
        row = {f: out[f][j] for f in AGENT_FIELDS}
        translate_rows(row, int(slots[start + j]), (np.float32(delta * np.cos(th)), np.float32(delta * np.sin(th))))
    return out


def build_n1b(s0, angles, delta, start, stop, n_valid):
    n = stop - start
    out = {f: np.repeat(s0[f][None], n, axis=0) for f in AGENT_FIELDS}
    for j in range(n):
        row = {f: out[f][j] for f in AGENT_FIELDS}
        for k, o in enumerate(range(1, n_valid)):
            th = angles[start + j, k]
            translate_rows(row, o, (np.float32(delta * np.cos(th)), np.float32(delta * np.sin(th))))
    return out


def check_noise_batch(s0, built, kind, slots=None, start=0):
    """Cheap per-try checks: target row unchanged; N1 changes no row other than its named slot."""
    for f in AGENT_FIELDS:
        tgt = s0[f][0]
        for j in range(len(built[f])):
            if built[f][j, 0].tobytes() != tgt.tobytes():
                raise ValueError('noise changed the target row')
            if kind == 'N1':
                o = int(slots[start + j])
                keep = np.ones(A, dtype=bool)
                keep[o] = False
                if built[f][j][keep].tobytes() != s0[f][keep].tobytes():
                    raise ValueError('N1 changed a row other than its slot')


def perturb_window(arrays, n_valid, epsilon, seed, window_id):
    """N2: translate native non-target rows and every outside candidate row once, independent directions."""
    out = {k: np.array(v, copy=True) for k, v in arrays.items()}
    g = rng_for(seed, window_id, 'N2', 'angles')
    native = {f: out['s0_' + f] for f in AGENT_FIELDS}
    cand = {f: out['cand_' + f] for f in AGENT_FIELDS}
    n_cand = len(cand['obj_trajs'])
    angles = g.uniform(0.0, 2 * np.pi, size=(n_valid - 1) + n_cand)
    for k, o in enumerate(range(1, n_valid)):
        th = angles[k]
        translate_rows(native, o, (np.float32(epsilon * np.cos(th)), np.float32(epsilon * np.sin(th))))
    for i in range(n_cand):
        th = angles[n_valid - 1 + i]
        translate_rows(cand, i, (np.float32(epsilon * np.cos(th)), np.float32(epsilon * np.sin(th))))
    return out, angles.astype(np.float32)
