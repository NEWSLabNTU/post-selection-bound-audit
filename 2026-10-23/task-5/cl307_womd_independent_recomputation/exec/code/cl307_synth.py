"""CL307 synthetic WOMD-like dataset for rehearsal / coverage only (never evidence about the real inputs).

Builds, under ROOT: cache/WINDOWS.jsonl + cache/w/<h>.json|.npz, phase_b_r3/ledger_<seed>/{HEADER,INDEX}.json + w/<h>.npz,
then the four CL279 CSVs with the frozen producer adapters.womd_features (module constants patched in this process only,
because the synthetic hashes and counts differ from the real ones).  Writes ROOT/SYNTH_MANIFEST.json with every hash the
reference / port configs need.

  python cl307_synth.py ROOT PORT_CODE_DIR CL131_PARENT CL162_PARENT [N_SCENES]
"""
import hashlib
import io
import json
import os
import sys

import numpy as np

SEEDS = (20261006, 20261007)
K14 = 14


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def npz_bytes(arrays):
    buf = io.BytesIO()
    np.savez(buf, **arrays)
    return buf.getvalue()


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    return sha_bytes(data)


def scene_arrays(rng, n_w, l_w, ego_mode):
    q = min(n_w, K14)
    T = np.zeros((15, 21, 39), dtype=np.float32)
    M = np.zeros((15, 21), dtype=bool)
    speed = float(rng.choice([0.2, 2.0, 8.0, 15.0]) * rng.uniform(0.5, 1.5))
    if ego_mode == 'tied':
        speed = 3.0
    t = 0.1 * (np.arange(21) - 20)
    T[0, :, 0] = speed * t + rng.normal(0, 0.02, 21)
    T[0, :, 1] = rng.normal(0, 0.02, 21)
    T[0, :, 35] = speed + rng.normal(0, 0.01, 21)
    T[0, :, 36] = rng.normal(0, 0.01, 21)
    T[0, :, 33] = 0.0
    T[0, :, 34] = 1.0
    M[0] = True
    if ego_mode == 'gaps':
        M[0, [3, 7, 8, 15]] = False
    if ego_mode == 'one_frame':                       # anchor only -> fewer than two valid frames (CV excluded)
        M[0] = False
        M[0, 20] = True
    for s in range(1, q + 1):
        base = rng.normal(0, 20, 2)
        v = rng.normal(0, 3, 2)
        T[s, :, 0] = base[0] + v[0] * t
        T[s, :, 1] = base[1] + v[1] * t
        ty = rng.integers(0, 3)
        T[s, :, 6 + ty] = 1.0
        h = rng.uniform(-np.pi, np.pi)
        T[s, :, 33], T[s, :, 34] = np.sin(h), np.cos(h)
        T[s, :, 35:37] = v
        m = rng.random(21) > 0.2
        if s == 1 and rng.random() < 0.3:
            m[:] = False
            m[rng.integers(0, 21)] = True             # a single valid frame
        if not m.any():
            m[20] = True
        M[s] = m
        T[s, ~m] = 0.0
    arrays = {'s0_obj_trajs': T, 's0_obj_trajs_mask': M,
              's0_obj_trajs_pos': np.zeros((15, 21, 3), dtype=np.float32), 's0_obj_trajs_last_pos': np.zeros((15, 3), dtype=np.float32),
              'cand_obj_trajs': rng.normal(0, 10, (l_w, 21, 39)).astype(np.float32), 'cand_obj_trajs_mask': np.ones((l_w, 21), dtype=bool),
              'cand_obj_trajs_pos': np.zeros((l_w, 21, 3), dtype=np.float32), 'cand_obj_trajs_last_pos': np.zeros((l_w, 3), dtype=np.float32),
              'w_map_polylines': np.zeros((4, 20, 29), dtype=np.float32), 'w_map_polylines_mask': np.zeros((4, 20), dtype=bool),
              'w_map_polylines_center': np.zeros((4, 3), dtype=np.float32), 'w_track_index_to_predict': np.array(0, dtype=np.int64),
              'w_center_objects_world': np.zeros(10, dtype=np.float32), 'w_map_center': np.zeros(3, dtype=np.float32),
              'w_center_objects_type': np.array(1, dtype=np.int64)}
    return arrays, q


def ledger_arrays(rng, q, l_w, ego_speed, tie_probs=False):
    acts = [(0, -1, -1)] + [(1, o, -1) for o in range(1, q + 1)]
    if l_w >= 1:
        acts += [(2, o, i) for o in range(1, K14 + 1) for i in range(l_w)]
    A = len(acts)
    t = 0.1 * np.arange(1, 31)
    traj = np.zeros((A, 6, 30, 2), dtype=np.float32)
    base = np.stack([ego_speed * t, np.zeros(30)], axis=1)
    for a in range(A):
        for m in range(6):
            traj[a, m] = (base + rng.normal(0, 0.3, (1, 2)) * t[:, None] + rng.normal(0, 0.05, (30, 2))).astype(np.float32)
    probs = rng.dirichlet(np.ones(6), size=A).astype(np.float32)
    if tie_probs:
        probs[0, :2] = probs[0, :2].max()                 # first-max tie in the S0 row
    top1 = np.argmax(probs.astype(np.float64), axis=1).astype(np.int16)
    full = np.zeros((6, 60, 5), dtype=np.float32)
    full[:, :30, :2] = traj[0]
    full[:, 30:, :2] = rng.normal(0, 1, (6, 30, 2)).astype(np.float32)
    arrays = {'top1': top1, 'probs': probs, 'a_type': np.array([x[0] for x in acts], dtype=np.int8),
              'o_slot': np.array([x[1] for x in acts], dtype=np.int16), 'i_index': np.array([x[2] for x in acts], dtype=np.int32),
              'traj': traj, 'order_traj': rng.normal(0, 1, (q, 6, 30, 2)).astype(np.float32),
              'order_probs': rng.dirichlet(np.ones(6), size=q).astype(np.float32),
              'order_top1': np.zeros(q, dtype=np.int16), 'full_s0': full}
    arrays['order_top1'] = np.argmax(arrays['order_probs'].astype(np.float64), axis=1).astype(np.int16)
    return arrays, A


def generate(root, n_scenes=150, seed=307):
    rng = np.random.Generator(np.random.PCG64(seed))
    ids = sorted({'%016x' % int(x) for x in rng.integers(0, 2 ** 62, n_scenes + 10)})[:n_scenes]
    rng.shuffle(ids)
    sidx = np.sort(rng.choice(np.arange(n_scenes + 40), n_scenes, replace=False))     # gaps in the stored index
    rows, scenes = [], []
    for j, (w, si) in enumerate(zip(ids, sidx)):
        u = rng.random()
        n_w = int(rng.integers(3, 14)) if u < 0.12 else (14 if u < 0.16 else int(rng.integers(15, 19)))
        l_w = max(n_w - K14, 0)
        mode = 'normal'
        if j == 5:
            mode = 'one_frame'
        elif j in (7, 8, 9):
            mode = 'tied'
        elif j % 11 == 0:
            mode = 'gaps'
        arrays, q = scene_arrays(rng, n_w, l_w, mode)
        h = sha_bytes(('synthetic|' + w).encode())
        meta = {'L_w': l_w, 'N_w': n_w, 'cand_ids': ['c%s_%d' % (w[:6], i) for i in range(l_w)], 'future_zero': True, 'n_occ': q,
                'scenario_id': w, 'slot_ids': ['ego'] + ['s%d' % s for s in range(1, q + 1)] + [None] * (K14 - q),
                'status': 'cached', 'superset_index': int(si), 't1': {}, 'window_id': w}
        mb = json.dumps(meta, sort_keys=True).encode()
        ms = write(os.path.join(root, 'cache', 'w', h + '.json'), mb)
        ns = write(os.path.join(root, 'cache', 'w', h + '.npz'), npz_bytes(arrays))
        rows.append({'window_id': w, 'scenario_id': w, 'superset_index': int(si), 'status': 'cached', 'meta_file': 'w/%s.json' % h,
                     'npz_file': 'w/%s.npz' % h, 'meta_sha256': ms, 'npz_sha256': ns, 'native': 1, 'deletion': q,
                     'replacement': K14 * l_w, 'order': q})
        scenes.append((w, int(si), q, l_w, float(arrays['s0_obj_trajs'][0, 20, 35]), h))
    order = rng.permutation(len(rows))                    # index file order is not stored order
    idx_bytes = ''.join(json.dumps(rows[i], sort_keys=True) + '\n' for i in order).encode()
    cache_sha = write(os.path.join(root, 'cache', 'WINDOWS.jsonl'), idx_bytes)
    man = {'cache_index_sha256': cache_sha, 'n': len(rows), 'seeds': {}}
    tools = 'f' * 64
    actions_total = 0
    for s in SEEDS:
        lr = np.random.Generator(np.random.PCG64(s % 100000))
        d = os.path.join(root, 'phase_b_r3', 'ledger_%d' % s)
        ix = []
        for (w, si, q, l_w, sp, h), j in zip(scenes, range(len(scenes))):
            arrays, A = ledger_arrays(lr, q, l_w, sp, tie_probs=(j == 3))
            fs = write(os.path.join(d, 'w', h + '.npz'), npz_bytes(arrays))
            ix.append({'actions': A + q, 'file': 'w/%s.npz' % h, 'scenario_id': w, 'sha256': fs, 'superset_index': si})
            if s == SEEDS[0]:
                actions_total += A
        ck = {'checkpoint_complete': 100, 'epoch': 100, 'lineage_sha256': hashlib.sha256(b'lin%d' % s).hexdigest(),
              'path': '/synthetic/epoch=100-%d.ckpt' % s, 'sha256': hashlib.sha256(b'ck%d' % s).hexdigest(), 'state': 'completed_finished'}
        header = {'batch_size': 128, 'cache_index_sha256': cache_sha, 'checkpoint': ck, 'deterministic': True, 'seed': s,
                  'store': 'xy30', 'tools_sha256': tools}
        hs = write(os.path.join(d, 'HEADER.json'), json.dumps(header, sort_keys=True).encode())
        lr.shuffle(ix)
        is_ = write(os.path.join(d, 'INDEX.json'), json.dumps(ix, sort_keys=True).encode())
        man['seeds'][str(s)] = {'header_sha256': hs, 'index_sha256': is_, 'attestation': {
            'checkpoint_sha256': ck['sha256'], 'lineage_sha256': ck['lineage_sha256'], 'epoch': 100, 'path': ck['path'],
            'basename': os.path.basename(ck['path'])}}
    man['tools_sha256'] = tools
    man['actions_main'] = actions_total
    return man


def make_csvs(root, man, port_dir, extra_paths):
    """Run the frozen producer (adapters.womd_features) on the synthetic inputs, constants patched here only."""
    from pathlib import Path
    for p in [port_dir] + list(extra_paths):
        if p not in sys.path:
            sys.path.insert(0, p)
    import adapters as AD
    AD.WOMD_ROOT = Path(root)
    AD.WOMD_CACHE_SHA = man['cache_index_sha256']
    AD.WOMD_INDEX = {int(s): v['index_sha256'] for s, v in man['seeds'].items()}
    AD.WOMD_N = man['n']
    AD.WOMD_ACTIONS = man['actions_main']
    # the producer's ledger header check compares tools / cache hashes only through WomdLedger (seed, store, cache)
    out = Path(root) / 'cl279_port'
    stats = AD.womd_features(out, [int(s) for s in man['seeds']], lambda m: None)
    man['csv'] = {f: hashlib.sha256((out / f).read_bytes()).hexdigest() for f in sorted(os.listdir(out))}
    man['producer_stats'] = {k: v for k, v in stats.items() if k != 'file_sha256'}
    return man


def main(argv):
    root, port_dir = argv[1], argv[2]
    extra = argv[3:5]
    n = int(argv[5]) if len(argv) > 5 else 150
    if os.path.exists(root):
        raise SystemExit('exists: %s' % root)
    man = generate(root, n)
    man = make_csvs(root, man, port_dir, extra)
    with open(os.path.join(root, 'SYNTH_MANIFEST.json'), 'x', encoding='utf-8') as f:
        json.dump(man, f, indent=1, sort_keys=True)
    print(json.dumps({k: man[k] for k in ('n', 'cache_index_sha256', 'csv')}, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
