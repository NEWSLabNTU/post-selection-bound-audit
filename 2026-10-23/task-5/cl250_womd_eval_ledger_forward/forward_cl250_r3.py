"""Repeat the native forward, then write and verify one seed's window ledger."""
import argparse
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

import numpy as np

DATA = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
ROOT = DATA/'phase_b_r3'
TOOLS = '/home/thsxw/cl131/formal_s20261008/code'
URI = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
sys.path.insert(0, TOOLS)
from cl131 import cache_build as CB, ledger as L, semantics as S
from cl131.common import AGENT_FIELDS, canonical_json, sha256_file, tools_sha256
from cl131.model_adapter import load_checkpoint_model, top1

SEEDS = (20261006, 20261007)
BATCH = 128
FLOOR = 70_000_000_000


def load(path):
    return json.loads(path.read_text())


def commit(path, payload):
    temp = path.with_name(path.name + '.part')
    assert not path.exists()
    assert shutil.disk_usage('/mnt/evo').free-len(payload)-65536 >= FLOOR
    with temp.open('xb') as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())
    temp.rename(path)


def save_json(path, item):
    commit(path, (canonical_json(item)+'\n').encode())


def check_state():
    assert not list(ROOT.glob('STOP_*')), 'existing stop marker'
    assert shutil.disk_usage('/mnt/evo').free >= FLOOR, 'disk floor'


class FiniteForward:
    def __init__(self, adapter):
        self.adapter = adapter

    def forward(self, *tensors):
        pred, scores = self.adapter.forward(*tensors)
        assert pred.shape[1:] == (6, 60, 5) and scores.shape[1:] == (6,)
        assert np.isfinite(pred).all() and np.isfinite(scores).all(), 'nonfinite forward output'
        return pred, scores


def forward_batch(adapter, built, arrays, n):
    mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
    return adapter.forward(built['obj_trajs'], built['obj_trajs_mask'],
                           np.broadcast_to(mp, (n,) + mp.shape), np.broadcast_to(mm, (n,) + mm.shape),
                           np.zeros(n, dtype=np.int64))


def row_data(r):
    meta, arrays = CB.load_window(str(DATA/'cache'), r)
    assert meta['scenario_id'] == r['scenario_id'] and meta['superset_index'] == r['superset_index']
    assert meta['future_zero'] and all(meta['t1'].values())
    assert all('future' not in k and 'gt' not in k for k in arrays)
    return meta, arrays


def known_window(r, windows):
    w = windows[r['scenario_id']]
    assert r['superset_index'] == w['superset_index']
    return w


def gate(seed, adapter, rows, windows):
    started = time.monotonic()
    directory = ROOT/f'gate_{seed}'
    directory.mkdir()
    max_xy = max_score = 0.0
    writebacks = 0
    for completed_windows, r in enumerate(rows, 1):
        check_state()
        meta, arrays = row_data(r)
        w = known_window(r, windows)
        ids = [w['sdc_id']] + [item['track_id'] for item in w['context']]
        assert meta['slot_ids'] == ids + [None] * (15-len(ids))
        s0, cand = L.window_batches(meta, arrays)
        actions = L.actions_for(meta)[:BATCH]
        built = S.build_actions(s0, cand, actions)
        assert all(S.arrays_equal(built[f][0], s0[f]) for f in AGENT_FIELDS)
        L.check_window(meta, s0, cand, actions, built)
        writebacks += sum(act[0] == 1 for act in actions)
        # Use the very same first batch as the ledger when binding its S0 output.
        pred_a, score_a = forward_batch(adapter, built, arrays, len(actions))
        pred_b, score_b = forward_batch(adapter, built, arrays, len(actions))
        xy = float(np.abs(pred_a[0, ..., :2]-pred_b[0, ..., :2]).max())
        delta = float(np.abs(score_a[0]-score_b[0]).max())
        assert xy <= 1e-5 and delta <= 1e-6 and top1(score_a)[0] == top1(score_b)[0]
        assert S.arrays_equal(pred_a[0], pred_b[0]) and S.arrays_equal(score_a[0], score_b[0]), 'B1 repeated S0 bitwise mismatch'
        max_xy, max_score = max(max_xy, xy), max(max_score, delta)
        commit(directory/Path(r['npz_file']).name, CB.npz_bytes(dict(traj=pred_a[0], probs=score_a[0])))
        if completed_windows % 250 == 0:
            print('B1 windows', completed_windows, flush=True)
    summary = dict(seed=seed, windows=len(rows), writebacks=writebacks, max_trajectory_difference_m=max_xy,
                   max_score_difference=max_score, top1_mismatches=0, native_bitwise_pass=len(rows),
                   slot_identity_pass=len(rows), repeated_bitwise_pass=len(rows),
                   batch_size_max=BATCH, elapsed_seconds=time.monotonic()-started)
    save_json(ROOT/f'DONE_gate_{seed}', summary)


def order_forward(adapter, meta, arrays):
    s0, cand = L.window_batches(meta, arrays)
    n = meta['n_occ']
    if n == 0:
        return np.empty((0, 6, 60, 5), np.float32), np.empty((0, 6), np.float32)
    built = S.build_actions(s0, cand, [(1, o, -1) for o in range(1, n+1)])
    for j, slot in enumerate(range(1, n+1)):
        for field in AGENT_FIELDS:
            built[field][j, n] = s0[field][slot]
    return forward_batch(adapter, built, arrays, n)


def checked_npz(path):
    with np.load(path, allow_pickle=False) as packed:
        return {k: packed[k] for k in packed.files}


def ledger(seed, adapter, identity, rows, policy):
    started = time.monotonic()
    directory = ROOT/f'ledger_{seed}'
    (directory/'w').mkdir(parents=True, exist_ok=True)
    store = policy['store']
    assert store == 'xy30'
    header = dict(seed=seed, store=store, gpu=identity['gpu'], device=identity['uuid'],
                  checkpoint=identity['checkpoints'][str(seed)], batch_size=BATCH,
                  cache_index_sha256=sha256_file(DATA/'cache/WINDOWS.jsonl'), tools_sha256=tools_sha256(),
                  matmul_precision='highest', deterministic=True)
    if (directory/'HEADER.json').exists():
        assert load(directory/'HEADER.json') == header
    else:
        save_json(directory/'HEADER.json', header)
    assert load(ROOT/f'DONE_gate_{seed}')['windows'] == len(rows)
    records, identities = [], []
    resumed = 0
    for r in rows:
        check_state()
        meta, arrays = row_data(r)
        gate_ref = checked_npz(ROOT/f'gate_{seed}'/Path(r['npz_file']).name)
        shard = directory/r['npz_file']
        if shard.exists():
            result = checked_npz(shard)
            resumed += 1
        else:
            result, side = L.run_window(adapter, meta, arrays, BATCH, store)
            assert side['window_id'] == r['scenario_id']
            order_traj, order_prob = order_forward(adapter, meta, arrays)
            result.update(order_traj=order_traj if store == 'full' else order_traj[:, :, :30, :2],
                          order_probs=order_prob, order_top1=top1(order_prob), full_s0=gate_ref['traj'])

        sid = meta['scenario_id']
        count = r['native'] + r['deletion'] + r['replacement']
        acts = L.actions_for(meta)
        assert count == len(acts) == len(result['traj'])
        assert len(result['order_traj']) == r['order'] == meta['n_occ']
        assert S.arrays_equal(result['order_top1'], top1(result['order_probs']))
        assert S.arrays_equal(result['top1'], top1(result['probs']))
        for key, col in zip(('a_type', 'o_slot', 'i_index'), zip(*acts)):
            assert result[key].tolist() == list(col)
        assert np.isfinite(result['probs']).all() and np.isfinite(result['order_probs']).all()
        assert np.isfinite(result['traj']).all() and np.isfinite(result['order_traj']).all()
        wanted = gate_ref['traj'] if store == 'full' else gate_ref['traj'][:, :30, :2]
        assert S.arrays_equal(result['traj'][0], wanted), 'S0 trajectory differs from B1'
        assert S.arrays_equal(result['probs'][0], gate_ref['probs']), 'S0 scores differ from B1'
        assert S.arrays_equal(result['full_s0'], gate_ref['traj'])
        if not shard.exists():
            commit(shard, CB.npz_bytes(result))
        table_row = dict(scenario_id=sid, superset_index=r['superset_index'],
                         slot_ids=meta['slot_ids'], candidate_ids=meta['cand_ids'],
                         action_ids=acts, order_slots=list(range(1, r['order']+1)))
        identities.append((canonical_json(table_row)+'\n').encode())
        records.append(dict(scenario_id=sid, superset_index=r['superset_index'], file=r['npz_file'],
                            sha256=sha256_file(shard), actions=count+r['order']))
        if len(records) % 250 == 0:
            print('B2 windows', len(records), flush=True)

    assert sum(r['actions'] for r in records) == load(DATA/'INPUT_SUMMARY.json')['actions_per_seed']
    contents = b''.join(identities)
    if seed == SEEDS[1]:
        assert hashlib.sha256(contents).hexdigest() == sha256_file(ROOT/f'ledger_{SEEDS[0]}/ACTION_IDENTITIES.jsonl')
    commit(directory/'ACTION_IDENTITIES.jsonl', contents)
    save_json(directory/'INDEX.json', records)
    save_json(ROOT/f'DONE_ledger_{seed}', dict(seed=seed, gpu=identity['gpu'], store=store, windows=len(rows),
                                               actions=sum(r['actions'] for r in records), resumed_windows=resumed,
                                               elapsed_seconds=time.monotonic()-started,
                                               artifacts={name: sha256_file(directory/name) for name in
                                                          ('HEADER.json', 'INDEX.json', 'ACTION_IDENTITIES.jsonl')}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('stage', choices=('gate', 'ledger'))
    parser.add_argument('seed', type=int, choices=SEEDS)
    args = parser.parse_args()
    check_state()
    assert tools_sha256() == '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
    for name, digest in load(DATA/'DONE_inputs_shared')['artifacts'].items():
        assert sha256_file(DATA/name) == digest
    rows = [json.loads(s) for s in (DATA/'cache/WINDOWS.jsonl').read_text().splitlines()]
    assert len(rows) == load(DATA/'INPUT_SUMMARY.json')['windows_after']
    identity = load(ROOT/'B0_READY.json')
    checkpoint = identity['checkpoints'][str(args.seed)]
    cfg = load(DATA/'CONFIG_DIFF_CL250.json')['binds'][str(args.seed)]
    assert sha256_file(Path(cfg['path'])) == cfg['sha256']
    for relative, digest in cfg['bound_source_sha256'].items():
        assert sha256_file(Path(URI)/relative) == digest, 'training UniTraj source SHA mismatch'
    bound = {**cfg['bound_source_sha256'], **cfg['bound_import_sha256'], **identity['yaml_shas']}
    adapter = load_checkpoint_model(URI, bound, checkpoint['path'], checkpoint['sha256'], 'cuda:0', 'highest')
    adapter.torch.set_num_threads(1)
    assert adapter.identity['epoch_completed'] == 100
    if args.stage == 'gate':
        windows = {w['scenario_id']: w for w in map(json.loads, (DATA/'stage0/windows.jsonl').read_text().splitlines())}
        gate(args.seed, FiniteForward(adapter), rows, windows)
    else:
        for seed in SEEDS:
            assert (ROOT/f'DONE_gate_{seed}').is_file()
        ledger(args.seed, FiniteForward(adapter), identity, rows, load(DATA/'STORAGE_POLICY.json'))


if __name__ == '__main__':
    main()
