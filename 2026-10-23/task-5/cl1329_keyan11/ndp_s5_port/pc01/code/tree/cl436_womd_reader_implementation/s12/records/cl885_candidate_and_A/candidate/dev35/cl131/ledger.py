"""Tool 3: label-free action ledger.

For every cached window: S0, one D(o) per occupied non-target slot, the full K x L_w grid of R(o,i) (v0.70 section 3).
Each action's complete model output is stored (all modes' trajectories with the 5 Gaussian parameters, mode
probabilities, Top-1 index) together with its identity (window, type, slot o and its object id, candidate i id) and
a post-action input identity (SHA of the slot-id list, SHA of the agent tensors).  No truth is read.

Batches never mix windows and are cut at fixed offsets, so a window's output depends only on (window, batch size,
checkpoint, environment) - a resumed run reproduces an uninterrupted one.  One shard per window with its SHA in
LEDGER.jsonl; a rerun skips shards whose SHA and cache binding verify.  T1 (S0 path), T2 (write-back) and T4
(identity) are checked on every window before anything is written.
"""
import argparse
import io
import json
import os
import shutil
import sys

import numpy as np

from . import cache_build as CB
from .common import (load_json, read_bytes, A, K, MODES, FUT, AGENT_FIELDS, A_S0, A_DEL, A_REP, InvariantFailed, append_jsonl,
                     atomic_write_bytes, atomic_write_json, guard_path, read_jsonl, sha256_file, sha256_json,
                     sha256_bytes, shard_key, tools_sha256, canonical_json)
from . import semantics as S
from .model_adapter import top1

LEDGER_VERSION = 'cl131-ledger-1'
STORE_BYTES = {'full': MODES * FUT * 5 * 4, 'xy30': MODES * 30 * 2 * 4}
PER_ACTION_OVERHEAD = MODES * 4 + 2 + 1 + 2 + 4 + 2 * 65   # probs, top1, type, o, i, two hex digests


def actions_for(meta):
    return S.enumerate_actions(meta['slot_ids'], meta['cand_ids'])


def estimate_bytes(metas, store='full'):
    n = sum(len(actions_for(m)) for m in metas if m['status'] == 'cached')
    return n, n * (STORE_BYTES[store] + PER_ACTION_OVERHEAD)


def check_volume(out_dir, est_bytes, free_bytes=None, fraction=0.10):
    free = shutil.disk_usage(out_dir).free if free_bytes is None else free_bytes
    ok = est_bytes <= fraction * free
    return {'estimated_bytes': int(est_bytes), 'free_bytes': int(free), 'limit_bytes': int(fraction * free), 'ok': bool(ok)}


def window_batches(meta, arrays):
    s0 = {f: arrays['s0_' + f] for f in AGENT_FIELDS}
    cand = {f: arrays['cand_' + f] for f in AGENT_FIELDS}
    return s0, cand


def check_window(meta, s0, cand, acts, built):
    """T1 (S0 path), T2, T4 on every action of one window; raises InvariantFailed."""
    center = meta['slot_ids'][0]
    post = []
    for j, (kind, o, i) in enumerate(acts):
        post.append(S.check_identity(meta['slot_ids'], kind, o, meta['cand_ids'], i, center))
        if kind == A_S0:
            for f in AGENT_FIELDS:
                if not S.arrays_equal(built[f][j], s0[f]):
                    raise InvariantFailed('T1: S0 action tensor %s differs from the cache/H5' % f)
        elif kind == A_DEL:
            back = S.writeback({f: built[f][j] for f in AGENT_FIELDS}, o, {f: s0[f][o] for f in AGENT_FIELDS})
            for f in AGENT_FIELDS:
                if not S.arrays_equal(back[f], s0[f]):
                    raise InvariantFailed('T2: write-back of slot %d does not restore S0 (%s)' % (o, f))
        else:
            for f in AGENT_FIELDS:
                if not S.arrays_equal(built[f][j][A - 1], cand[f][i]):
                    raise InvariantFailed('R(%d,%d): tail slot is not the candidate row (%s)' % (o, i, f))
    return post


def run_window(adapter, meta, arrays, batch_size, store='full'):
    s0, cand = window_batches(meta, arrays)
    acts = actions_for(meta)
    n = len(acts)
    traj = np.empty((n, MODES, FUT, 5), dtype=np.float32)
    probs = np.empty((n, MODES), dtype=np.float32)
    post_sha, tens_sha = [], []
    mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
    ti = np.asarray(arrays['w_track_index_to_predict']).reshape(())
    if int(ti) != 0:
        raise InvariantFailed('track_index_to_predict is %d, not 0' % int(ti))
    for start in range(0, n, batch_size):
        chunk = acts[start:start + batch_size]
        built = S.build_actions(s0, cand, chunk)
        post = check_window(meta, s0, cand, chunk, built)
        b = len(chunk)
        t, p = adapter.forward(built['obj_trajs'], built['obj_trajs_mask'],
                               np.broadcast_to(mp, (b,) + mp.shape), np.broadcast_to(mm, (b,) + mm.shape),
                               np.zeros(b, dtype=np.int64))
        traj[start:start + b], probs[start:start + b] = t, p
        for j in range(b):
            post_sha.append(sha256_bytes(canonical_json(post[j]).encode()))
            tens_sha.append(S.tensor_digest(built, j))
    out = {'top1': top1(probs), 'probs': probs,
           'a_type': np.array([a[0] for a in acts], dtype=np.int8), 'o_slot': np.array([a[1] for a in acts], dtype=np.int16),
           'i_index': np.array([a[2] for a in acts], dtype=np.int32)}
    out['traj'] = traj if store == 'full' else np.ascontiguousarray(traj[:, :, :30, :2])
    side = {'window_id': meta['window_id'], 'slot_ids': meta['slot_ids'], 'cand_ids': meta['cand_ids'],
            'post_ids_sha256': post_sha, 'tensor_sha256': tens_sha, 'n_actions': n,
            'checks': {'T1_s0_path': True, 'T2_writebacks': sum(1 for a in acts if a[0] == A_DEL), 'T4_actions': n}}
    return out, side


def _ledger_rows(out_dir):
    return {r['window_id']: r for r in read_jsonl(os.path.join(out_dir, 'LEDGER.jsonl'))}


def load_shard(out_dir, row):
    p = os.path.join(out_dir, row['file'])
    if sha256_file(p) != row['sha256']:
        raise InvariantFailed('ledger shard SHA mismatch: %s' % p)
    with np.load(p, allow_pickle=False) as z:
        arrays = {k: z[k] for k in z.files if k != 'side_json'}
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    return arrays, side


def run_ledger(cache_dir, out_dir, adapter, batch_size, store='full', windows=None, free_bytes=None, log=print):
    cheader, crows = CB.cache_index(cache_dir)
    os.makedirs(guard_path(out_dir), exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'w'), exist_ok=True)
    wanted = sorted(crows) if windows is None else list(windows)
    metas = []
    for wid in wanted:
        meta, _ = CB.load_window(cache_dir, dict(crows[wid], npz_file=None))
        metas.append(meta)
    n_est, est = estimate_bytes(metas, store)
    vol = check_volume(out_dir, est, free_bytes)
    if not vol['ok']:
        raise InvariantFailed('STOP: estimated ledger volume %d B exceeds 10%% of free space (%d B)' % (est, vol['free_bytes']))
    header = {'version': LEDGER_VERSION, 'tools_sha256': tools_sha256(), 'cache_header_sha256': sha256_json(cheader),
              'split': cheader['split'], 'model': adapter.identity, 'batch_size': int(batch_size), 'store': store}
    hp = os.path.join(out_dir, 'HEADER.json')
    if os.path.exists(hp):
        if sha256_json(load_json(hp)) != sha256_json(header):
            raise InvariantFailed('ledger dir %s was written with another header (checkpoint/cache/batch/tools); use a new dir' % out_dir)
    else:
        atomic_write_json(hp, header)
    done = _ledger_rows(out_dir)
    stats = {'skipped': 0, 'written': 0, 'repaired': 0, 'not_cached': 0, 'actions': 0, 'volume': vol, 'estimated_actions': n_est}
    for meta in metas:
        wid = meta['window_id']
        crow = crows[wid]
        if meta['status'] != 'cached':
            stats['not_cached'] += 1
            continue
        if wid in done and done[wid].get('cache_npz_sha256') == crow['npz_sha256']:
            try:
                load_shard(out_dir, done[wid])
                stats['skipped'] += 1
                continue
            except (InvariantFailed, OSError, ValueError, KeyError):
                stats['repaired'] += 1
        _, arrays = CB.load_window(cache_dir, crow)
        out, side = run_window(adapter, meta, arrays, batch_size, store)
        side['cache_npz_sha256'] = crow['npz_sha256']
        buf = io.BytesIO()
        np.savez(buf, side_json=np.frombuffer(canonical_json(side).encode('utf-8'), dtype=np.uint8), **out)
        name = 'w/%s.npz' % shard_key(wid)
        digest = atomic_write_bytes(os.path.join(out_dir, name), buf.getvalue())
        append_jsonl(os.path.join(out_dir, 'LEDGER.jsonl'), {'window_id': wid, 'file': name, 'sha256': digest,
                                                             'n_actions': side['n_actions'], 'cache_npz_sha256': crow['npz_sha256']})
        stats['written'] += 1
        stats['actions'] += side['n_actions']
        log('%s actions=%d' % (wid, side['n_actions']))
    return stats


def action_table(side, arrays):
    """Rows keyed by action identity (window, type, o slot, o id, i id) - the cross-seed alignment key."""
    rows = []
    for j in range(len(arrays['a_type'])):
        kind, o, i = int(arrays['a_type'][j]), int(arrays['o_slot'][j]), int(arrays['i_index'][j])
        rows.append((side['window_id'], kind, o, side['slot_ids'][o] if o >= 0 else None,
                     side['cand_ids'][i] if i >= 0 else None))
    return rows


def align(ledger_dirs):
    """Cross-seed: same cache, identical action identities in identical order per window; returns the common windows."""
    headers = [load_json(os.path.join(d, 'HEADER.json')) for d in ledger_dirs]
    if len({h['cache_header_sha256'] for h in headers}) != 1:
        raise InvariantFailed('ledgers were built on different caches')
    rows = [_ledger_rows(d) for d in ledger_dirs]
    common = sorted(set.intersection(*[set(r) for r in rows]))
    for wid in common:
        tables = []
        for d, r in zip(ledger_dirs, rows):
            arrays, side = load_shard(d, r[wid])
            tables.append(action_table(side, arrays))
        if any(t != tables[0] for t in tables[1:]):
            raise InvariantFailed('%s: action identities differ between ledgers' % wid)
    return {'windows': common, 'checkpoints': [h['model'].get('checkpoint_sha256') for h in headers]}


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL131 tool 3: label-free action ledger')
    ap.add_argument('--cache', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--bound-json', required=True, help='JSON {relpath: sha256} of the bound UniTraj sources (seed-2 payload)')
    ap.add_argument('--checkpoint', required=True)
    ap.add_argument('--checkpoint-sha256', required=True)
    ap.add_argument('--device', required=True)
    ap.add_argument('--matmul-precision', required=True, choices=('highest', 'high', 'medium'))
    ap.add_argument('--batch-size', type=int, required=True)
    ap.add_argument('--store', default='full', choices=('full', 'xy30'))
    ap.add_argument('--windows', help='file with window ids (default: all cached)')
    a = ap.parse_args(argv)
    from .model_adapter import load_checkpoint_model
    bound = load_json(a.bound_json)
    adapter = load_checkpoint_model(a.unitraj_root, bound, a.checkpoint, a.checkpoint_sha256, a.device, a.matmul_precision)
    windows = [l.strip() for l in open(a.windows, encoding='utf-8') if l.strip()] if a.windows else None
    stats = run_ledger(a.cache, a.out, adapter, a.batch_size, a.store, windows)
    print(json.dumps(stats))


if __name__ == '__main__':
    sys.exit(main())
