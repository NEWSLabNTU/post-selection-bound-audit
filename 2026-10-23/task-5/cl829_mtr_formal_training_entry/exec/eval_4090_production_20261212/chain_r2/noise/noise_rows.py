"""MTR binding of the registered noise inputs (registration v1.0 b3245ac1, addendum 01, MTR plan v2 sections 8.6.3-4).  No labels.

The random stream, amplitudes, translation arithmetic and move lists are the functions of the frozen CL286 file, executed from its bytes.
New here: the MTR window (31 other slots), the batch hand-over to the MTR adapter and the per-row record."""
import ast
import hashlib
from pathlib import Path

import numpy as np

FROZEN = Path(__file__).resolve().parent / 'cl286_forward.py'
FROZEN_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'
A_NOISE = 3                                                              # a_type of one N1 / N1b draw (S0 0, D 1, R 2 stay as in the ledger)
METHODS = ('N1', 'N1b', 'N2')


def kernels(fields):
    raw = FROZEN.read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN_SHA:
        raise ValueError('CL286 frozen bytes differ')
    constants, functions = {'ROOT_SEED', 'EXP', 'AMPS', 'XY_FIELDS', 'LAST_FIELD'}, {'n_angles', 'draw_vectors', 'shift_row', 'noise_moves', 'build_noise_rows'}
    nodes = [n for n in ast.parse(raw).body if (isinstance(n, ast.FunctionDef) and n.name in functions)
             or (isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and n.targets[0].id in constants)]
    if len(nodes) != len(constants) + len(functions):
        raise ValueError('CL286 named definitions differ')
    names = {'np': np, 'AGENT_FIELDS': fields}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(FROZEN), 'exec'), names)
    return names


def ordinals(window_ids):
    """Registered window number: rank of the id in UTF-8 byte order over ALL evaluation windows."""
    ordered = sorted(window_ids, key=lambda x: x.encode('utf-8'))
    if len(set(ordered)) != len(ordered):
        raise ValueError('repeated window id')
    return {w: i for i, w in enumerate(ordered)}


def n_rows(method, occupied, candidates):
    return 1 + occupied + occupied * candidates if method == 'N2' else occupied * candidates


def noise_window(E, adapter, meta, arrays, method, amplitude_index, ordinal, zero=False, batch=128):
    """One window of one method and amplitude: (arrays to store, side record)."""
    N = kernels(E.AGENT_FIELDS)
    k, L = sum(x is not None for x in meta['slot_ids']) - 1, len(meta['cand_ids'])
    if L and k != 31:
        raise ValueError('candidates need 31 occupied slots')
    amplitude = 0.0 if zero else N['AMPS'][method][amplitude_index]
    count = N['n_angles'](method, k, L)
    vectors = None if zero else N['draw_vectors'](N['EXP'][method], amplitude_index, ordinal, count, amplitude)
    note = dict(noise=dict(method=method, amplitude_index=amplitude_index, amplitude_m=amplitude, zero=bool(zero), window_ordinal=ordinal, n_angles=count,
                           root_seed=N['ROOT_SEED'], experiment=N['EXP'][method], vectors_sha256=None if vectors is None else hashlib.sha256(vectors.tobytes()).hexdigest()))
    s0 = {f: arrays['s0_' + f] for f in E.AGENT_FIELDS}
    if method == 'N2':
        moved = dict(arrays, **{p + f: arrays[p + f].copy() for p in ('s0_', 'cand_') for f in E.AGENT_FIELDS})
        for prefix, first, size, offset in (('s0_', 1, k, 0), ('cand_', 0, L, k)):
            rows = {f: moved[prefix + f] for f in E.AGENT_FIELDS}
            for i in range(size):
                N['shift_row'](rows, first + i, None if vectors is None else vectors[offset + i])
        out, side = E.run_window(adapter, meta, moved, batch)
        return out, dict(side, **note)
    n, parts, hashes, sizes = k * L, [], [], []
    if not n:
        raise ValueError('a window without candidates has no N1 / N1b draw')
    for start in range(0, n, batch):
        plan = [(q, N['noise_moves'](method, q, k, L, vectors)) for q in range(start, min(start + batch, n))]
        built = N['build_noise_rows'](s0, plan)
        for f in E.AGENT_FIELDS:
            if any(built[f][j, 0].tobytes() != s0[f][0].tobytes() for j in range(len(plan))):
                raise ValueError('target row changed')
        hashes += [E.editor.tensor_digest(built, j) for j in range(len(plan))]
        parts.append(adapter.forward(built, arrays, meta))
        sizes.append(len(plan))
    out = {x: np.concatenate([p[x] for p in parts]) for x in parts[0]}
    q = np.arange(n)
    out.update(a_type=np.full(n, A_NOISE, dtype=np.int8), o_slot=(q // L + 1 if method == 'N1' else np.full(n, -1)).astype(np.int16),
               i_index=(q % L if method == 'N1' else q).astype(np.int32))
    for f in ('center_objects_world', 'map_center', 'track_index_to_predict'):
        out['w_' + f] = arrays['w_' + f]
    return out, dict(meta, n_actions=n, tensor_sha256=hashes, batches=sizes, **note)
