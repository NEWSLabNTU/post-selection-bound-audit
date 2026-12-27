"""P5X: Wayformer WOMD action cache, the P5 build extended to objects beyond the 32 native slots (RELEASE CL1020-30-R1 4.2).
usage: build_candidates_wf.py PLAN_JSON PLAN_SHA256        CPU only, nice 19; one attempt per output folder

Same source scenes, same clearing right after deserialization, same native preprocess -> process and the same bound
files as the P5 build (its own functions are imported, digest-checked).  One thing differs: max_num_agents is the number
of tracks of the scene, so the native distance order is kept to its end instead of being cut at 32.
  pool        every object with a valid frame in 0..20 (base_dataset valid_past_mask; the pool of wfledger/history.py)
  slots       the first 32 of the native order; must equal the sealed P5 cache byte for byte, all 14 fields
  candidates  the rest of the pool in UTF-8 byte order of the object id, projected to the same ego anchor
Per window two checks tie ids to rows without using the native order: validity bits against the cleared scene, and the
distance to the ego at frame 20 recomputed from the scene.  Output: wfledger/history.py cache format, windows in raw UTF-8
byte order of scenario_id (position in INDEX.json = ordinal).  No future value is stored.
"""
import contextlib
import datetime
import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NEED = {'p5_code', 'p5_code_sha256', 'window_list', 'window_list_sha256', 'window_count', 'converted_root',
        'converted_shard_count', 'config', 'config_sha256', 'p5_cache', 'p5_cache_sha256', 'write_prefix', 'output_dir',
        'min_free_disk_bytes'}
AGENT = {'obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos'}
SLOTS, ANCHOR, DIST_TOL_M = 32, 20, 2e-3
PURPOSE = 'Wayformer WOMD action cache (history and map, objects beyond 32 slots); futures cleared right after deserialization; no future field stored'


def load_p5(p):
    """The P5 builder as a module, after its digest and its helpers' digests are checked."""
    code = Path(p['p5_code'])
    for name, want in p['p5_code_sha256'].items():
        if hashlib.sha256((code / name).read_bytes()).hexdigest() != want:
            raise SystemExit('REFUSED P5 code differs: ' + name)
    sys.path.insert(0, str(code))
    spec = importlib.util.spec_from_file_location('p5_builder', str(code / 'build_eval_wf_b.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ALLOWED_WRITE_PREFIX = Path(p['write_prefix'])
    module.ACCESS_PURPOSE = PURPOSE
    return module


def pool_rows(b, dataset, record, scene, key, sdc, quiet):
    """(ids in native order, native sample with the whole pool) for one cleared scene."""
    raw = {}
    for name, track in scene['tracks'].items():       # kept before preprocess: the second, order-free source of identity
        state = track['state']
        raw[str(name)] = (np.array(state['valid']).reshape(-1)[:ANCHOR + 1].astype(bool),
                          np.array(state['position'], np.float64)[ANCHOR, :2])
    with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
        internal = dataset.preprocess(scene)
    info = internal['track_infos']
    ids = [str(x) for x in info['object_id']]
    if len(set(ids)) != len(ids):
        b.refuse('duplicate object id in ' + key)
    dataset.config.max_num_agents = max(SLOTS, len(ids))
    record.clear()
    with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
        out = dataset.process(internal)
    if out is None or len(out) != 1:
        b.refuse('ego not kept as the one centre for ' + key)
    sample, = out
    if str(sample['scenario_id']) != key or str(sample['center_objects_id']) != sdc:
        b.refuse('scene or centre differs for ' + key)
    past = np.asarray(info['trajs'])[:, :ANCHOR + 1, -1]
    legal = [i for i, row in zip(ids, past) if row.sum() != 0]
    if not record or record[0].shape != (1, len(legal)):
        b.refuse('the object order was not captured for ' + key)
    order = [legal[i] for i in record[0][0]]
    n = len(order)
    if n != len(set(order)) or sample['obj_trajs'].shape[0] != max(SLOTS, len(ids)) or sample['obj_trajs_mask'][n:].any():
        b.refuse('pool size differs from the native rows for ' + key)
    ego = raw[sdc][1]
    for i, name in enumerate(order):
        valid, xy = raw[name]
        if not np.array_equal(sample['obj_trajs_mask'][i], valid):
            b.refuse('validity of row %d is not that of object %s in %s' % (i, name, key))
        if valid[ANCHOR] and abs(np.hypot(*(xy - ego)) - np.hypot(*sample['obj_trajs_pos'][i, ANCHOR, :2].astype(np.float64))) > DIST_TOL_M:
            b.refuse('position of row %d is not that of object %s in %s' % (i, name, key))
    if order[0] != sdc:
        b.refuse('the ego is not in slot 0 of ' + key)
    return order, sample


def same_as_p5(b, sample, group, key):
    """The first 32 rows and every other field against the sealed P5 record."""
    if set(group.keys()) != set(b.FIELDS):
        b.refuse('P5 record has other fields: ' + key)
    for field in b.FIELDS:
        mine = b.stored(sample[field])
        if field in AGENT:
            mine = mine[:SLOTS]
        theirs = np.asarray(group[field][()])
        if (mine.dtype, mine.shape) != (theirs.dtype, theirs.shape) or mine.tobytes() != theirs.tobytes():
            b.refuse('P5 record differs at %s of %s' % (field, key))


def windows(b, p, keys, sources, dataset, read_scenario, record, cache, quiet, seen):
    from wfledger import history as H
    for key in keys:
        path, sdc = sources[key]
        b.CURRENT['key'] = key
        scene = read_scenario(str(path.parent), {path.name: ''}, path.name)
        seen['deserialized'] += 1
        b.clear_future(scene)
        b.assert_cleared(scene, key)
        anchor_us = int(round(float(np.asarray(scene['metadata']['ts'])[ANCHOR]) * 1e6))
        order, sample = pool_rows(b, dataset, record, scene, key, sdc, quiet)
        same_as_p5(b, sample, cache[key], key)
        pool = {name: {f: np.asarray(sample[f][i]) for f in H.AGENT_FIELDS} for i, name in enumerate(order)}
        native = {f: cache[key][f][()] for f in H.AGENT_FIELDS + H.MAP_FIELDS}
        identity = dict(recording_id=key, anchor_us=anchor_us, center_id=sdc)
        slots = tuple(order[:SLOTS]) + (None,) * max(0, SLOTS - len(order))
        window = H.build_window(identity, dict(identity), key, 'original', slots, native, pool)
        if window.candidate_ids != tuple(sorted(order[SLOTS:], key=lambda s: s.encode('utf-8'))):
            b.refuse('candidates are not the rest of the pool in ' + key)
        seen['pool'].append(len(order))
        seen['actions'].append(len(window.actions))
        yield window


def main(argv):
    raw = Path(argv[1]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != argv[2]:
        raise SystemExit('REFUSED plan digest differs')
    p = json.loads(raw)
    if set(p) != NEED:
        raise SystemExit('REFUSED plan fields differ')
    b = load_p5(p)
    if os.path.realpath(sys.executable) != os.path.realpath(b.PYTHON):
        b.refuse('not the bound interpreter: ' + sys.executable)
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
        b.refuse('GPU visible or not nice 19')
    prefix, target = Path(p['write_prefix']), Path(os.path.abspath(p['output_dir']))
    if prefix not in target.parents or target.exists():
        b.refuse('output folder exists or is outside the write prefix')
    status = os.statvfs(str(prefix))
    if status.f_bavail * status.f_frsize < p['min_free_disk_bytes']:
        b.refuse('free disk below the floor')
    if b.sha_file(p['config']) != p['config_sha256'] or b.sha_file(p['p5_cache']) != p['p5_cache_sha256']:
        b.refuse('builder config or P5 cache digest differs')
    keys = sorted(b.window_keys(p), key=lambda s: s.encode('utf-8'))
    b.ACCESS_LOG = prefix / (target.name + '_INPUT_PROCESS_ACCESS.jsonl')
    b.access_line('start', registered_windows=len(keys), window_manifest_sha256=p['window_list_sha256'],
                  output_scope=str(target), output_future_field_count=0)
    seen, done = dict(deserialized=0, pool=[], actions=[]), None
    try:
        done = build(b, p, keys, target, seen)
    finally:
        b.access_line('end', registered_windows=len(keys), window_manifest_sha256=p['window_list_sha256'],
                      deserialized_scenarios=seen['deserialized'], stored_scenarios=len(keys) if done else 0,
                      output_future_field_count=0, outcome='completed' if done else 'stopped; the folder is not a cache')


def build(b, p, keys, target, seen):
    started, t0 = datetime.datetime.now().astimezone().isoformat(), time.monotonic()
    sources = b.sources_for(p, keys)
    base, dataset_class, read_scenario = b.import_dataset(Path(p['p5_code']) / 'unitraj_copy')
    import scalar_argsort
    record, plain = [], scalar_argsort.argsort

    def recorded(a, axis=-1):
        order = plain(a, axis)
        record.append(order)
        return order
    scalar_argsort.argsort = recorded                  # first call of a window is line 624, the object order
    calls, _ = b.install_scalar_argsort(base)
    from omegaconf import OmegaConf
    cfg = json.loads(Path(p['config']).read_text(encoding='utf-8'))
    if cfg['only_train_on_ego'] is not True or cfg['max_num_agents'] != SLOTS or cfg['remove_outliers'] is not False:
        b.refuse('builder config is not the P5 one')
    dataset = dataset_class.__new__(dataset_class)
    dataset.config, dataset.is_validation, dataset.starting_frame = OmegaConf.create(cfg), True, 0
    dataset.data_loaded_memory, dataset.file_cache = [], {}
    sys.path.insert(0, str(HERE))
    import h5py
    from wfledger import history as H
    from wfledger.storage import file_sha
    code = {f.relative_to(HERE).as_posix(): file_sha(f) for f in sorted(HERE.rglob('*.py'))}
    bindings = dict(h5_sha256=p['p5_cache_sha256'], window_manifest_sha256=p['window_list_sha256'],
                    projection_sha256=b.UNITRAJ_SHA['unitraj/datasets/base_dataset.py'],
                    source_sha256=hashlib.sha256(json.dumps([code, p['p5_code_sha256'], b.UNITRAJ_SHA], sort_keys=True).encode()).hexdigest())
    with h5py.File(p['p5_cache'], 'r') as cache, open(str(target) + '_native_output.txt', 'x') as quiet:
        if sorted(cache.keys()) != sorted(keys):
            b.refuse('P5 cache windows differ from the window list')
        index_sha = H.save_cache(target, windows(b, p, keys, sources, dataset, read_scenario, record, cache, quiet, seen), bindings)
    built = time.monotonic() - t0
    index = H.load_cache_index(target, index_sha)
    for row in index['windows']:                       # every shard back from disk through the ledger's own reader
        H.load_window(target, row)
    if [r['key']['recording_id'] for r in index['windows']] != keys:
        b.refuse('cache order is not the ordinal order')
    pool, actions = np.array(seen['pool']), np.array(seen['actions'])
    receipt = dict(
        kind='Wayformer WOMD action cache', index_sha256=index_sha, windows=len(keys), bindings=bindings, code=code,
        plan_sha256=sys.argv[2], argsort_calls_by_line={str(k): v for k, v in sorted(calls.items())},
        windows_with_candidates=int((pool > SLOTS).sum()), candidates=int(np.maximum(pool - SLOTS, 0).sum()),
        pool_quantiles_0_25_50_75_100=[int(x) for x in np.percentile(pool, [0, 25, 50, 75, 100], method='lower')],
        actions=int(actions.sum()), actions_max_per_window=int(actions.max()),
        batches_of_128=int(np.ceil(actions / 128).sum()), ledger_bytes_full=int(actions.sum()) * 7226,
        future_fields_stored=0, started=started, ended=datetime.datetime.now().astimezone().isoformat(),
        build_seconds=round(built, 1), readback_seconds=round(time.monotonic() - t0 - built, 1),
        imported_sources={k: v for k, v in b.imported_sources(Path(p['p5_code']) / 'unitraj_copy').items() if k.startswith('unitraj')})
    with (target / 'BUILD_RECEIPT.json').open('x', encoding='utf-8') as handle:
        json.dump(receipt, handle, indent=1, sort_keys=True)
    print('BUILD_DONE ' + json.dumps({k: v for k, v in receipt.items() if k not in ('imported_sources', 'code')}, sort_keys=True), flush=True)
    return receipt


if __name__ == '__main__':
    main(sys.argv)
