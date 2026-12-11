"""CL829 WOMD label-free throughput: fixed-window MTR history/membership inputs (CPU, on 241).

Natives and the 768-polyline map come from eval_history_map/0.h5 (MTR native preprocessing,
zero future fields). Physical identities of the MTR native rows, and the MTR outside
candidates, come from the label-free AutoBot cache (same UniTraj per-object transform): every
occupied MTR native row must equal exactly one cache-universe row (slot rows + candidate rows)
bit for bit in all four agent fields; MTR candidates are the remaining universe objects in
cache order. The cache's 256-polyline map is never used. A window that fails any of this is
recorded with its reason and gets no input file.

r2 (supersedes build_womd_inputs.py 0641dd3c, whose inputs_r1 build on 241 failed 796 windows): probe 05 (#6144) showed
that every failed window has N_w <= 13, so the cache's 15 slots are not full; the unfilled slots carry identity None and
every None slot is an unoccupied row (mask all false). r2 accepts None only on unoccupied cache rows (named rows must
still be unique strings), never offers a None row as an outside candidate, and exits 3 if any window inside the formal
prefix fails, so the prefix is always consecutive windows of the registered order.

Reads only: cache/WINDOWS.jsonl and the meta/npz files it names; eval_history_map/0.h5 and its
eval_build_receipt.json. Writes only into --out, which must not exist.

usage: python -B build_womd_inputs_r2.py --cache DIR --h5-dir DIR --out NEW_DIR
       --formal-action-target N
"""
import argparse
import hashlib
import io
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import h5py
import numpy as np

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
sys.path.insert(0, str(CODE / 'cl131_post_seed2_tools/tools'))
sys.path.insert(0, str(CODE / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'))
from cl131.common import atomic_write_bytes, atomic_write_json, canonical_json, shard_key  # noqa: E402
import entry  # noqa: E402  (validate_window, INPUT_FIELDS, FRAME, WINDOW_FIELDS: the entry's own input contract)

AGENT = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
WINDOWS_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'  # supp06_womd_eval_history_241.py line 25
WINDOW_COUNT = 5858
H5_FIELDS = {'center_objects_id', 'center_objects_type', 'center_objects_world', 'dataset_name', 'map_center',
             'map_polylines', 'map_polylines_center', 'map_polylines_mask', 'obj_trajs', 'obj_trajs_last_pos',
             'obj_trajs_mask', 'obj_trajs_pos', 'scenario_id', 'track_index_to_predict'}  # eval_build_receipt 'fields'
CACHE_MEMBERS = {p + f for p in ('s0_', 'cand_') for f in AGENT} | {
    'w_map_polylines', 'w_map_polylines_mask', 'w_map_polylines_center', 'w_track_index_to_predict',
    'w_center_objects_world', 'w_map_center', 'w_center_objects_type'}  # probe 02 (#6123) member list
K_MTR = 31
DOCUMENT_ACTIONS = 3150786  # cl686_design_r8/ledger_volume_cl686_run1.txt line 3 (WOMD K=31 batch=128)


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def text(value):
    value = value[()] if hasattr(value, 'shape') else value
    if isinstance(value, (bytes, np.bytes_)):
        return bytes(value).decode('utf-8')
    if isinstance(value, np.ndarray):
        value = value.item()
    return value.decode('utf-8') if isinstance(value, bytes) else str(value)


def row_key(arrays, index):
    parts = []
    for f in AGENT:
        a = np.ascontiguousarray(arrays[f][index])
        parts.append(f.encode() + a.dtype.str.encode() + repr(a.shape).encode() + a.tobytes())
    return b'|'.join(parts)


def utc():
    return datetime.now(timezone.utc).isoformat()


def match_window(row, cache, h5, ranks):
    """Return (record, arrays, meta) or (record, None, None) with record['failure'] set."""
    wid = row['window_id']
    record = {'window_id': wid, 'superset_index': row['superset_index'], 'noise_window_index': ranks[wid]}
    meta_raw = (cache / row['meta_file']).read_bytes()
    npz_raw = (cache / row['npz_file']).read_bytes()
    if sha_bytes(meta_raw) != row['meta_sha256'] or sha_bytes(npz_raw) != row['npz_sha256']:
        record['failure'] = 'cache meta/npz digest differs from WINDOWS.jsonl'
        return record, None, None
    meta = json.loads(meta_raw)
    if meta['window_id'] != wid or meta['scenario_id'] != wid or meta['status'] != 'cached' or meta['future_zero'] is not True:
        record['failure'] = 'cache meta identity/status/future_zero differs'
        return record, None, None
    with np.load(io.BytesIO(npz_raw), allow_pickle=False) as z:
        if set(z.files) != CACHE_MEMBERS:  # names are checked before any member is retrieved
            record['failure'] = 'cache npz member set differs: %r' % sorted(set(z.files) ^ CACHE_MEMBERS)
            return record, None, None
        universe = {f: np.concatenate([z['s0_' + f], z['cand_' + f]]) for f in AGENT}
    ids = list(meta['slot_ids']) + list(meta['cand_ids'])
    record.update(N_w=meta['N_w'], L_w=meta['L_w'], n_occ=meta['n_occ'])
    named = [x for x in ids if x is not None]
    universe_occupied = universe['obj_trajs_mask'].any(axis=1)
    if len(ids) != len(universe['obj_trajs']) or len(set(named)) != len(named) or any(not isinstance(x, str) for x in named):
        record['failure'] = 'cache universe identities are not unique strings matching the rows'
        return record, None, None
    if any(x is None and universe_occupied[k] for k, x in enumerate(ids)):
        record['failure'] = 'cache identity None on an occupied cache row'
        return record, None, None
    record['cache_none_rows'] = len(ids) - len(named)
    group = h5[wid]
    if set(group.keys()) != H5_FIELDS:
        record['failure'] = 'eval_history_map field set differs'
        return record, None, None
    mtr = {f: group[f][()] for f in AGENT}
    if (mtr['obj_trajs'].shape[:2] != (32, 21) or mtr['obj_trajs_mask'].shape != (32, 21)
            or mtr['obj_trajs_pos'].shape != (32, 21, 3) or mtr['obj_trajs_last_pos'].shape != (32, 3)):
        record['failure'] = 'MTR agent field shapes differ'
        return record, None, None
    occupied = mtr['obj_trajs_mask'].any(axis=1)
    nv = int(occupied.sum())
    if not occupied[:nv].all() or occupied[nv:].any() or any(np.any(mtr[f][nv:]) for f in AGENT):
        record['failure'] = 'MTR native occupancy is not a zero-padded prefix'
        return record, None, None
    index = {}
    for k in range(len(ids)):
        index.setdefault(row_key(universe, k), []).append(k)
    hits = [index.get(row_key(mtr, j), []) for j in range(nv)]
    record.update(mtr_n_valid=nv, match_unique=sum(len(h) == 1 for h in hits),
                  match_zero=sum(not h for h in hits), match_multi=sum(len(h) > 1 for h in hits))
    if record['match_unique'] != nv:
        record['failure'] = 'not every occupied MTR native row matches exactly one cache universe row'
        return record, None, None
    native_ids = [ids[h[0]] for h in hits]
    center = text(group['center_objects_id'])
    if native_ids[0] != meta['slot_ids'][0] or native_ids[0] != center or len(set(native_ids)) != nv:
        record['failure'] = 'MTR slot 0 is not the cache target/center object, or duplicate native identity'
        return record, None, None
    chosen = set(native_ids)
    cand = [k for k, x in enumerate(ids) if x is not None and x not in chosen]
    if cand and nv != 32:
        record['failure'] = 'outside candidates with non-full MTR native membership'
        return record, None, None
    L = len(cand)
    n_actions = 1 + (nv - 1) + (K_MTR * L if L else 0)
    record.update(L_mtr=L, n_actions=n_actions, n1_tries=K_MTR * L,
                  native_universe_positions=[h[0] for h in hits])
    arrays = {'s0_' + f: np.ascontiguousarray(mtr[f]) for f in AGENT}
    for f in AGENT:
        arrays['cand_' + f] = np.ascontiguousarray(universe[f][cand]) if L else np.zeros((0,) + mtr[f].shape[1:], dtype=mtr[f].dtype)
    for f in entry.WINDOW_FIELDS:
        value = group[f][()]
        arrays['w_' + f] = np.asarray(value)
    out_meta = {'window_id': wid, 'target_id': native_ids[0], 'slot_ids': native_ids + [None] * (32 - nv),
                'cand_ids': [ids[k] for k in cand], 'center_objects_type': int(np.asarray(group['center_objects_type'][()]).item()),
                'dataset_name': text(group['dataset_name']), 'frame': dict(entry.FRAME),
                'noise_window_index': ranks[wid]}
    return record, arrays, out_meta


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cache', required=True)
    ap.add_argument('--h5-dir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--formal-action-target', type=int, required=True)
    a = ap.parse_args()
    started = time.monotonic()
    cache, h5_dir, out = Path(a.cache), Path(a.h5_dir), Path(a.out)
    out.mkdir(exist_ok=False)
    (out / 'w').mkdir()
    windows_raw = (cache / 'WINDOWS.jsonl').read_bytes()
    if sha_bytes(windows_raw) != WINDOWS_SHA:
        raise SystemExit('WINDOWS.jsonl digest differs from the registered window list')
    rows = [json.loads(line) for line in windows_raw.splitlines()]
    ids = [r['window_id'] for r in rows]
    if len(rows) != WINDOW_COUNT or len(set(ids)) != WINDOW_COUNT or any(r['scenario_id'] != r['window_id'] for r in rows):
        raise SystemExit('registered window list shape differs')
    ranks = {w: i for i, w in enumerate(sorted(ids, key=lambda s: s.encode('utf-8')))}
    receipt_raw = (h5_dir / 'eval_build_receipt.json').read_bytes()
    receipt = json.loads(receipt_raw)
    h5_path = h5_dir / '0.h5'
    h5_sha = sha_file(h5_path)
    if h5_sha != receipt['files']['0.h5']['sha256'] or receipt['records'] != WINDOW_COUNT or receipt['window_list_sha256'] != WINDOWS_SHA:
        raise SystemExit('eval_history_map 0.h5 differs from its build receipt')
    population, manifest_rows, selection = [], [], []
    cumulative = 0
    failures = 0
    skipped_in_prefix = []
    prefix_open = True
    with h5py.File(h5_path, 'r') as h5:
        if len(h5.keys()) != WINDOW_COUNT:
            raise SystemExit('eval_history_map key count differs')
        for row in rows:
            record, arrays, meta = match_window(row, cache, h5, ranks)
            population.append(record)
            if 'failure' in record:
                failures += 1
                if prefix_open:
                    skipped_in_prefix.append({'window_id': row['window_id'], 'failure': record['failure']})
                continue
            if not prefix_open:
                continue
            entry.validate_window(meta, arrays)
            buf = io.BytesIO()
            np.savez(buf, **arrays)
            name = 'w/' + shard_key(meta['window_id']) + '.npz'
            digest = atomic_write_bytes(str(out / name), buf.getvalue())
            manifest_rows.append({'file': name, 'sha256': digest, 'meta': meta})
            n = record['n_actions']
            full, tail = divmod(n, 128)
            selection.append({'window_id': meta['window_id'], 'superset_index': row['superset_index'],
                              'noise_window_index': meta['noise_window_index'], 'n_valid': record['mtr_n_valid'],
                              'L_mtr': record['L_mtr'], 'n_actions': n, 'formal_batches': [128] * full + ([tail] if tail else []),
                              'n1_tries': record['n1_tries'], 'npz_sha256': digest})
            cumulative += n
            if cumulative >= a.formal_action_target:
                prefix_open = False
    manifest = {'version': 'mtr-history-membership-1',
                'producer': 'CL829 WOMD throughput build_womd_inputs.py: natives/map from eval_history_map 0.h5 %s; '
                            'identities and outside candidates from label-free cache WINDOWS.jsonl %s by bitwise row match' % (h5_sha, WINDOWS_SHA),
                'windows': manifest_rows}
    manifest_sha = atomic_write_json(str(out / 'INPUT.json'), manifest)
    ok = [r for r in population if 'failure' not in r]
    formula = sum(1 + min(K_MTR, r['N_w']) + K_MTR * max(0, r['N_w'] - K_MTR) for r in population if 'N_w' in r)
    built_total = sum(r['n_actions'] for r in ok)
    agree = sum(1 for r in ok if r['mtr_n_valid'] == min(32, 1 + r['N_w']) and r['L_mtr'] == max(0, r['N_w'] - K_MTR))
    pop_sha = atomic_write_bytes(str(out / 'POPULATION.jsonl'), ''.join(canonical_json(r) + '\n' for r in population).encode('utf-8'))
    sel = {'rule': 'consecutive windows in the registered cache WINDOWS.jsonl order until cumulative formal actions >= target; '
                   'a window failing identity matching inside the prefix fails the build (r2)', 'formal_action_target': a.formal_action_target,
           'windows': selection, 'skipped_in_prefix': skipped_in_prefix,
           'prefix_windows': len(selection), 'prefix_actions': cumulative,
           'prefix_windows_with_candidates': sum(1 for s in selection if s['L_mtr'] > 0),
           'prefix_n1_tries': sum(s['n1_tries'] for s in selection),
           'prefix_tail_batches': sum(1 for s in selection if s['n_actions'] % 128)}
    sel_sha = atomic_write_json(str(out / 'SELECTION.json'), sel)
    build = {'observed_utc': utc(), 'builder_sha256': sha_file(Path(__file__)), 'entry_sha256': sha_file(Path(entry.__file__)),
             'windows_jsonl_sha256': WINDOWS_SHA, 'h5_sha256': h5_sha, 'h5_receipt_sha256': sha_bytes(receipt_raw),
             'windows_total': len(population), 'windows_matched': len(ok), 'windows_failed': failures,
             'failure_reasons': {reason: sum(1 for r in population if r.get('failure') == reason)
                                 for reason in sorted(set(r['failure'] for r in population if 'failure' in r))},
             'mtr_actions_matched_windows': built_total, 'mtr_actions_formula_all_windows': formula,
             'documented_actions': DOCUMENT_ACTIONS, 'windows_agreeing_with_formula': agree,
             'input_manifest_sha256': manifest_sha, 'selection_sha256': sel_sha, 'population_sha256': pop_sha,
             'prefix_windows': len(selection), 'prefix_actions': cumulative, 'seconds': time.monotonic() - started}
    atomic_write_json(str(out / 'BUILD_RECEIPT.json'), build)
    print('CL829_WOMD_INPUT_BUILD', json.dumps(build, sort_keys=True), flush=True)
    if skipped_in_prefix:
        print('CL829_WOMD_INPUT_BUILD_REFUSED %d windows inside the formal prefix failed' % len(skipped_in_prefix), flush=True)
        sys.exit(3)


if __name__ == '__main__':
    main()
