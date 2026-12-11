"""CL286 production code: N1 / N1b / N2 noise controls on the formal nuPlan dev cache (spec v0.3 sections 3-5).

Registration v1.0 FROZEN (b3245ac1...) section 1 items 1-3, addendum 01 (ddf33b5f...) items 2-3.
  - perturbation vectors: Generator(PCG64(SeedSequence([20261117, exp, a, w]))), one random() per angle,
    theta = 2*pi*u, delta = amplitude * (cos theta, sin theta), all float64 (numpy.cos / numpy.sin);
  - one object shift: obj_trajs[j, m, 0:2], obj_trajs_pos[j, m, 0:2] (m = obj_trajs_mask[j] as bool) and
    obj_trajs_last_pos[j, 0:2] get the same delta; source -> float64, + delta, one cast back to the source dtype;
  - amplitude exactly 0: no addition at all (bytes kept, -0.0 stays -0.0); rows, batches, storage unchanged;
  - N1 (exp 1): q = (o-1)L + r moves native slot o only; N1b (exp 3): each q moves slots 1..k with k fresh angles;
  - N2 (exp 2): every occupied non-ego slot, then every candidate, one angle each; the perturbed s0 / cand copies go
    through the unchanged cl131.ledger.run_window (formal batches, check_window, adapter, storage format).
Spec-named entry points: draw_vectors, shift_row, build_noise_rows.  The independent T/U reference lives in
tests/cl286_reference.py and does not import this module.
"""
import io
import json
import os
import shutil

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import semantics as S
from cl131.common import (AGENT_FIELDS, A, K, InvariantFailed, append_jsonl, atomic_write_bytes, atomic_write_json,
                          canonical_json, guard_path, load_json, read_jsonl, sha256_file, sha256_json, shard_key,
                          tools_sha256)
from cl131.model_adapter import top1

VERSION = 'cl286-noise-1'
ROOT_SEED = 20261117
EXP = {'N1': 1, 'N2': 2, 'N1b': 3}
AMPS = {'N1': (0.1, 0.3, 1.0, 3.0), 'N1b': (0.1, 0.3, 1.0, 3.0), 'N2': (0.01, 0.1)}
XY_FIELDS = ('obj_trajs', 'obj_trajs_pos')          # per history frame, columns 0:2
LAST_FIELD = 'obj_trajs_last_pos'                   # one row per object, columns 0:2
NOISE_STORE = 'xy30'                                 # N1 / N1b shards: traj[:, :, :30, :2] float32
PAUSE_FREE_BYTES = 70 * (1 << 30)                    # brief: do not write when /mnt/evo has < 70 GB free (GiB, conservative)


class Stop(RuntimeError):
    """A stop condition of spec section 8 (disk, binding, resume mismatch)."""


def code_sha256():
    return sha256_file(os.path.abspath(__file__))


# ------------------------------------------------------------------------------------------------- window order
def window_order(cache_dir):
    """(cache header, cache rows, {window_id: w}); w = position in UTF-8 byte order of all cached window ids."""
    header, rows = CB.cache_index(cache_dir)
    cached = [wid for wid, r in rows.items() if r['status'] == 'cached']
    wids = sorted(cached, key=lambda s: s.encode('utf-8'))
    return header, rows, {wid: w for w, wid in enumerate(wids)}


def window_counts(meta):
    """(k, L): k = n_valid - 1 occupied non-ego slots, L = number of outside candidates."""
    k = S.n_valid(meta['slot_ids']) - 1
    Lw = len(meta['cand_ids'])
    if Lw >= 1 and k != K:
        raise InvariantFailed('%s: candidates exist but k = %d' % (meta['window_id'], k))
    return k, Lw


def n_angles(method, k, Lw):
    if method == 'N1':
        return k * Lw
    if method == 'N1b':
        return k * Lw * k
    if method == 'N2':
        return k + Lw
    raise ValueError(method)


# ------------------------------------------------------------------------------------------------- vectors and shifts
def draw_vectors(exp, a_idx, w_idx, n, amplitude):
    """n displacement vectors (n, 2) float64 in draw order; one random() per angle."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([ROOT_SEED, int(exp), int(a_idx), int(w_idx)])))
    u = rng.random(int(n))
    theta = 2.0 * np.pi * u
    amp = np.float64(amplitude)
    d = np.empty((int(n), 2), dtype=np.float64)
    d[:, 0] = amp * np.cos(theta)
    d[:, 1] = amp * np.sin(theta)
    return d


def shift_row(fields, j, delta):
    """Shift object row j of `fields` (dict field -> array with the object axis first) in place.

    delta None = amplitude 0: nothing is written."""
    if delta is None:
        return
    dx = np.asarray(delta, dtype=np.float64).reshape(2)
    m = np.asarray(fields['obj_trajs_mask'][j]).astype(bool)
    for f in XY_FIELDS:
        x = fields[f][j]
        x[m, 0:2] = (x[m, 0:2].astype(np.float64) + dx).astype(x.dtype)
    lp = fields[LAST_FIELD][j]
    lp[0:2] = (lp[0:2].astype(np.float64) + dx).astype(lp.dtype)


def noise_moves(method, q, k, Lw, deltas):
    """[(slot, delta or None), ...] of draw q."""
    if method == 'N1':
        o = q // Lw + 1
        return [(o, None if deltas is None else deltas[q])]
    if method == 'N1b':
        return [(o, None if deltas is None else deltas[q * k + (o - 1)]) for o in range(1, k + 1)]
    raise ValueError(method)


def build_noise_rows(s0, plan):
    """plan: [(q, [(slot, delta), ...]), ...] -> dict field -> (b, A, ...) new arrays, each row from the native S0."""
    b = len(plan)
    out = {f: np.empty((b,) + s0[f].shape, dtype=s0[f].dtype) for f in AGENT_FIELDS}
    for j, (_, moves) in enumerate(plan):
        row = {f: out[f][j] for f in AGENT_FIELDS}
        for f in AGENT_FIELDS:
            row[f][...] = s0[f]
        for slot, delta in moves:
            shift_row(row, slot, delta)
    return out


def window_map(arrays):
    mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
    ti = np.asarray(arrays['w_track_index_to_predict']).reshape(())
    if int(ti) != 0:
        raise InvariantFailed('track_index_to_predict is %d, not 0' % int(ti))
    return mp, mm


# ------------------------------------------------------------------------------------------------- N1 / N1b forward
def forward_noise_window(adapter, meta, arrays, w_idx, method, a_idx, amplitude, batch_size,
                         mutate=None, observe=None, observe_out=None):
    """All kL draws of one window, batches of the formal size cut at q = 0, B, 2B, ...; None when L = 0.

    mutate(info) -> rows: test copy only (gate K).  observe(info): rows, adapter arguments, objects and float64
    displacements while the rows still carry their keys (gates P/T/U).  observe_out(start, traj, probs): the full
    (b, 6, 60, 5) output before the xy30 crop (gate R)."""
    k, Lw = window_counts(meta)
    n = k * Lw
    if n == 0:
        return None, None
    s0, _ = L.window_batches(meta, arrays)
    mp, mm = window_map(arrays)
    deltas = None if float(amplitude) == 0.0 else draw_vectors(EXP[method], a_idx, w_idx, n_angles(method, k, Lw), amplitude)
    traj = np.empty((n,) + (6, 30, 2), dtype=np.float32)
    probs = np.empty((n, 6), dtype=np.float32)
    for start in range(0, n, batch_size):
        plan = [(q, noise_moves(method, q, k, Lw, deltas)) for q in range(start, min(start + batch_size, n))]
        rows = build_noise_rows(s0, plan)
        b = len(plan)
        info = {'window_id': meta['window_id'], 'w': w_idx, 'method': method, 'a': a_idx, 'amplitude': amplitude,
                'start': start, 'plan': plan, 'rows': rows, 'k': k, 'L': Lw, 's0': s0}
        if mutate is not None:
            rows = mutate(info)
        args = (rows['obj_trajs'], rows['obj_trajs_mask'], np.broadcast_to(mp, (b,) + mp.shape),
                np.broadcast_to(mm, (b,) + mm.shape), np.zeros(b, dtype=np.int64))
        if observe is not None:
            info['args'] = args
            observe(info)
        t, p = adapter.forward(*args)
        if observe_out is not None:
            observe_out(start, t, p)
        traj[start:start + b] = t[:, :, :30, :2]
        probs[start:start + b] = p
    out = {'traj': traj, 'probs': probs, 'top1': top1(probs)}
    side = {'window_id': meta['window_id'], 'w': w_idx, 'method': method, 'exp': EXP[method], 'a': a_idx,
            'amplitude': amplitude, 'k': k, 'L_w': Lw, 'n_rows': n, 'n_angles': n_angles(method, k, Lw),
            'row_order': 'q ascending', 'batch_size': batch_size}
    return out, side


def noise_header(cache_dir, formal_ledger_dir, seed, method, a_idx, amplitude, batch_size, model_identity, extra=None):
    ch, _ = CB.cache_index(cache_dir)
    fh = load_json(os.path.join(formal_ledger_dir, 'HEADER.json'))
    if fh['cache_header_sha256'] != sha256_json(ch):
        raise Stop('formal ledger is bound to another cache')
    h = {'version': VERSION, 'tools_sha256': tools_sha256(), 'cl286_forward_sha256': code_sha256(),
         'cache_header_sha256': sha256_json(ch), 'split': ch['split'],
         'formal_ledger_header_sha256': sha256_file(os.path.join(formal_ledger_dir, 'HEADER.json')),
         'seed': str(seed), 'method': method, 'exp': EXP[method], 'a': a_idx, 'amplitude': float(amplitude),
         'batch_size': int(batch_size), 'store': NOISE_STORE, 'model': model_identity, 'root_seed': ROOT_SEED}
    if extra:
        h.update(extra)
    if int(fh['batch_size']) != int(batch_size):
        raise Stop('batch size %d is not the formal header batch size %d' % (batch_size, fh['batch_size']))
    return h


def _bind_header(out_dir, header):
    hp = os.path.join(out_dir, 'HEADER.json')
    if os.path.exists(hp):
        if sha256_json(load_json(hp)) != sha256_json(header):
            raise Stop('%s holds another header; a changed binding needs a new directory' % out_dir)
    else:
        atomic_write_json(hp, header)


def repair_index(path):
    """Keep this task's own committed prefix: cut a torn last line (no newline / no JSON) before appending."""
    if not os.path.exists(path):
        return 0
    with open(guard_path(path), 'rb') as f:
        data = f.read()
    keep = pos = 0
    while True:
        nl = data.find(b'\n', pos)
        if nl < 0:
            break                      # a fragment without its newline is not committed
        line = data[pos:nl]
        if line.strip():
            try:
                json.loads(line.decode('utf-8'))
            except ValueError:
                break                  # read_jsonl stops here too (common.py:135-147)
        pos = keep = nl + 1
    if keep != len(data):
        with open(path, 'r+b') as f:
            f.truncate(keep)
        return len(data) - keep
    return 0


def disk_guard(path, need_bytes, pause=PAUSE_FREE_BYTES):
    free = shutil.disk_usage(path).free
    if free - int(need_bytes) < pause:
        raise Stop('disk: %d B free at %s, %d B to write, pause line %d B' % (free, path, need_bytes, pause))
    return free


def write_shard(out_dir, index_name, wid, out, side, extra_row):
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(canonical_json(side).encode('utf-8'), dtype=np.uint8), **out)
    data = buf.getvalue()
    disk_guard(out_dir, len(data))
    name = 'w/%s.npz' % shard_key(wid)
    digest = atomic_write_bytes(os.path.join(out_dir, name), data)
    row = dict({'window_id': wid, 'file': name, 'sha256': digest}, **extra_row)
    append_jsonl(os.path.join(out_dir, index_name), row)
    return row, len(data)


def read_noise_shard(out_dir, row):
    """Verified read of one N1/N1b shard: (arrays, side)."""
    p = os.path.join(out_dir, row['file'])
    if sha256_file(p) != row['sha256']:
        raise InvariantFailed('noise shard SHA mismatch: %s' % p)
    with np.load(p, allow_pickle=False) as z:
        arrays = {k: z[k] for k in z.files if k != 'side_json'}
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    return arrays, side


def run_noise(cache_dir, formal_ledger_dir, out_dir, adapter, seed, method, a_idx, batch_size, windows=None,
              amplitude=None, mutate=None, observe=None, observe_out=None, after_commit=None, header_extra=None,
              log=print):
    """One (seed, method, amplitude) share: one shard per window with L >= 1 under out_dir/w/, INDEX.jsonl.

    amplitude=0.0 with a_idx=None is the zero pass (gates P/R): no vector is drawn, nothing is added."""
    if method not in ('N1', 'N1b'):
        raise ValueError(method)
    amplitude = AMPS[method][a_idx] if amplitude is None else float(amplitude)
    if a_idx is None and amplitude != 0.0:
        raise ValueError('a positive amplitude needs its registered index')
    _, crows, widx = window_order(cache_dir)
    os.makedirs(os.path.join(guard_path(out_dir), 'w'), exist_ok=True)
    _bind_header(out_dir, noise_header(cache_dir, formal_ledger_dir, seed, method, a_idx, amplitude, batch_size,
                                       adapter.identity, header_extra))
    ip = os.path.join(out_dir, 'INDEX.jsonl')
    cut = repair_index(ip)
    done = {r['window_id']: r for r in read_jsonl(ip)}
    wanted = sorted(widx, key=lambda s: s.encode('utf-8')) if windows is None else list(windows)
    stats = {'written': 0, 'skipped': 0, 'empty_L0': 0, 'rows': 0, 'bytes': 0, 'index_bytes_cut': cut}
    for wid in wanted:
        crow = crows[wid]
        meta, _ = CB.load_window(cache_dir, dict(crow, npz_file=None))
        k, Lw = window_counts(meta)
        if k * Lw == 0:
            stats['empty_L0'] += 1
            continue
        r = done.get(wid)
        if r is not None and r.get('cache_npz_sha256') == crow['npz_sha256'] and r.get('n_rows') == k * Lw:
            try:
                read_noise_shard(out_dir, r)
                stats['skipped'] += 1
                continue
            except (InvariantFailed, OSError, ValueError, KeyError):
                pass
        _, arrays = CB.load_window(cache_dir, crow)
        out, side = forward_noise_window(adapter, meta, arrays, widx[wid], method, a_idx, amplitude, batch_size,
                                         mutate, observe, observe_out)
        side['cache_npz_sha256'] = crow['npz_sha256']
        side['seed'] = str(seed)
        row, nbytes = write_shard(out_dir, 'INDEX.jsonl', wid, out, side,
                                  {'n_rows': side['n_rows'], 'k': k, 'L_w': Lw, 'cache_npz_sha256': crow['npz_sha256']})
        stats['written'] += 1
        stats['rows'] += side['n_rows']
        stats['bytes'] += nbytes
        if after_commit is not None:
            after_commit(row, side)
    return stats


# ------------------------------------------------------------------------------------------------- N2
def perturb_n2_sources(meta, arrays, w_idx, a_idx, amplitude):
    """Independent copies of s0 / cand, every occupied non-ego slot then every candidate shifted once.

    Returns (s0p, candp, objects) with objects = [(object_id, 's0'|'cand', index, delta or None), ...] in draw order."""
    k, Lw = window_counts(meta)
    s0, cand = L.window_batches(meta, arrays)
    s0p = {f: np.array(s0[f], copy=True) for f in AGENT_FIELDS}
    candp = {f: np.array(cand[f], copy=True) for f in AGENT_FIELDS}
    deltas = None if float(amplitude) == 0.0 else draw_vectors(EXP['N2'], a_idx, w_idx, k + Lw, amplitude)
    objects = []
    for o in range(1, k + 1):
        d = None if deltas is None else deltas[o - 1]
        shift_row(s0p, o, d)
        objects.append((meta['slot_ids'][o], 's0', o, d))
    for i in range(Lw):
        d = None if deltas is None else deltas[k + i]
        shift_row(candp, i, d)
        objects.append((meta['cand_ids'][i], 'cand', i, d))
    return s0p, candp, objects


def n2_window(adapter, meta, arrays, w_idx, a_idx, amplitude, batch_size, store, mutate_src=None, observe=None):
    """One perturbed window: perturbed copies -> unchanged cl131.ledger.run_window (formal batches and storage)."""
    s0p, candp, objects = perturb_n2_sources(meta, arrays, w_idx, a_idx, amplitude)
    if mutate_src is not None:
        s0p, candp = mutate_src(meta, s0p, candp)
    if observe is not None:
        observe({'window_id': meta['window_id'], 'w': w_idx, 'a': a_idx, 'amplitude': amplitude, 'meta': meta,
                 'arrays': arrays, 's0p': s0p, 'candp': candp, 'objects': objects})
    arrays2 = dict(arrays)
    for f in AGENT_FIELDS:
        arrays2['s0_' + f], arrays2['cand_' + f] = s0p[f], candp[f]
    out, side = L.run_window(adapter, meta, arrays2, batch_size, store)
    side['cl286'] = {'a': a_idx, 'amplitude': amplitude, 'w': w_idx, 'n_angles': len(objects)}
    return out, side


def n2_ledger_header(cache_dir, formal_ledger_dir, seed, a_idx, model_identity, amplitude=None, extra=None):
    ch, _ = CB.cache_index(cache_dir)
    fh = load_json(os.path.join(formal_ledger_dir, 'HEADER.json'))
    amp = AMPS['N2'][a_idx] if amplitude is None else amplitude
    h = {'version': L.LEDGER_VERSION, 'tools_sha256': tools_sha256(), 'cache_header_sha256': sha256_json(ch),
         'split': ch['split'], 'model': model_identity, 'batch_size': int(fh['batch_size']), 'store': fh['store'],
         'cl286': {'version': VERSION, 'cl286_forward_sha256': code_sha256(), 'seed': str(seed), 'method': 'N2',
                   'exp': EXP['N2'], 'a': a_idx, 'amplitude': amp, 'root_seed': ROOT_SEED,
                   'formal_ledger_header_sha256': sha256_file(os.path.join(formal_ledger_dir, 'HEADER.json'))}}
    if extra:
        h['cl286'].update(extra)
    if fh['cache_header_sha256'] != h['cache_header_sha256']:
        raise Stop('formal ledger is bound to another cache')
    return h


def run_n2(cache_dir, formal_ledger_dir, out_dir, adapter, seed, a_idx, windows=None, amplitude=None,
           mutate_src=None, observe=None, after_commit=None, header_extra=None, log=print):
    """One perturbed full ledger in the formal format (HEADER.json, LEDGER.jsonl, w/<key>.npz) under out_dir.

    Batches, checks, adapter call and storage are cl131.ledger.run_window on the in-memory perturbed copies with the
    formal batch size and store; the cache is never written.  amplitude=0.0 with a_idx=None is the V zero pass."""
    amp = AMPS['N2'][a_idx] if amplitude is None else float(amplitude)
    _, crows, widx = window_order(cache_dir)
    header = n2_ledger_header(cache_dir, formal_ledger_dir, seed, a_idx, adapter.identity, amp, header_extra)
    B, store = header['batch_size'], header['store']
    os.makedirs(os.path.join(guard_path(out_dir), 'w'), exist_ok=True)
    _bind_header(out_dir, header)
    lp = os.path.join(out_dir, 'LEDGER.jsonl')
    cut = repair_index(lp)
    done = L._ledger_rows(out_dir)
    wanted = sorted(widx, key=lambda s: s.encode('utf-8')) if windows is None else list(windows)
    stats = {'written': 0, 'skipped': 0, 'actions': 0, 'bytes': 0, 'index_bytes_cut': cut}
    for wid in wanted:
        crow = crows[wid]
        meta, _ = CB.load_window(cache_dir, dict(crow, npz_file=None))
        n_plan = len(L.actions_for(meta))
        r = done.get(wid)
        if r is not None and r.get('cache_npz_sha256') == crow['npz_sha256'] and r.get('n_actions') == n_plan:
            try:
                L.load_shard(out_dir, r)
                stats['skipped'] += 1
                continue
            except (InvariantFailed, OSError, ValueError, KeyError):
                pass
        _, arrays = CB.load_window(cache_dir, crow)
        out, side = n2_window(adapter, meta, arrays, widx[wid], a_idx, amp, B, store, mutate_src, observe)
        if side['n_actions'] != n_plan:
            raise InvariantFailed('%s: %d actions, plan %d' % (wid, side['n_actions'], n_plan))
        side['cache_npz_sha256'] = crow['npz_sha256']
        side['cl286']['seed'] = str(seed)
        row, nbytes = write_shard(out_dir, 'LEDGER.jsonl', wid, out, side,
                                  {'n_actions': side['n_actions'], 'cache_npz_sha256': crow['npz_sha256']})
        stats['written'] += 1
        stats['actions'] += side['n_actions']
        stats['bytes'] += nbytes
        if after_commit is not None:
            after_commit(row, side)
    return stats
