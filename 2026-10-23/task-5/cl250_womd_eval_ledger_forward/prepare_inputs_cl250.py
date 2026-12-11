"""Build the shared CL250 cache from the history of the registered superset."""
import copy
import json
import os
import shutil
import sys
import time
from pathlib import Path
from types import SimpleNamespace

from window_candidates_cl250 import ROOT, UR, OmegaConf, Stage0Dataset, load_scene, np, record_input_access
from input_exclusion import allowed_empty_mask

TRAIN = Path('/home/thsxw/womd_training/cl213/restart_v2')
TOOLS = Path('/home/thsxw/cl131/formal_s20261008/code')
SEEDS = (20261006, 20261007)
CONFIG_SHA = dict(zip(SEEDS, (
    '9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa',
    '78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4',
)))
sys.path[:0] = [str(TOOLS), str(TRAIN/'code')]
from cl131 import cache_build as CB, native_rows as NR, semantics as S
from cl131.common import AGENT_FIELDS, WINDOW_FIELDS, sha256_file, sha256_bytes, tools_sha256
from train_entry import check_route_sources, resolve_model_config

FLOOR = 70_000_000_000
INPUT_KEYS = {'max_num_agents': 15, 'past_len': 21, 'future_len': 60, 'remove_outliers': False}


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def rows(path):
    with path.open(encoding='utf-8') as stream:
        yield from map(json.loads, stream)


def new_json(path, value):
    temp = path.with_suffix(path.suffix + '.part')
    assert not path.exists()
    with temp.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, sort_keys=True, indent=2, allow_nan=False)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    temp.rename(path)


def differences(left, right):
    return {k: dict(training=left.get(k), evaluation=right.get(k))
            for k in sorted(left.keys() | right.keys()) if left.get(k) != right.get(k)}


def evaluation_config(converted):
    documents, resolved = {}, {}
    for seed in SEEDS:
        run = f'womd-s{seed}-v2'
        path = TRAIN/run/'configs'/(run+'.json')
        assert sha256_file(path) == CONFIG_SHA[seed], f'actual training config SHA mismatch {seed}'
        fields = {k: field['value'] for k, field in load(path)['fields'].items()}
        assert Path(fields['unitraj_root']) == UR
        check_route_sources(fields)
        for name, digest in fields['entry_code_sha256'].items():
            assert sha256_file(TRAIN/'code'/name) == digest, f'training entry SHA mismatch {name}'
        cfg = OmegaConf.to_container(resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf), fields), resolve=True)
        assert all(cfg[k] == v for k, v in INPUT_KEYS.items()), f'CL197 preprocessing mismatch {seed}'
        documents[seed] = dict(path=str(path), sha256=CONFIG_SHA[seed],
                               bound_source_sha256=fields['bound_source_sha256'],
                               bound_import_sha256=fields['bound_import_sha256'])
        resolved[seed] = cfg

    training_differences = differences(resolved[SEEDS[0]], resolved[SEEDS[1]])
    assert set(training_differences) <= {'seed', 'exp_name', 'devices', 'train_data_path',
                                        'max_data_num', 'starting_frame', 'cache_path'}, training_differences
    eval_cfg = copy.deepcopy(resolved[SEEDS[0]])
    evaluation_roots = [str(path.parent) for path in converted]
    eval_cfg.update(
        train_data_path=evaluation_roots, val_data_path=evaluation_roots,
        max_data_num=[load(path)['converted'] for path in converted],
        starting_frame=[0] * len(converted), only_train_on_ego=True,
        cache_path=str(ROOT/'cache'), exp_name='cl250_formal_v1_superset',
    )
    diff = {seed: differences(resolved[seed], eval_cfg) for seed in SEEDS}
    for seed, delta in diff.items():
        assert set(delta) <= {'seed', 'exp_name', 'devices', 'train_data_path', 'max_data_num',
                              'val_data_path', 'starting_frame', 'only_train_on_ego', 'cache_path'}, (seed, delta)
    new_json(ROOT/'CONFIG_DIFF_CL250.json', dict(binds=documents, train_to_eval=diff,
                                                training_cross_seed=training_differences))
    new_json(ROOT/'eval_config.json', eval_cfg)
    return eval_cfg


def assert_future_zero(native):
    for field in ('obj_trajs_future_state', 'obj_trajs_future_mask', 'center_gt_trajs', 'center_gt_trajs_mask'):
        assert np.count_nonzero(native[field]) == 0, field
    assert np.count_nonzero(native['center_gt_trajs_src'][21:81]) == 0, 'center_gt_trajs_src future'


def build_window(dataset, native_cls, readconf, w, path):
    scene = load_scene(path)
    scene['metadata'].pop('object_summary', None)
    past = copy.deepcopy(scene)
    kept = [str(tid) for tid, track in scene['tracks'].items()
            if np.asarray(track['state']['valid'][:21]).any()]
    try:
        outputs = dataset.process(dataset.preprocess(scene))
    except Exception as exc:
        exclusion = allowed_empty_mask(exc, UR/'unitraj/datasets/common_utils.py')
        if exclusion is None:
            raise
        return None, None, exclusion

    assert len(outputs) == 1, 'native output count'
    native = outputs[0]
    assert_future_zero(native)
    collated = dataset.collate_fn(outputs)['input_dict']
    expected = [w['sdc_id']] + [o['track_id'] for o in w['context']]
    actual = [kept[j] for j in dataset.actual_sort[:15]]
    assert actual == expected, 'Track.id slot mismatch'
    slot_ids = expected + [None] * (15-len(expected))
    rec = NR.recompute(native_cls, readconf, past, w['sdc_id'], centers='ego')
    rebuilt = CB.rebuild_s0(rec, slot_ids)
    check = CB.t1_compare(native, rebuilt)
    assert all(check.values()), 'S0 native bitwise mismatch'
    for field in AGENT_FIELDS + ('map_polylines', 'map_polylines_mask'):
        assert S.arrays_equal(collated[field][0].numpy(), rebuilt[field]), field

    candidate_ids = [o['track_id'] for o in w['outside']]
    assert set(rec['rows']) == set(expected + candidate_ids)
    s0 = {f: np.asarray(native[f]) for f in AGENT_FIELDS}
    cand = {f: (np.stack([rec['rows'][oid][f] for oid in candidate_ids]) if candidate_ids
                else np.zeros((0,) + s0[f][0].shape, dtype=s0[f].dtype)) for f in AGENT_FIELDS}
    for slot in range(1, len(expected)):
        deleted = S.build_actions(s0, cand, [(1, slot, -1)])
        back = S.writeback({f: deleted[f][0] for f in AGENT_FIELDS}, slot,
                           {f: s0[f][slot] for f in AGENT_FIELDS})
        assert all(S.arrays_equal(back[f], s0[f]) for f in AGENT_FIELDS), 'deletion writeback'

    arrays = {f's0_{f}': a for f, a in s0.items()}
    arrays.update({f'cand_{f}': a for f, a in cand.items()})
    arrays.update({f'w_{f}': np.asarray(native[f]) for f in WINDOW_FIELDS})
    assert not any('gt' in key or 'future' in key for key in arrays)
    meta = dict(window_id=w['scenario_id'], scenario_id=w['scenario_id'], superset_index=w['superset_index'],
                slot_ids=slot_ids, cand_ids=candidate_ids, n_occ=len(expected)-1, N_w=w['N'], L_w=w['L'],
                status='cached', t1=check, future_zero=True)
    return arrays, meta, None


def main():
    started = time.monotonic()
    record_input_access(str(ROOT/'converted/*/raw_identity.jsonl') + ' referenced converted_file (native cache)')
    assert tools_sha256() == '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
    paths = {row['scenario_id']: Path(row['converted_file'])
             for file in sorted((ROOT/'converted').glob('*/raw_identity.jsonl')) for row in rows(file)}
    windows = list(rows(ROOT/'stage0/windows.jsonl'))
    assert len(windows) == len({w['scenario_id'] for w in windows})
    assert len(windows) == load(ROOT/'WINDOW_SCHEMA_CHECK.json')['windows']
    cfg = evaluation_config(sorted((ROOT/'converted').glob('*/conversion_stats.json')))
    dataset = Stage0Dataset(OmegaConf.create(cfg), is_validation=True)
    dataset.starting_frame = 0
    native_cls, _ = NR.load_native_class(str(UR), str(TOOLS/'base_dataset_provenance_cl133.py'),
                                         '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7')
    readconf = dict(cfg, starting_frame=0)
    cache = ROOT/'cache'
    (cache/'w').mkdir(parents=True)
    index_path = cache/'WINDOWS.jsonl'
    failures = 0
    counts = dict(native=0, deletion=0, replacement=0, order=0)
    with index_path.open('x', encoding='utf-8') as index, (ROOT/'EXCLUDED_INPUT_WINDOWS.jsonl').open('x', encoding='utf-8') as excluded:
        for w in windows:
            assert shutil.disk_usage('/mnt/evo').free >= FLOOR
            sid = w['scenario_id']
            arrays, meta, failure = build_window(dataset, native_cls, readconf, w, paths[sid])
            if failure is not None:
                failures += 1
                excluded.write(json.dumps(dict(failure, scenario_id=sid, superset_index=w['superset_index']))+'\n')
                excluded.flush()
                assert failures <= len(windows)//100, 'empty-mask exclusions above 1% of superset'
                continue
            stem = 'w/' + sha256_bytes(sid.encode())
            npz = cache/(stem+'.npz')
            payload = CB.npz_bytes(arrays)
            assert shutil.disk_usage('/mnt/evo').free-len(payload)-65536 >= FLOOR
            temp = npz.with_suffix('.npz.part')
            assert not npz.exists()
            with temp.open('xb') as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            temp.rename(npz)
            new_json(cache/(stem+'.json'), meta)
            n = meta['n_occ']
            r = dict(window_id=sid, scenario_id=sid, superset_index=w['superset_index'], status='cached',
                     meta_file=stem+'.json', npz_file=stem+'.npz', meta_sha256=sha256_file(cache/(stem+'.json')),
                     npz_sha256=sha256_file(npz), native=1, deletion=n, replacement=14*w['L'], order=n)
            index.write(json.dumps(r)+'\n')
            index.flush()
            for k in counts:
                counts[k] += r[k]
    assert counts['native'] == len(windows)-failures and counts['native'] > 0
    new_json(ROOT/'A4_INPUT_SUMMARY.json', dict(population='superset', windows_before=len(windows),
                                              excluded_empty_masks=failures, windows_after=counts['native'],
                                              actions=counts, cache_index_sha256=sha256_file(index_path),
                                              future_zero_assertions=counts['native'],
                                              elapsed_seconds=time.monotonic()-started))


if __name__ == '__main__':
    main()
