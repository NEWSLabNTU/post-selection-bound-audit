"""Local MTR prediction entry. Inputs are already transformed history/map rows.

CLI: demo (synthetic inputs/decoder), predict (bound inputs and designated model),
readback (no labels). No scoring or remote operation is implemented here.

TP (CL829 throughput, derived from C04 entry.py 3ac8dca5): adds the `throughput` subcommand - a fixed single-window
loop per segment (formal 128, certificate 1, noise N1/N1b/N2), per-batch timing, a stop on new batches at the
plan's limit, one shard per completed window repetition written by the same writer as write_ledger, and the S4
synthetic future-independence check during warm-up.  run_window gains an optional deadline and batch log; with
neither it behaves as C04.  validate_window, load_input, prediction_view and readback are C04's.
r2: --budget-origin-unix lets a bounded retry keep the first attempt's GPU-init time as the origin of the
40-minute stop; the GPU-init wall time is recorded in EVENTS for that purpose.
"""
import argparse
import io
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'cl131_post_seed2_tools/tools/cl131/common.py').is_file())
sys.path.insert(0, str(ROOT / 'cl131_post_seed2_tools/tools'))
sys.path.insert(1, str(Path(__file__).resolve().parent.parent / 'work'))  # TP: unchanged editor.py next to C04
from cl131 import ledger as upstream_ledger
from cl131.common import (AGENT_FIELDS, A_S0, A_DEL, A_REP, append_jsonl, atomic_write_bytes,
                          atomic_write_json, canonical_json, sha256_file, sha256_json, shard_key)
import editor
from mtr_adapter_tp import make_adapter, make_adapter_formal
import noise_tp

WINDOW_FIELDS = ('map_polylines', 'map_polylines_mask', 'map_polylines_center',
                 'track_index_to_predict', 'center_objects_world', 'map_center')
INPUT_FIELDS = {prefix + f for prefix in ('s0_', 'cand_') for f in AGENT_FIELDS} | {'w_' + f for f in WINDOW_FIELDS}
FRAME = {'coordinates': 'native_center_local_xy', 'units': 'metres', 'history_frames': 21,
         'anchor_history_index': 20, 'score_frames': 30, 'first_future_seconds': 0.1, 'step_seconds': 0.1}


def validate_window(meta, arrays):
    if set(arrays) != INPUT_FIELDS:
        raise ValueError('Input fields differ from history/map-only contract: ' + repr(set(arrays) ^ INPUT_FIELDS))
    if meta['frame'] != FRAME or meta['dataset_name'] not in ('nuplan', 'waymo'):
        raise ValueError('Unbound frame convention or dataset')
    if meta['center_objects_type'] not in (1, 2, 3):
        raise ValueError('MTR uses the native integer target type, not a type-name string')
    ids, candidates = meta['slot_ids'], meta['cand_ids']
    if len(ids) != 32 or ids[0] != meta['target_id'] or not isinstance(meta['window_id'], str):
        raise ValueError('Wrong target, capacity or window identity')
    occupied = [x for x in ids if x is not None]
    if not all(isinstance(x, str) for x in occupied + candidates) or len(set(occupied + candidates)) != len(occupied + candidates):
        raise ValueError('Duplicate or untyped object identity')
    nv = editor.n_valid(ids)
    if candidates and nv != 32:
        raise ValueError('Candidates with non-full native membership')
    for field in AGENT_FIELDS:
        native, outside = arrays['s0_' + field], arrays['cand_' + field]
        if native.shape[0] != 32 or outside.shape != (len(candidates),) + native.shape[1:]:
            raise ValueError('Coupled native/candidate shapes differ: ' + field)
        if native.dtype != outside.dtype or native.dtype.hasobject or not np.isfinite(native).all() or not np.isfinite(outside).all():
            raise ValueError('Invalid coupled rows: ' + field)
        if np.any(native[nv:] != 0):
            raise ValueError('Native padding is not zero/false')
    if arrays['s0_obj_trajs'].ndim != 3 or arrays['s0_obj_trajs'].shape[1] != 21:
        raise ValueError('History shape')
    if arrays['s0_obj_trajs_mask'].shape != (32, 21) or arrays['s0_obj_trajs_mask'].dtype != np.bool_:
        raise ValueError('History mask shape/type')
    if not arrays['s0_obj_trajs_mask'][:nv].any(axis=1).all() or (candidates and not arrays['cand_obj_trajs_mask'].any(axis=1).all()):
        raise ValueError('Occupied identity has no valid history')
    if arrays['s0_obj_trajs_pos'].shape != (32, 21, 3) or arrays['s0_obj_trajs_last_pos'].shape != (32, 3):
        raise ValueError('Position field shape')
    if int(arrays['w_track_index_to_predict']) != 0:
        raise ValueError('The fixed target must occupy slot 0')
    mp, mm, mc = (arrays['w_' + k] for k in WINDOW_FIELDS[:3])
    if mp.ndim != 3 or mm.shape != mp.shape[:2] or mm.dtype != np.bool_ or mc.shape != (mp.shape[0], 3):
        raise ValueError('Map field shapes/types')
    for f in WINDOW_FIELDS:
        if arrays['w_' + f].dtype.hasobject or not np.isfinite(arrays['w_' + f]).all():
            raise ValueError('Invalid fixed field: ' + f)


def load_input(path, expected_sha):
    path = Path(path)
    if sha256_file(str(path)) != expected_sha:
        raise ValueError('Fixed input manifest SHA differs')
    manifest = json.loads(path.read_text(encoding='utf-8'))
    if manifest['version'] != 'mtr-history-membership-1':
        raise ValueError('Input version')
    windows = []
    for item in manifest['windows']:
        rel = Path(item['file'])
        file = (path.parent / rel).resolve()
        if rel.is_absolute() or path.parent.resolve() not in file.parents:
            raise ValueError('Input shard must be inside manifest directory')
        if sha256_file(str(file)) != item['sha256']:
            raise ValueError('Input shard SHA differs')
        with np.load(file, allow_pickle=False) as z:
            # Inspect names first; never retrieve an unexpected member.
            if set(z.files) != INPUT_FIELDS:
                raise ValueError('Not a history/map-only input shard')
            arrays = {k: z[k] for k in z.files}
        meta = item['meta']
        validate_window(meta, arrays)
        windows.append((meta, arrays, item['sha256']))
    ids = [m['window_id'] for m, _, _ in windows]
    if len(set(ids)) != len(ids) or not ids:
        raise ValueError('Empty/duplicate fixed window list')
    return manifest, windows


def run_window(adapter, meta, arrays, batch_size, deadline=None, clock=time.perf_counter, batch_log=None):
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    actions = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    predictions, post_ids, tensor_hashes, sizes = [], [], [], []
    for start in range(0, len(actions), batch_size):
        if deadline is not None and clock() >= deadline:  # TP: no new batch after the stop time; window incomplete
            return None, {'forwarded_rows': int(sum(sizes)), 'batches': len(sizes), 'n_actions': len(actions)}
        t0 = clock()
        chunk = actions[start:start + batch_size]
        built = editor.build_actions(s0, cand, chunk)
        for j, (kind, o, i) in enumerate(chunk):
            after = editor.check_identity(meta['slot_ids'], kind, o, meta['cand_ids'], i, meta['target_id'])
            for f in AGENT_FIELDS:
                if not editor.arrays_equal(built[f][j, 0], s0[f][0]):
                    raise ValueError('Target row changed')
                if kind == A_S0 and not editor.arrays_equal(built[f][j], s0[f]):
                    raise ValueError('Native changed')
                if kind == A_REP and not editor.arrays_equal(built[f][j, -1], cand[f][i]):
                    raise ValueError('Named candidate not at tail')
            if kind == A_DEL:
                back = editor.writeback({f: built[f][j] for f in AGENT_FIELDS}, o, {f: s0[f][o] for f in AGENT_FIELDS})
                if not all(editor.arrays_equal(back[f], s0[f]) for f in AGENT_FIELDS):
                    raise ValueError('Coupled-row writeback failed')
            post_ids.append(after)
            tensor_hashes.append(editor.tensor_digest(built, j))
        t1 = clock()
        predictions.append(adapter.forward(built, arrays, meta))
        sizes.append(len(chunk))
        if batch_log is not None:  # TP: edit/check seconds and forward seconds (forward ends with the device-to-host copy)
            batch_log.append((len(chunk), t1 - t0, clock() - t1))
    out = {k: np.concatenate([p[k] for p in predictions]) for k in predictions[0]}
    out.update(a_type=np.asarray([a[0] for a in actions], dtype=np.int8),
               o_slot=np.asarray([a[1] for a in actions], dtype=np.int16),
               i_index=np.asarray([a[2] for a in actions], dtype=np.int32))
    side = dict(meta, n_actions=len(actions), post_ids=post_ids,
                post_ids_sha256=[sha256_json(x) for x in post_ids], tensor_sha256=tensor_hashes,
                batches=sizes, fixed_window_fields_sha256=sha256_json({f: sha256_json(arrays['w_' + f].tolist()) for f in WINDOW_FIELDS}))
    # Coordinate provenance travels with the output; scorer must join same-frame targets later.
    for f in ('center_objects_world', 'map_center', 'track_index_to_predict'):
        out['w_' + f] = arrays['w_' + f]
    return out, side


def write_ledger(input_path, input_sha, out_dir, adapter, packing):
    manifest, windows = load_input(input_path, input_sha)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=False)  # no implicit overwrite/resume across bindings
    (out_dir / 'w').mkdir()
    size = {'formal': 128, 'certificate': 1}[packing]
    header = {'version': 'mtr-query-ledger-1', 'packing': packing, 'batch_size': size,
              'cache_header_sha256': input_sha, 'model': adapter.identity, 'frame': FRAME,
              'window_order': [m['window_id'] for m, _, _ in windows],
              'code': {p.name: sha256_file(str(p)) for p in sorted(Path(__file__).parent.glob('*.py'))},
              'input_producer': manifest['producer'], 'scientific_ledger': False}
    atomic_write_json(str(out_dir / 'HEADER.json'), header)
    rows = []
    for meta, arrays, digest in windows:
        out, side = run_window(adapter, meta, arrays, size)
        side.update(input_sha256=digest, seed=adapter.identity['seed'], packing=packing,
                    checkpoint_sha256=adapter.identity['checkpoint_sha256'])
        buf = io.BytesIO()
        np.savez(buf, side_json=np.frombuffer(canonical_json(side).encode('utf-8'), dtype=np.uint8), **out)
        name = 'w/' + shard_key(meta['window_id']) + '.npz'
        sha = atomic_write_bytes(str(out_dir / name), buf.getvalue())
        rows.append({'window_id': meta['window_id'], 'file': name, 'sha256': sha, 'n_actions': len(out['a_type'])})
    atomic_write_bytes(str(out_dir / 'LEDGER.jsonl'), ''.join(canonical_json(r) + '\n' for r in rows).encode('utf-8'))
    return readback(out_dir)


def prediction_view(arrays, side):
    """Label-free scorer-facing contract; do NOT call AutoBot minADE on all 64."""
    n = len(arrays['probs'])
    ids = arrays['kept_ids']
    if ids.shape != (n, 6) or (ids < 0).any() or (ids >= 64).any() or any(len(set(row.tolist())) != 6 for row in ids):
        raise ValueError('Invalid actual returned IDs')
    kept = arrays['traj'][np.arange(n)[:, None], ids]
    if not np.array_equal(kept, arrays['kept_traj']):
        raise ValueError('Lossless returned-six readback differs')
    top = arrays['probs'].argmax(-1)
    if not np.array_equal(top, arrays['top1']):
        raise ValueError('Lowest-raw-ID Top-1 differs')
    return {'action_keys': upstream_ledger.action_table(side, arrays),
            'raw_xy_metres': arrays['traj'], 'raw_probabilities': arrays['probs'],
            'top1_xy_metres': arrays['traj'][np.arange(n), top],
            'minade6_xy_metres': kept, 'kept_raw_ids': ids, 'frame': side['frame']}


def readback(out_dir):
    out_dir = Path(out_dir)
    header = json.loads((out_dir / 'HEADER.json').read_text(encoding='utf-8'))
    rows = [json.loads(x) for x in (out_dir / 'LEDGER.jsonl').read_text(encoding='utf-8').splitlines()]
    if [r['window_id'] for r in rows] != header['window_order']:
        raise ValueError('Ledger window order differs')
    summaries = []
    for row in rows:
        arrays, side = upstream_ledger.load_shard(str(out_dir), row)
        view = prediction_view(arrays, side)
        sample = [int(np.flatnonzero(arrays['a_type'] == k)[0]) for k in (A_S0, A_DEL, A_REP) if np.any(arrays['a_type'] == k)]
        summaries.append({'window_id': side['window_id'], 'actions': side['n_actions'],
                          'batches': side['batches'], 'raw_shape': list(view['raw_xy_metres'].shape),
                          'probability_shape': list(view['raw_probabilities'].shape),
                          'kept_shape': list(view['minade6_xy_metres'].shape),
                          'examples': [{'action_key': view['action_keys'][j], 'post_ids': side['post_ids'][j],
                                        'top1': int(arrays['top1'][j]), 'actual_kept_ids': arrays['kept_ids'][j].tolist(),
                                        'input_tensor_sha256': side['tensor_sha256'][j]} for j in sample]})
    return {'packing': header['packing'], 'model': header['model'], 'windows': summaries,
            'readback': 'cl131.ledger.load_shard/action_table + prediction_view', 'labels_read': False}


# ---------------------------------------------------------------- TP: throughput measurement ----------------------

def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime()) + 'Z'


def host_snapshot(gpu_query):
    snap = {'utc': utc()}
    try:
        snap['loadavg'] = Path('/proc/loadavg').read_text().split()[:3]
    except OSError:
        snap['loadavg'] = None
    if gpu_query:
        try:
            snap['nvidia_smi'] = subprocess.run(gpu_query, capture_output=True, text=True, timeout=10).stdout.strip()
        except (OSError, subprocess.SubprocessError) as exc:
            snap['nvidia_smi'] = 'unavailable: %r' % exc
    return snap


class Segments:
    """One output directory per segment; one shard + one LEDGER row per completed window repetition."""

    def __init__(self, out, adapter, input_sha, manifest, plan_sha, code, cuda):
        self.out, self.adapter, self.input_sha, self.manifest = out, adapter, input_sha, manifest
        self.plan_sha, self.code, self.cuda = plan_sha, code, cuda

    def sync(self):
        if self.cuda is not None:
            self.cuda.synchronize()

    def open(self, seg):
        d = self.out / seg['name']
        d.mkdir(parents=False, exist_ok=False)
        (d / 'w').mkdir()
        header = {'version': 'mtr-query-ledger-1-throughput', 'segment': seg, 'cache_header_sha256': self.input_sha,
                  'model': self.adapter.identity, 'frame': FRAME, 'code': self.code,
                  'input_producer': self.manifest['producer'], 'plan_sha256': self.plan_sha,
                  'window_loop': 'single-window hot-cache estimate: the one accepted real window repeated',
                  'scientific_ledger': False}
        atomic_write_json(str(d / 'HEADER.json'), header)
        return d

    def write(self, d, rep, wid, out, side, tag):
        buf = io.BytesIO()
        np.savez(buf, side_json=np.frombuffer(canonical_json(side).encode('utf-8'), dtype=np.uint8), **out)
        data = buf.getvalue()
        name = 'w/%s_%s_r%04d.npz' % (shard_key(wid), tag, rep)
        sha = atomic_write_bytes(str(d / name), data)
        row = {'window_id': wid, 'file': name, 'sha256': sha, 'n_actions': int(side['n_actions']), 'repetition': rep,
               'bytes': len(data)}
        append_jsonl(str(d / 'LEDGER.jsonl'), row)
        return row


def noise_window(adapter, meta, arrays, kind, delta, seed, batch_size, deadline, clock, batch_log):
    """TP: one N1 or N1b pass (31L tries) on the window, same adapter forward, single stored copy."""
    s0 = {f: arrays['s0_' + f] for f in AGENT_FIELDS}
    nv, n_cand = editor.n_valid(meta['slot_ids']), len(meta['cand_ids'])
    if kind == 'N1':
        slots, draws, angles = noise_tp.n1_tries(nv, n_cand, seed, meta['window_id'])
        n = len(slots)
    else:
        tries, angles = noise_tp.n1b_tries(nv, n_cand, seed, meta['window_id'])
        n = len(tries)
    predictions, tensor_hashes, sizes = [], [], []
    for start in range(0, n, batch_size):
        if clock() >= deadline:
            return None, {'forwarded_rows': int(sum(sizes)), 'batches': len(sizes), 'n_actions': n}
        t0 = clock()
        stop = min(n, start + batch_size)
        if kind == 'N1':
            built = noise_tp.build_n1(s0, slots, angles, delta, start, stop)
            noise_tp.check_noise_batch(s0, built, 'N1', slots, start)
        else:
            built = noise_tp.build_n1b(s0, angles, delta, start, stop, nv)
            noise_tp.check_noise_batch(s0, built, 'N1b')
        for j in range(stop - start):
            tensor_hashes.append(editor.tensor_digest(built, j))
        t1 = clock()
        predictions.append(adapter.forward(built, arrays, meta))
        sizes.append(stop - start)
        batch_log.append((stop - start, t1 - t0, clock() - t1))
    out = {k: np.concatenate([p[k] for p in predictions]) for k in predictions[0]}
    if kind == 'N1':
        out.update(n_slot=slots, n_draw=draws, n_angle=angles.astype(np.float32))
    else:
        out.update(n_try=tries, n_angles=angles.astype(np.float32))
    side = {'window_id': meta['window_id'], 'method': kind, 'delta_m': delta, 'n_actions': n, 'tensor_sha256': tensor_hashes,
            'batches': sizes, 'numbering': 'stand-in: PCG64(sha256(seed|window|method|angles)); registration numbering not read',
            'frame': meta['frame']}
    return out, side


def run_segment(seg, segs, adapter, meta, arrays, input_digest, deadline, clock, gpu_query, seed):
    """Loop the fixed window until the segment target; a repetition starts only if it is expected to end within
    target*(1+slack); the global deadline stops new batches at once (that repetition is then incomplete)."""
    d = segs.open(seg)
    target, slack = float(seg['target_s']), float(seg.get('slack_fraction', 0.25))
    work = arrays
    extra = {}
    if seg['kind'] == 'N2':
        work, angles = noise_tp.perturb_window(arrays, editor.n_valid(meta['slot_ids']), seg['epsilon_m'], seed, meta['window_id'])
        extra = {'epsilon_m': seg['epsilon_m'], 'perturb_angles_sha256': sha256_json(angles.tolist()),
                 'numbering': 'stand-in: PCG64(sha256(seed|window|N2|angles)); registration numbering not read'}
    snap0 = host_snapshot(gpu_query)
    if segs.cuda is not None:
        segs.cuda.reset_peak_memory_stats()
    segs.sync()
    t0 = clock()
    reps, rows, batch_log, partial, last_s, stop_reason = 0, [], [], None, None, 'target'
    while True:
        now = clock()
        if now >= deadline:
            stop_reason = 'global_stop'
            break
        if now - t0 >= target:
            break
        if last_s is not None and (now - t0) + last_s > target * (1 + slack):
            stop_reason = 'next_repetition_would_overrun'
            break
        r0 = clock()
        if seg['kind'] in ('ledger', 'N2'):
            out, side = run_window(adapter, meta, work, int(seg['batch_size']), deadline, clock, batch_log)
        else:
            out, side = noise_window(adapter, meta, work, seg['kind'], float(seg['delta_m']), seed,
                                     int(seg['batch_size']), deadline, clock, batch_log)
        if out is None:
            partial = side
            stop_reason = 'global_stop_mid_repetition'
            break
        side.update(input_sha256=input_digest, seed=adapter.identity['seed'], packing=seg['name'],
                    checkpoint_sha256=adapter.identity['checkpoint_sha256'], **extra)
        w0 = clock()
        row = segs.write(d, reps, meta['window_id'], out, side, seg['name'])
        w1 = clock()
        row.update(t_start=r0 - t0, t_end=w1 - t0, write_s=w1 - w0)
        rows.append(row)
        reps += 1
        last_s = w1 - r0
    segs.sync()
    t1 = clock()
    snap1 = host_snapshot(gpu_query)
    wall = t1 - t0
    done = sum(r['n_actions'] for r in rows)
    wall_done = rows[-1]['t_end'] if rows else None  # segment start to the end of the last completed write
    fwd_rows = sum(b[0] for b in batch_log)
    fwd_s = sum(b[2] for b in batch_log)
    edit_s = sum(b[1] for b in batch_log)
    write_s = sum(r['write_s'] for r in rows)
    peak = None
    if segs.cuda is not None:
        peak = {'max_memory_allocated': int(segs.cuda.max_memory_allocated()), 'max_memory_reserved': int(segs.cuda.max_memory_reserved())}
    result = {'segment': seg['name'], 'kind': seg['kind'], 'batch_size': int(seg['batch_size']), 'target_s': target,
              'wall_s': wall, 'wall_to_last_completed_write_s': wall_done, 'completed_repetitions': reps,
              'completed_input_rows': done,
              'r_end_to_end_rows_per_s': (done / wall_done) if done and wall_done else None,
              'forwarded_rows_incl_partial': fwd_rows, 'forward_s': fwd_s, 'edit_check_s': edit_s, 'write_s': write_s,
              'other_s': wall - fwd_s - edit_s - write_s,
              'r_forward_only_rows_per_s': (fwd_rows / fwd_s) if fwd_s > 0 else None,
              'bytes_written': sum(r['bytes'] for r in rows), 'stop_reason': stop_reason, 'partial_repetition': partial,
              'gpu_peak': peak, 'host_start': snap0, 'host_end': snap1, 'ledger_dir': str(d)}
    batch_arr = np.asarray(batch_log, dtype=np.float64).reshape(-1, 3)
    np.save(str(d / 'BATCH_TIMES.npy'), batch_arr)
    atomic_write_json(str(d / 'SEGMENT_RESULT.json'), result)
    return result


def future_independence_check(adapter, meta, arrays, batch_size):
    """S4 retained synthetic check on one formal batch: zeros vs a nonzero synthetic future vs zeros again."""
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    actions = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])[:batch_size]
    built = editor.build_actions(s0, cand, actions)
    adapter.future_fill = None
    a = adapter.forward(built, arrays, meta)
    adapter.future_fill = 7.0
    try:
        b = adapter.forward(built, arrays, meta)
    finally:
        adapter.future_fill = None
    c = adapter.forward(built, arrays, meta)
    keys = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
    same = {k: bool(np.array_equal(a[k], b[k])) for k in keys}
    repeat = {k: bool(np.array_equal(a[k], c[k])) for k in keys}
    diff = {k: float(np.max(np.abs(a[k].astype(np.float64) - b[k].astype(np.float64)))) for k in ('traj', 'probs')}
    return {'rows': len(actions), 'zeros_vs_synthetic_bitwise': same, 'zeros_vs_zeros_bitwise': repeat,
            'max_abs_zeros_vs_synthetic': diff, 'synthetic_fill_value': 7.0,
            'pass': all(same.values())}


def throughput(a):
    clock = time.perf_counter
    t_proc0 = clock()
    started = utc()
    if sha256_file(a.plan) != a.plan_sha256:
        raise ValueError('Plan SHA differs')
    plan_sha = a.plan_sha256
    plan = json.loads(Path(a.plan).read_bytes())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    events = []

    def ev(kind, **kw):
        row = dict(kind=kind, utc=utc(), t_proc=clock() - t_proc0, **kw)
        events.append(row)
        append_jsonl(str(out / 'EVENTS.jsonl'), row)

    ev('process_start', argv=sys.argv, pid=os.getpid(), started=started)
    manifest, windows = load_input(a.input, a.input_sha256)
    if len(windows) != 1:
        raise ValueError('The throughput plan loops exactly one accepted window')
    meta, arrays, digest = windows[0]
    n_actions = len(editor.enumerate_actions(meta['slot_ids'], meta['cand_ids']))
    ev('input_loaded', window_id=meta['window_id'], n_actions=n_actions, candidates=len(meta['cand_ids']))
    code = {}
    for d in (Path(__file__).resolve().parent, Path(__file__).resolve().parent.parent / 'work'):
        for p in sorted(d.glob('*.py')):
            code[d.name + '/' + p.name] = sha256_file(str(p))
    cuda = None
    gpu_query = None
    if a.mode == 'synthetic':
        adapter = make_adapter(ROOT, 'synthetic', a.seed)
        adapter.identity['checkpoint_sha256'] = None
        t_gpu0 = clock()
        ev('synthetic_stand_in_no_gpu')
    else:
        import formal_model_tp
        built = formal_model_tp.build(a.entry_dir, a.formal_config, a.formal_config_sha256, a.lineage, a.epoch,
                                      a.require_epochs, check_env=True, log=lambda s: ev('log', text=s))
        built['identity']['float32_matmul_precision'] = 'highest'  # r4 record only: the evaluation value set below (owner 12-07)
        (out / 'EVAL_CONFIG.json').write_bytes(built['eval_config_bytes'])
        ev('model_built_cpu', identity=built['identity'])
        import torch
        cuda = torch.cuda
        gpu_query = ['nvidia-smi', '-i', a.gpu_index, '--query-gpu=uuid,pci.bus_id,memory.used,utilization.gpu',
                     '--format=csv,noheader']
        t_gpu0 = clock()
        ev('gpu_init_begin', unix=time.time())
        bus_events = []
        built['entry'].check_gpu_bus(built['rt'], built['values'], bus_events.append)
        adapter = make_adapter_formal(ROOT, a.seed, built['model'], built['mtr_module'], built['identity'], a.device,
                                      'highest')
        cuda.synchronize()
        ev('gpu_init_done', bus=bus_events, device_name=cuda.get_device_name(0), init_s=clock() - t_gpu0,
           matmul_precision=torch.get_float32_matmul_precision(), cudnn=torch.backends.cudnn.version(),
           torch_cuda=torch.version.cuda)
    gpu_origin = t_gpu0
    if a.budget_origin_unix is not None:  # r2: a retry inside the same 45-minute budget keeps the first GPU init
        gpu_origin = clock() - (time.time() - float(a.budget_origin_unix))
    deadline = min(gpu_origin + float(plan['stop_new_batches_after_gpu_init_s']),
                   t_proc0 + float(plan['stop_new_batches_after_process_start_s']))
    ev('deadline_set', stop_new_batches_in_s=deadline - clock(), budget_origin_unix=a.budget_origin_unix)
    segs = Segments(out, adapter, digest, manifest, plan_sha, code, cuda)
    # Warm-up, outside every segment's denominator: one formal batch, the S4 future check, one certificate forward.
    w0 = clock()
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    acts = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    adapter.forward(editor.build_actions(s0, cand, acts[:128]), arrays, meta)
    segs.sync()
    w1 = clock()
    s4 = future_independence_check(adapter, meta, arrays, 128) if plan.get('s4_future_check', True) else None
    segs.sync()
    w2 = clock()
    adapter.forward(editor.build_actions(s0, cand, acts[:1]), arrays, meta)
    segs.sync()
    w3 = clock()
    atomic_write_json(str(out / 'S4_FUTURE_CHECK.json'), s4)
    ev('warmup_done', formal_batch_s=w1 - w0, s4_check_s=w2 - w1, certificate_forward_s=w3 - w2, s4=s4)
    results = []
    for seg in plan['segments']:
        if clock() >= deadline:
            ev('segment_skipped_global_stop', segment=seg['name'])
            results.append({'segment': seg['name'], 'stop_reason': 'not_started_global_stop'})
            continue
        ev('segment_start', segment=seg['name'])
        res = run_segment(seg, segs, adapter, meta, arrays, digest, deadline, clock, gpu_query, a.seed)
        ev('segment_end', segment=seg['name'], wall_s=res['wall_s'], rows=res['completed_input_rows'], stop=res['stop_reason'])
        results.append(res)
    t_end = clock()
    summary = {'started_utc': started, 'ended_utc': utc(), 'process_s': t_end - t_proc0, 'gpu_init_to_end_s': t_end - t_gpu0,
               'pre_gpu_s': t_gpu0 - t_proc0, 'warmup': {'formal_batch_s': w1 - w0, 's4_check_s': w2 - w1,
                                                          'certificate_forward_s': w3 - w2},
               's4_future_check': s4, 'segments': results, 'model': adapter.identity, 'plan': plan, 'plan_sha256': plan_sha,
               'input': {'manifest': str(a.input), 'manifest_sha256': a.input_sha256, 'window_id': meta['window_id'],
                         'n_actions_per_repetition': n_actions, 'shard_sha256': digest},
               'code': code, 'mode': a.mode, 'labels_read': False, 'scientific_ledger': False}
    atomic_write_json(str(out / 'SUMMARY.json'), summary)
    ev('gpu_work_done', gpu_init_to_end_s=t_end - t_gpu0)
    return {'out': str(out), 'segments': [(r['segment'], r.get('completed_input_rows'), r.get('wall_s')) for r in results]}


def create_demo(directory):
    directory.mkdir(parents=True, exist_ok=False)
    ids = ['ego'] + ['native-%02d' % i for i in range(1, 32)]
    candidates = ['outside-A', 'outside-B', 'outside-C', 'outside-D']
    arrays = {}
    for prefix, count, offset in [('s0_', 32, 0), ('cand_', 4, 100)]:
        pos = np.zeros((count, 21, 3), dtype=np.float32)
        pos[:, :, 0] = np.arange(count)[:, None] + offset
        x = np.zeros((count, 21, 38), dtype=np.float32)
        x[..., :3] = pos
        arrays.update({prefix + 'obj_trajs': x, prefix + 'obj_trajs_mask': np.ones((count, 21), dtype=bool),
                       prefix + 'obj_trajs_pos': pos, prefix + 'obj_trajs_last_pos': pos[:, -1].copy()})
    arrays.update(w_map_polylines=np.zeros((2, 20, 29), dtype=np.float32),
                  w_map_polylines_mask=np.ones((2, 20), dtype=bool), w_map_polylines_center=np.zeros((2, 3), dtype=np.float32),
                  w_track_index_to_predict=np.array(0, dtype=np.int64),
                  w_center_objects_world=np.zeros(10, dtype=np.float32), w_map_center=np.zeros(3, dtype=np.float32))
    meta = {'window_id': 'synthetic-recording|2000000|ego', 'target_id': 'ego', 'slot_ids': ids,
            'cand_ids': candidates, 'center_objects_type': 1, 'dataset_name': 'nuplan', 'frame': FRAME}
    np.savez(directory / 'history.npz', **arrays)
    manifest = {'version': 'mtr-history-membership-1', 'producer': 'create_demo: synthetic history/map, no raw scenes',
                'windows': [{'file': 'history.npz', 'sha256': sha256_file(str(directory / 'history.npz')), 'meta': meta}]}
    digest = atomic_write_json(str(directory / 'INPUT.json'), manifest)
    return directory / 'INPUT.json', digest


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='command', required=True)
    demo = sub.add_parser('demo'); demo.add_argument('--out', required=True)
    read = sub.add_parser('readback'); read.add_argument('--ledger', required=True)
    predict = sub.add_parser('predict')
    for name in ('input', 'input-sha256', 'out', 'checkpoint', 'checkpoint-sha256', 'config', 'config-sha256', 'unitraj-root'):
        predict.add_argument('--' + name, required=True)
    predict.add_argument('--seed', type=int, required=True, choices=(20261006, 20261007, 20261008))
    predict.add_argument('--packing', choices=('formal', 'certificate'), required=True)
    predict.add_argument('--device', required=True)
    predict.add_argument('--matmul-precision', choices=('highest', 'high', 'medium'), required=True)
    tp = sub.add_parser('throughput')  # TP
    for name in ('input', 'input-sha256', 'out', 'plan', 'plan-sha256'):
        tp.add_argument('--' + name, required=True)
    tp.add_argument('--mode', choices=('real', 'synthetic'), required=True)
    tp.add_argument('--seed', type=int, required=True, choices=(20261006, 20261007, 20261008))
    tp.add_argument('--entry-dir')
    tp.add_argument('--formal-config')
    tp.add_argument('--formal-config-sha256')
    tp.add_argument('--lineage')
    tp.add_argument('--epoch', type=int)
    tp.add_argument('--require-epochs', type=int)
    tp.add_argument('--device', default='cuda:0')
    tp.add_argument('--gpu-index', default='1')
    tp.add_argument('--budget-origin-unix', type=float)
    a = ap.parse_args()
    if a.command == 'readback':
        result = readback(a.ledger)
    elif a.command == 'throughput':
        if a.mode == 'real' and not all((a.entry_dir, a.formal_config, a.formal_config_sha256, a.lineage, a.epoch, a.require_epochs)):
            raise ValueError('real mode needs --entry-dir --formal-config --formal-config-sha256 --lineage --epoch --require-epochs')
        result = throughput(a)
    elif a.command == 'predict':
        adapter = make_adapter(ROOT, 'real', a.seed, a.checkpoint, a.checkpoint_sha256, a.config,
                               a.config_sha256, a.unitraj_root, a.device, a.matmul_precision)
        result = write_ledger(a.input, a.input_sha256, a.out, adapter, a.packing)
    else:
        out = Path(a.out); out.mkdir(parents=True, exist_ok=False)
        inp, sha = create_demo(out / 'input')
        results = []
        for packing in ('formal', 'certificate'):
            adapter = make_adapter(ROOT, 'synthetic', 20261007)
            results.append(write_ledger(inp, sha, out / packing, adapter, packing))
        aligned = upstream_ledger.align([str(out / p) for p in ('formal', 'certificate')])
        result = {'invocation': sys.argv, 'input_manifest_sha256': sha, 'execution': 'CPU synthetic decoder + actual bound NMS',
                  'real_MTR_forward': False, 'results': results, 'alignment': aligned}
        atomic_write_json(str(out / 'READBACK.json'), result)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
