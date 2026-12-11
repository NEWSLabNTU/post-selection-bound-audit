"""CL308 producer: N1 / N1b / N2 noise controls on the WOMD formal cache (spec v0.2 sections 3-5).

Registration v1.0 FROZEN (b3245ac1...) section 1 items 1-3; addendum 01 (ddf33b5f...) items 2-3; SPEC_CL308_v0_2 3:
  vectors  Generator(PCG64(SeedSequence([20261117, experiment, amplitude index, w]))), w = zero-based lexical
           ordinal of the scenario id among all 5,858 cached scenes; one scalar uniform u per angle, theta = 2 pi u,
           delta = a (cos theta, sin theta) in float64 with numpy cos/sin;
  shift    valid history obj_trajs[..., 0:2], obj_trajs_pos[..., 0:2] and obj_trajs_last_pos[0:2] of the object:
           source -> float64, + delta, one cast back; amplitude 0 adds nothing (bytes, including -0.0, kept);
  N1  (1)  for o = 1..k, r = 0..L-1: q = (o-1)L + r moves slot o only, one angle per q;
  N1b (3)  for q = 0..kL-1: k angles in ascending slot order, all k objects move; one row per q;
  N2  (2)  per scene: one angle per occupied slot (ascending), then per outside candidate (stored order); the
           shifted sources go through the formal action builder and batches (cl131 semantics / ledger) unchanged.
Batches: N1/N1b consecutive q of one scene, min(B, remaining) rows, no padding; N2 the formal main-action slices
at 0, B, 2B, ...  Outputs per window shard: N1/N1b traj (rows,6,30,2) float32, probs (rows,6) float32, top1 int16;
N2 the six main action fields traj, probs, top1, a_type, o_slot, i_index.  The independent T/U/K reference is
tests/cl308_reference.py, which does not import this module.
"""
import io
import json
import os
import zipfile

import cl308_common as C
from cl308_common import np, Stop

from cl131 import ledger as L          # noqa: E402  (formal action builder, batch cut and checks)
from cl131 import semantics as S       # noqa: E402
from cl131.model_adapter import top1   # noqa: E402

VERSION = 'cl308-noise-producer-1'
XY_FIELDS = ('obj_trajs', 'obj_trajs_pos')


# ------------------------------------------------------------------------------------------------ vectors
def n_angles(method, k, Lw):
    return {'N1': k * Lw, 'N1b': k * Lw * k, 'N2': k + Lw}[method]


def draw_vectors(exp, a_idx, w, n, amplitude):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([C.ROOT_SEED, int(exp), int(a_idx), int(w)])))
    u = rng.random(int(n))
    theta = 2.0 * np.pi * u
    amp = np.float64(amplitude)
    d = np.empty((int(n), 2), dtype=np.float64)
    d[:, 0] = amp * np.cos(theta)
    d[:, 1] = amp * np.sin(theta)
    return d


def _shift_block(block_xy, valid, delta):
    """block_xy (..., F, 2) source dtype, valid (..., F) bool, delta (..., 2) float64 broadcast over frames."""
    moved = (block_xy.astype(np.float64) + delta[..., None, :]).astype(block_xy.dtype)
    return np.where(valid[..., None], moved, block_xy)


def build_noise_batch(s0, method, q0, q1, k, Lw, deltas):
    """Rows q0..q1-1 of one window as fresh copies of the native S0, shifted per the method; deltas None = zero."""
    b = q1 - q0
    rows = {f: np.repeat(s0[f][None], b, axis=0) for f in C.AGENT_FIELDS}
    if deltas is None:
        return rows
    mask = s0['obj_trajs_mask'].astype(bool)
    q = np.arange(q0, q1)
    if method == 'N1':
        o = q // Lw + 1
        d = deltas[q]                                         # (b, 2)
        ar = np.arange(b)
        valid = mask[o]                                       # (b, F)
        for f in XY_FIELDS:
            rows[f][ar, o, :, 0:2] = _shift_block(s0[f][o][:, :, 0:2], valid, d)
        lp = s0['obj_trajs_last_pos'][o][:, 0:2]
        rows['obj_trajs_last_pos'][ar, o, 0:2] = (lp.astype(np.float64) + d).astype(lp.dtype)
    elif method == 'N1b':
        d = deltas[q0 * k:q1 * k].reshape(b, k, 2)           # draw q, then slot 1..k
        valid = np.broadcast_to(mask[1:k + 1], (b, k) + mask.shape[1:])
        for f in XY_FIELDS:
            src = np.broadcast_to(s0[f][1:k + 1][None, :, :, 0:2], (b, k) + s0[f].shape[1:2] + (2,))
            rows[f][:, 1:k + 1, :, 0:2] = _shift_block(src, valid, d)
        lp = s0['obj_trajs_last_pos'][1:k + 1, 0:2][None]
        rows['obj_trajs_last_pos'][:, 1:k + 1, 0:2] = (lp.astype(np.float64) + d).astype(lp.dtype)
    else:
        raise ValueError(method)
    return rows


def window_counts(meta):
    sl = meta['slot_ids']
    k = S.n_valid(sl) - 1
    return k, len(meta['cand_ids'])


def map_args(arrays, b):
    mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
    return np.broadcast_to(mp, (b,) + mp.shape), np.broadcast_to(mm, (b,) + mm.shape)


# ------------------------------------------------------------------------------------------------ N1 / N1b
def forward_noise_window(adapter, meta, arrays, w, method, a_idx, amplitude, B, mutate=None, observe=None,
                         observe_out=None):
    """All kL rows of one window; returns (out or None when kL == 0, side)."""
    k, Lw = window_counts(meta)
    n = k * Lw
    side = {'scenario_id': meta['scenario_id'], 'w': w, 'method': method, 'exp': C.EXP[method], 'a': a_idx,
            'amplitude': float(amplitude), 'k': k, 'L': Lw, 'n_rows': n, 'n_angles': n_angles(method, k, Lw),
            'batch_size': B, 'n_batches': -(-n // B)}
    if n == 0:
        return None, side
    s0 = {f: arrays['s0_' + f] for f in C.AGENT_FIELDS}
    deltas = None if float(amplitude) == 0.0 else draw_vectors(C.EXP[method], a_idx, w, n_angles(method, k, Lw),
                                                              amplitude)
    traj = np.empty((n, 6, 30, 2), dtype=np.float32)
    probs = np.empty((n, 6), dtype=np.float32)
    for start in range(0, n, B):
        stop = min(start + B, n)
        rows = build_noise_batch(s0, method, start, stop, k, Lw, deltas)
        b = stop - start
        if mutate is not None:
            rows = mutate({'scenario_id': meta['scenario_id'], 'w': w, 'start': start, 'stop': stop, 'rows': rows})
        mp, mm = map_args(arrays, b)
        args = (rows['obj_trajs'], rows['obj_trajs_mask'], mp, mm, np.zeros(b, dtype=np.int64))
        if observe is not None:
            observe({'scenario_id': meta['scenario_id'], 'w': w, 'method': method, 'a': a_idx, 'start': start,
                     'stop': stop, 'rows': rows, 'args': args, 'deltas': deltas, 'k': k, 'L': Lw})
        t, p = adapter.forward(*args)
        if observe_out is not None:
            observe_out(start, t, p)
        traj[start:stop] = t[:, :, :30, :2]
        probs[start:stop] = p
    return {'traj': traj, 'probs': probs, 'top1': top1(probs)}, side


# ------------------------------------------------------------------------------------------------ N2
def perturb_n2_sources(meta, arrays, w, a_idx, amplitude):
    """Fresh copies of s0 / cand; every occupied slot then every candidate shifted once.  objects: draw order."""
    k, Lw = window_counts(meta)
    s0p = {f: np.array(arrays['s0_' + f], copy=True) for f in C.AGENT_FIELDS}
    candp = {f: np.array(arrays['cand_' + f], copy=True) for f in C.AGENT_FIELDS}
    deltas = None if float(amplitude) == 0.0 else draw_vectors(C.EXP['N2'], a_idx, w, k + Lw, amplitude)
    objects = []
    for src, n0, cnt, ids in ((s0p, 1, k, meta['slot_ids']), (candp, 0, Lw, meta['cand_ids'])):
        if cnt == 0 or deltas is None:
            objects += [(ids[n0 + j], 's0' if src is s0p else 'cand', n0 + j, None) for j in range(cnt)]
            continue
        off = 0 if src is s0p else k
        d = deltas[off:off + cnt]
        sl = slice(n0, n0 + cnt)
        valid = src['obj_trajs_mask'][sl].astype(bool)
        for f in XY_FIELDS:
            src[f][sl, :, 0:2] = _shift_block(src[f][sl, :, 0:2], valid, d)
        lp = src['obj_trajs_last_pos'][sl, 0:2]
        src['obj_trajs_last_pos'][sl, 0:2] = (lp.astype(np.float64) + d).astype(lp.dtype)
        objects += [(ids[n0 + j], 's0' if src is s0p else 'cand', n0 + j, d[j]) for j in range(cnt)]
    return s0p, candp, objects


def n2_window(adapter, meta, arrays, w, a_idx, amplitude, B, mutate_src=None, observe=None, observe_out=None):
    """Formal main actions on the shifted sources: cl131.ledger.run_window's batch cut, builder, checks and adapter
    call (ledger.py:77-103), without the per-action side digests; returns the six action fields."""
    s0p, candp, objects = perturb_n2_sources(meta, arrays, w, a_idx, amplitude)
    if mutate_src is not None:
        s0p, candp = mutate_src(meta, s0p, candp)
    acts = L.actions_for(meta)
    n = len(acts)
    traj = np.empty((n, 6, 30, 2), dtype=np.float32)
    probs = np.empty((n, 6), dtype=np.float32)
    ti = int(np.asarray(arrays['w_track_index_to_predict']).reshape(()))
    if ti != 0:
        raise Stop('track_index_to_predict %d' % ti)
    for start in range(0, n, B):
        chunk = acts[start:start + B]
        built = S.build_actions(s0p, candp, chunk)
        L.check_window(meta, s0p, candp, chunk, built)
        b = len(chunk)
        mp, mm = map_args(arrays, b)
        args = (built['obj_trajs'], built['obj_trajs_mask'], mp, mm, np.zeros(b, dtype=np.int64))
        if observe is not None:
            observe({'scenario_id': meta['scenario_id'], 'w': w, 'a': a_idx, 'start': start, 'chunk': chunk,
                     'built': built, 'args': args, 'objects': objects, 's0p': s0p, 'candp': candp})
        t, p = adapter.forward(*args)
        if observe_out is not None:
            observe_out(start, t, p)
        traj[start:start + b] = t[:, :, :30, :2]
        probs[start:start + b] = p
    out = {'traj': np.ascontiguousarray(traj), 'probs': probs, 'top1': top1(probs),
           'a_type': np.array([x[0] for x in acts], dtype=np.int8),
           'o_slot': np.array([x[1] for x in acts], dtype=np.int16),
           'i_index': np.array([x[2] for x in acts], dtype=np.int32)}
    side = {'scenario_id': meta['scenario_id'], 'w': w, 'method': 'N2', 'exp': C.EXP['N2'], 'a': a_idx,
            'amplitude': float(amplitude), 'k': window_counts(meta)[0], 'L': window_counts(meta)[1], 'n_rows': n,
            'n_angles': len(objects), 'batch_size': B, 'n_batches': -(-n // B)}
    return out, side


# ------------------------------------------------------------------------------------------------ shard I/O
def npz_bytes(arrays, fields):
    """Deterministic NPZ (stored, fixed timestamps) holding exactly `fields` in sorted order."""
    if sorted(arrays) != sorted(fields):
        raise Stop('shard fields %s, expected %s' % (sorted(arrays), sorted(fields)))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_STORED) as zf:
        for name in sorted(fields):
            a = np.ascontiguousarray(arrays[name])
            inner = io.BytesIO()
            np.lib.format.write_array(inner, a, allow_pickle=False)
            zi = zipfile.ZipInfo(name + '.npy', date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_STORED
            zf.writestr(zi, inner.getvalue())
    return buf.getvalue()


def read_shard(path, expect_sha=None):
    data = open(path, 'rb').read()
    digest = C.sha256_bytes(data)
    if expect_sha is not None and digest != expect_sha:
        raise Stop('shard SHA differs: %s' % path)
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        arrays = {k: z[k] for k in z.files}
    return arrays, digest, len(data)


def shard_name(roster, sid):
    return 'w/' + os.path.basename(roster.rows[sid]['npz_file'])


def partition_header(roster, seed, method, a_idx, producer, extra=None):
    h = {'version': VERSION, 'seed': seed, 'method': method, 'exp': C.EXP[method], 'a': a_idx,
         'amplitude': C.AMPS[method][a_idx], 'root_seed': C.ROOT_SEED, 'batch_size': C.EXPECT['batch_size'],
         'store': 'xy30', 'fields': list(C.NPZ_FIELDS[method]), 'row_order': 'q ascending' if method != 'N2'
         else 'formal main-action order (native, deletions, replacements o outermost)',
         'cache_windows_sha256': C.WINDOWS_SHA, 'formal_ledger': {k: v for k, v in C.LEDGER_SHA[seed].items()},
         'checkpoint': C.CHECKPOINT[seed], 'tools_sha256': C.TOOLS_SHA, 'producer': producer,
         'window_order': 'lexical UTF-8 byte order of scenario_id (w ascending)'}
    if extra:
        h.update(extra)
    return h


def run_partition(roster, seed, method, a_idx, adapter, out_dir, producer, windows=None, amplitude=None,
                  mutate=None, mutate_src=None, observe=None, after_commit=None, header_extra=None,
                  stop_after=None):
    """One (seed, method, amplitude) partition: one shard per window with rows, an explicit zero-count index entry
    for N1/N1b windows with kL = 0, INDEX.jsonl appended after each committed shard.  Resumable at window bounds."""
    amp = C.AMPS[method][a_idx] if amplitude is None else float(amplitude)
    B = C.EXPECT['batch_size']
    os.makedirs(os.path.join(out_dir, 'w'), exist_ok=True)
    header = partition_header(roster, seed, method, a_idx, producer, header_extra)
    if amplitude is not None:
        header['amplitude'] = amp
    hp = os.path.join(out_dir, 'HEADER.json')
    hb = (json.dumps(header, indent=1, sort_keys=True) + '\n').encode('utf-8')
    if os.path.exists(hp):
        if open(hp, 'rb').read() != hb:
            raise Stop('%s holds another header; a changed binding needs a new directory' % out_dir)
    else:
        C.write_new(hp, hb)
    ip = os.path.join(out_dir, 'INDEX.jsonl')
    committed, torn = C.cut_torn_tail(ip)
    done = {}
    for r in committed:
        if r['scenario_id'] in done:
            raise Stop('index lists %s twice' % r['scenario_id'])
        done[r['scenario_id']] = r
    wanted = None if windows is None else set(windows)
    order = roster.lexical if wanted is None else [x for x in roster.lexical if x in wanted]
    if committed and committed[-1].get('file'):          # reconcile the last complete commit by digest
        last = committed[-1]
        if C.sha256_file(os.path.join(out_dir, last['file'])) != last['sha256']:
            raise Stop('%s: last committed shard digest differs' % last['scenario_id'])
    stats = {'written': 0, 'resumed': len(done), 'zero_count': 0, 'rows': 0, 'bytes': 0, 'torn_index_bytes': torn,
             'orphans_adopted': 0}
    for n_done, sid in enumerate(order):
        if stop_after is not None and stats['written'] >= stop_after:
            stats['stopped_early'] = True
            break
        C.check_yield()
        w = roster.w[sid]
        k, Lw = roster.k[sid], roster.L[sid]
        name = shard_name(roster, sid)
        path = os.path.join(out_dir, name)
        if sid in done:
            r = done[sid]
            if r['n_rows'] and not os.path.exists(path):
                raise Stop('%s: committed shard missing' % sid)
            continue
        if method != 'N2' and k * Lw == 0:
            if os.path.exists(path):
                raise Stop('%s: unexpected shard for a zero-count window' % sid)
            rec = {'scenario_id': sid, 'w': w, 'k': k, 'L': Lw, 'n_rows': 0, 'q': [0, 0], 'file': None,
                   'sha256': None, 'bytes': 0, 'cache_npz_sha256': roster.rows[sid]['npz_sha256']}
            C.append_line(ip, rec)
            stats['zero_count'] += 1
            continue
        meta, arrays = roster.load(sid)
        if method == 'N2':
            out, side = n2_window(adapter, meta, arrays, w, a_idx, amp, B, mutate_src=mutate_src, observe=observe)
        else:
            out, side = forward_noise_window(adapter, meta, arrays, w, method, a_idx, amp, B, mutate=mutate,
                                             observe=observe)
        data = npz_bytes(out, C.NPZ_FIELDS[method])
        digest = C.sha256_bytes(data)
        if os.path.exists(path):                       # orphan: committed file without its index line
            if C.sha256_file(path) != digest:
                raise Stop('%s: orphan shard differs from the recomputed shard' % sid)
            stats['orphans_adopted'] += 1
        else:
            C.disk_guard(len(data) + (1 << 20))
            C.write_new(path, data)
        rec = {'scenario_id': sid, 'w': w, 'k': k, 'L': Lw, 'n_rows': side['n_rows'], 'q': [0, side['n_rows']],
               'file': name, 'sha256': digest, 'bytes': len(data), 'n_batches': side['n_batches'],
               'cache_npz_sha256': roster.rows[sid]['npz_sha256']}
        C.append_line(ip, rec)
        stats['written'] += 1
        stats['rows'] += side['n_rows']
        stats['bytes'] += len(data)
        if after_commit is not None:
            after_commit(rec, out_dir)
    return stats
