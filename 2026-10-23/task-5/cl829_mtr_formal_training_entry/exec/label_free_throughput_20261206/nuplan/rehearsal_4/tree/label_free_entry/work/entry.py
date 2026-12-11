"""Local MTR prediction entry. Inputs are already transformed history/map rows.

CLI: demo (synthetic inputs/decoder), predict (bound inputs and designated model),
readback (no labels). No scoring or remote operation is implemented here.
"""
import argparse
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'cl131_post_seed2_tools/tools/cl131/common.py').is_file())
sys.path.insert(0, str(ROOT / 'cl131_post_seed2_tools/tools'))
from cl131 import ledger as upstream_ledger
from cl131.common import (AGENT_FIELDS, A_S0, A_DEL, A_REP, atomic_write_bytes,
                          atomic_write_json, canonical_json, sha256_file, sha256_json, shard_key)
import editor
from mtr_adapter import make_adapter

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


def run_window(adapter, meta, arrays, batch_size):
    s0, cand = ({f: arrays[p + f] for f in AGENT_FIELDS} for p in ('s0_', 'cand_'))
    actions = editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    predictions, post_ids, tensor_hashes, sizes = [], [], [], []
    for start in range(0, len(actions), batch_size):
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
        predictions.append(adapter.forward(built, arrays, meta))
        sizes.append(len(chunk))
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
    a = ap.parse_args()
    if a.command == 'readback':
        result = readback(a.ledger)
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
