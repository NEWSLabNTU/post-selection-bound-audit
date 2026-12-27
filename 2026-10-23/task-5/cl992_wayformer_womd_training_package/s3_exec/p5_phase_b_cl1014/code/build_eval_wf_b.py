"""CL1014 Wayformer WOMD P5 builder (phase B, CL1014-05: phase B folder, access lines, line-788 cut-tie reading; r4: non-SIMD argsort order at base_dataset lines 624/788/916, CL1014-04; r3: scan pass over every window first, CL1014-03 Q2; r2: converted root resolved once): history/map evaluation inputs through the bound native
WayformerDataset preprocess -> process, futures cleared right after deserialization, the ego as the one centre.

usage: python -B -s build_eval_wf_b.py PLAN_JSON PLAN_SHA256
  mode "build"     : map the window keys to converted scenes, build, read back, write the receipt
  mode "list_only" : P1 on the window list only (digest, count, unique keys); no scene is opened

Follows the MTR evaluation build (CL722 supplement 06, womd_eval_history_candidate_241.sh b55d0073...):
same clearing, same 14-field allow-list, same refusal when the ego does not come out as the one centre, no
postprocess (it computes Kalman difficulty and trajectory type from the future).  The transformation is the
training writer's: CL447 wf_native.native_write runs WayformerDataset.process_data_chunk over preprocess ->
process -> postprocess with the resolved formal config; here preprocess -> process with that config and
only_train_on_ego true (evaluation branch, accepted by CL1014-01 item 3).
"""
import collections
import contextlib
import datetime
import hashlib
import json
import os
import pickle
import sys
import time
import traceback
import types
from pathlib import Path

import numpy as np

FIELDS = ('scenario_id', 'obj_trajs', 'obj_trajs_mask', 'track_index_to_predict', 'obj_trajs_pos',
          'obj_trajs_last_pos', 'center_objects_world', 'center_objects_id', 'center_objects_type', 'map_center',
          'map_polylines', 'map_polylines_mask', 'map_polylines_center', 'dataset_name')
HISTORY = 21                      # frames 0..20; frame 20 is the current frame (past_len 21)
ALLOWED_WRITE_PREFIX = Path('/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014')   # CL1014-05 access block (phase B)
ACCESS_LOG = ALLOWED_WRITE_PREFIX / 'INPUT_PROCESS_ACCESS.jsonl'
ACCESS_PURPOSE = 'Wayformer WOMD evaluation inputs (history and map); futures cleared right after deserialization; no evaluation future field stored'
ACCESS_FILE_SET = '/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)'
CURRENT = {'key': None}           # the window being processed (for the line-788 reading)
CUT = 384                        # num_of_src_polylines (MAP_SHAPE[0])
EMPTY = 1e10                     # distance base_dataset gives to empty segments (line 787)
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
UNITRAJ_SHA = {  # the training writer's bound files (142 BINDING_INPUTS, config c6c8e65a bound_source_sha256)
    'unitraj/datasets/base_dataset.py': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
    'unitraj/datasets/common_utils.py': 'f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a',
    'unitraj/datasets/types.py': 'ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850',
    'unitraj/datasets/wayformer_dataset.py': 'd2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490',
}
OBJ_SHAPE = (32, 21)              # max_num_agents x past_len
MAP_SHAPE = (384, 30)             # max_num_roads x max_points_per_lane


def access_line(kind, **fields):
    row = dict(access_accounting='build, not a read', kind=kind, pid=os.getpid(), purpose=ACCESS_PURPOSE,
               file_set=ACCESS_FILE_SET, time=datetime.datetime.now().astimezone().isoformat(), **fields)
    with ACCESS_LOG.open('x' if kind == 'start' else 'a', encoding='utf-8') as h:
        h.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')
    print('ACCESS_LINE ' + json.dumps(row, sort_keys=True, ensure_ascii=False), flush=True)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    return sha_bytes(Path(p).read_bytes())


def refuse(msg):
    print('REFUSED', msg, flush=True)
    raise SystemExit(3)


# ---- P1 -------------------------------------------------------------------------------------------------
def window_keys(plan):
    raw = Path(plan['window_list']).read_bytes()
    got = sha_bytes(raw)
    if got != plan['window_list_sha256']:
        refuse('P1 window list digest %s != bound %s' % (got, plan['window_list_sha256']))
    rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
    keys = [r['window_id'] for r in rows]
    if len(keys) != plan['window_count']:
        refuse('P1 window count %d != bound %d' % (len(keys), plan['window_count']))
    if len(set(keys)) != len(keys):
        refuse('P1 duplicate window keys')
    if any(r['scenario_id'] != r['window_id'] for r in rows):
        refuse('P1 window_id differs from scenario_id')
    print('P1_PASS keys=%d sha256=%s' % (len(keys), got), flush=True)
    return keys


def sources_for(plan, keys):
    root = Path(plan['converted_root'])
    # r2: the converted root may itself be a link (241 /mnt/evo/thsxw/womd_train points to the relocated tree under
    # /home since 12-02); it is resolved once, and every manifest and scene file must resolve exactly to
    # <resolved root>/<shard>/<name>, so no link below the root is followed.
    real_root = root.resolve(strict=True)
    manifests = sorted(root.glob('*/raw_identity.jsonl'))
    if len(manifests) != plan['converted_shard_count']:
        refuse('converted shard count %d != bound %d' % (len(manifests), plan['converted_shard_count']))
    needed, out = set(keys), {}
    for m in manifests:
        if m.resolve(strict=True) != real_root / m.parent.name / m.name:
            refuse('converted manifest path is not canonical below the root: %s' % m)
        for line in m.read_bytes().splitlines():
            row = json.loads(line)
            k = row['scenario_id']
            if k not in needed:
                continue
            path = Path(row['converted_file'])
            if (k in out or path.parent != m.parent or path.suffix != '.pkl'
                    or path.resolve(strict=True) != real_root / m.parent.name / path.name):
                refuse('missing or ambiguous source for %s' % k)
            out[k] = (path, str(row['sdc_id']))
    if set(out) != needed:
        refuse('converted sources do not cover the window keys (%d of %d)' % (len(out), len(needed)))
    return out


# ---- P2 -------------------------------------------------------------------------------------------------
def clear_future(scene):
    """Right after deserialization, before any preprocessing (the MTR evaluation build's history_only)."""
    for track in scene['tracks'].values():
        for series in track['state'].values():
            series[HISTORY:] = 0
    for signal in scene['dynamic_map_states'].values():
        for key, series in signal['state'].items():
            signal['state'][key] = series[:HISTORY]
    ts = scene['metadata']['ts']
    ts[HISTORY:] = [0] * max(0, len(ts) - HISTORY)
    scene['metadata'].pop('object_summary', None)


def assert_cleared(scene, key):
    """The P2 check: refuses a scene in which any value from frame 21 on survives."""
    for tid, track in scene['tracks'].items():
        for name, series in track['state'].items():
            tail = np.asarray(series)[HISTORY:]
            if tail.size and np.any(tail != 0):
                refuse('P2 %s track %s state %s holds a nonzero value from frame %d on' % (key, tid, name, HISTORY))
    for sid, signal in scene['dynamic_map_states'].items():
        for name, series in signal['state'].items():
            if len(series) > HISTORY:
                refuse('P2 %s signal %s state %s longer than %d frames' % (key, sid, name, HISTORY))
    tail = np.asarray(scene['metadata']['ts'])[HISTORY:]
    if tail.size and np.any(tail != 0):
        refuse('P2 %s timestamps from frame %d on not cleared' % (key, HISTORY))
    if 'object_summary' in scene['metadata']:
        refuse('P2 %s object_summary kept' % key)


# ---- import of the bound UniTraj files ------------------------------------------------------------------
def import_dataset(code):
    for rel, digest in UNITRAJ_SHA.items():
        if sha_file(code / rel) != digest:
            refuse('UniTraj copy digest differs: ' + rel)
    sys.path.insert(0, str(code))
    for name, path in (('unitraj', code / 'unitraj'), ('unitraj.datasets', code / 'unitraj/datasets'),
                       ('unitraj.utils', code / 'unitraj/utils')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    from scenarionet.common_utils import read_scenario
    return base, WayformerDataset, read_scenario


def imported_sources(code):
    out = {}
    for name, mod in sorted(sys.modules.items()):
        f = getattr(mod, '__file__', None)
        if not f:
            continue
        f = os.path.realpath(f)
        if f.startswith(str(code) + '/') or '/repos/MetaDrive/' in f or '/repos/ScenarioNet/' in f or '/unitraj_av2_v1/' in f and 'site-packages' not in f:
            out[name] = {'path': f, 'sha256': sha_file(f)}
    return out


# ---- P3 -------------------------------------------------------------------------------------------------
def stored(value):
    if isinstance(value, str):
        value = np.bytes_(value)
    data = np.asarray(value)
    if data.dtype.hasobject:
        refuse('object dtype in a stored field')
    return data


def location(exc):
    frames = traceback.extract_tb(exc.__traceback__)
    last = frames[-1]
    native = [f for f in frames if '/unitraj_copy/' in f.filename]
    deep = native[-1] if native else last
    return {'last': '%s:%d %s' % (last.filename, last.lineno, last.name),
            'native': '%s:%d %s' % (deep.filename, deep.lineno, deep.name)}


def scan(keys, sources, dataset, read_scenario, quiet):
    """CL1014-03 Q2: every window through clearing and the native transform; nothing stored. Returns the listed windows."""
    listed, count = [], 0
    for key in keys:
        path, sdc = sources[key]
        CURRENT['key'] = key
        scene = read_scenario(str(path.parent), {path.name: ''}, path.name)
        count += 1
        clear_future(scene)
        assert_cleared(scene, key)
        with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
            try:
                outputs, exc = dataset.process(dataset.preprocess(scene)), None
            except Exception as caught:  # noqa: BLE001 - listed, not swallowed
                outputs, exc = None, caught
        if exc is not None:
            listed.append(dict(key=key, kind='raised', type=type(exc).__name__, message=str(exc)[:300], **location(exc)))
            continue
        if outputs is None or len(outputs) != 1:
            listed.append(dict(key=key, kind='not_one_centre', type='', message='outputs=%s' % (None if outputs is None else len(outputs)), last='', native=''))
            continue
        sample, = outputs
        if str(sample['scenario_id']) != key or str(sample['center_objects_id']) != sdc \
                or sample['obj_trajs'].shape[:2] != OBJ_SHAPE or sample['map_polylines'].shape[:2] != MAP_SHAPE:
            listed.append(dict(key=key, kind='wrong_centre_or_capacity', type='', message='%s %s %s %s' % (
                sample['scenario_id'], sample['center_objects_id'], sample['obj_trajs'].shape, sample['map_polylines'].shape), last='', native=''))
    return listed, count


def build(plan, keys, sources, dataset, read_scenario, target, fp):
    import h5py
    output = target / '0.h5'
    catalog_path = target / 'record_digests.jsonl'
    order, count, logical = {}, 0, 0
    begin = time.monotonic()
    with h5py.File(output, 'x') as dst, catalog_path.open('x', encoding='utf-8') as catalog, \
            (target / 'native_output.txt').open('x') as quiet:
        for key in keys:
            path, sdc = sources[key]
            CURRENT['key'] = key
            mapping = {path.name: ''}
            before = path.stat()
            scene = read_scenario(str(path.parent), mapping, path.name)
            count += 1
            clear_future(scene)
            assert_cleared(scene, key)
            after = path.stat()
            if (before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
                refuse('source changed during the read: ' + key)
            with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
                try:
                    outputs = dataset.process(dataset.preprocess(scene))
                except Exception as exc:  # noqa: BLE001 - every exception is a refusal, reported
                    outputs = ('EXC', type(exc).__name__, str(exc))
            if isinstance(outputs, tuple):
                refuse('native preprocessing raised for %s: %s %s' % (key, outputs[1], outputs[2][:200]))
            if outputs is None or len(outputs) != 1:
                refuse('ego not kept as the one centre for %s (outputs=%s)' % (key, None if outputs is None else len(outputs)))
            sample, = outputs
            if str(sample['scenario_id']) != key or str(sample['center_objects_id']) != sdc:
                refuse('scene or centre differs for %s: %s / %s' % (key, sample['scenario_id'], sample['center_objects_id']))
            if sample['obj_trajs'].shape[:2] != OBJ_SHAPE or sample['map_polylines'].shape[:2] != MAP_SHAPE:
                refuse('capacity differs for %s: %s %s' % (key, sample['obj_trajs'].shape, sample['map_polylines'].shape))
            group = dst.create_group(key)
            digests = {}
            for field in FIELDS:
                data = stored(sample[field])
                options = {'compression': 'lzf', 'chunks': data.shape} if data.shape else {}
                group.create_dataset(field, data=data, **options)
                digests[field] = fp.field_digest(field, data)
                logical += data.nbytes
            catalog.write(json.dumps({'record_key': key, 'digests': digests}, sort_keys=True) + '\n')
            order[key] = {'h5_path': str(output)}
    seconds = time.monotonic() - begin
    if list(order) != keys:
        refuse('written keys differ from the window keys')
    with (target / 'file_list.pkl').open('xb') as meta:
        pickle.dump(order, meta, protocol=pickle.HIGHEST_PROTOCOL)
    return count, seconds, logical


ARGSORT_LINES = (624, 788, 916)   # the argsort calls of base_dataset.py c190bd89 (get_agent_data, get_map_data, manual split)


def install_scalar_argsort(base):
    """Route base_dataset's np.argsort through scalar_argsort (numpy's non-SIMD order); count calls per line."""
    import scalar_argsort
    real = np
    calls = collections.Counter()
    cut_ties = {}   # window key -> reading at line 788 (first call per window, i.e. the scan pass)

    class NumpyProxy(types.ModuleType):
        def __getattr__(self, name):
            return getattr(real, name)

    proxy = NumpyProxy('numpy_scalar_argsort_proxy')

    def argsort(a, axis=-1, **kw):
        line = sys._getframe(1).f_lineno
        if line not in ARGSORT_LINES or kw:
            raise RuntimeError('argsort called from base_dataset line %d with %s: not one of the three bound calls' % (line, kw))
        calls[line] += 1
        out = scalar_argsort.argsort(a, axis)
        if line == 788 and CURRENT['key'] not in cut_ties:
            d = real.asarray(a)
            rows = []
            for r in range(d.shape[0]):
                n = d.shape[-1]
                if n <= CUT:
                    rows.append({'columns': int(n), 'tie_at_cut': False})
                    continue
                v384, v385 = float(d[r, out[r, CUT - 1]]), float(d[r, out[r, CUT]])
                group = real.flatnonzero(d[r] == v384)
                kept = int(real.isin(group, out[r, :CUT]).sum())
                rows.append({'columns': int(n), 'tie_at_cut': v384 == v385, 'empty': v384 >= EMPTY,
                             'd384': v384, 'd385': v385, 'tie_group': int(group.size), 'tie_kept': kept})
            cut_ties[CURRENT['key']] = rows
        return out

    proxy.argsort = argsort
    base.np = proxy
    return calls, cut_ties


def main(argv):
    plan_path = Path(argv[1])
    if sha_file(plan_path) != argv[2]:
        refuse('plan digest differs')
    plan = json.loads(plan_path.read_text(encoding='utf-8'))
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here))
    import fingerprint as fp
    if os.path.realpath(sys.executable) != os.path.realpath(PYTHON):
        refuse('not the bound interpreter: ' + sys.executable)
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '' or os.nice(0) != 19:
        refuse('GPU visible or not nice 19')
    keys = window_keys(plan)
    if plan['mode'] == 'list_only':
        print('LIST_ONLY_DONE', flush=True)
        return
    # P5: the target is a new folder under the allowed prefix, created by this process
    target = Path(os.path.abspath(plan['output_dir']))
    if ALLOWED_WRITE_PREFIX not in target.parents:
        refuse('P5 write target outside %s: %s' % (ALLOWED_WRITE_PREFIX, target))
    if target.exists():
        refuse('P5 write target exists: %s' % target)
    cfg = json.loads(Path(plan['config']).read_text(encoding='utf-8'))
    if sha_file(plan['config']) != plan['config_sha256']:
        refuse('builder config digest differs')
    if cfg['only_train_on_ego'] is not True:
        refuse('evaluation branch needs only_train_on_ego true')
    access_line('start', registered_windows=len(keys), window_manifest_sha256=plan['window_list_sha256'],
                output_scope=str(ALLOWED_WRITE_PREFIX), output_future_field_count=0)
    sources = sources_for(plan, keys)
    code = here / 'unitraj_copy'
    base, WayformerDataset, read_scenario = import_dataset(code)
    ARGSORT_CALLS, CUT_TIES = install_scalar_argsort(base)
    from omegaconf import OmegaConf
    dataset = WayformerDataset.__new__(WayformerDataset)
    dataset.config, dataset.is_validation, dataset.starting_frame = OmegaConf.create(cfg), True, 0
    dataset.data_loaded_memory, dataset.file_cache = [], {}
    t0 = time.monotonic()
    with open('scan_native_output.txt', 'x') as quiet:  # native prints of the scan pass, kept in the working folder
        listed, scanned = scan(keys, sources, dataset, read_scenario, quiet)
    print('SCAN scenes=%d listed=%d seconds=%.1f' % (scanned, len(listed), time.monotonic() - t0), flush=True)
    for row in listed:
        print('LISTED ' + json.dumps(row, sort_keys=True), flush=True)
    real_ties = sorted(k for k, rows in CUT_TIES.items() if any(r['tie_at_cut'] and not r['empty'] for r in rows))
    empty_ties = sorted(k for k, rows in CUT_TIES.items() if any(r['tie_at_cut'] and r['empty'] for r in rows))
    over_cut = sum(1 for rows in CUT_TIES.values() if any(r['columns'] > CUT for r in rows))
    print('CUT_TIE_788 windows_read=%d windows_over_384_columns=%d tie_at_cut_nonempty=%d tie_at_cut_empty_padding=%d'
          % (len(CUT_TIES), over_cut, len(real_ties), len(empty_ties)), flush=True)
    for k in real_ties:
        print('CUT_TIE ' + json.dumps({'key': k, 'rows': CUT_TIES[k]}, sort_keys=True), flush=True)
    if listed:
        print('STOPPED %d listed windows; no cache written; target not created: %s' % (len(listed), target), flush=True)
        access_line('end', registered_windows=len(keys), window_manifest_sha256=plan['window_list_sha256'],
                    deserialized_scenarios=scanned, stored_scenarios=0, output_future_field_count=0,
                    outcome='stopped by the scan rule; no cache written')
        raise SystemExit(4)
    target.mkdir(mode=0o700)
    started = datetime.datetime.now().astimezone().isoformat()
    count, seconds, logical = build(plan, keys, sources, dataset, read_scenario, target, fp)
    import h5py
    receipt = {'pid': os.getpid(), 'scan_deserialized_scenes': scanned,
               'cut_tie_788': {'windows_read': len(CUT_TIES), 'windows_over_384_columns': over_cut,
                               'tie_at_cut_nonempty': real_ties, 'tie_at_cut_empty_padding': len(empty_ties)},
               'started': started, 'ended': datetime.datetime.now().astimezone().isoformat(), 'records': len(keys),
               'deserialized_scenes': count, 'build_seconds': seconds, 'logical_field_bytes': logical,
               'window_list_sha256': plan['window_list_sha256'], 'config_sha256': plan['config_sha256'],
               'fields': list(FIELDS), 'future_fields_stored': 0, 'python': sys.version.split()[0],
               'numpy': np.__version__, 'h5py': h5py.__version__,
               'argsort_calls_by_line': {str(k): v for k, v in sorted(ARGSORT_CALLS.items())},
               'imported_sources': imported_sources(code),
               'files': {n: {'bytes': (target / n).stat().st_size, 'sha256': sha_file(target / n)}
                         for n in ('0.h5', 'file_list.pkl', 'record_digests.jsonl')}}
    with (target / 'build_receipt.json').open('x', encoding='utf-8') as h:
        json.dump(receipt, h, indent=1, sort_keys=True)
    print('BUILD_DONE', json.dumps({k: receipt[k] for k in ('records', 'build_seconds', 'logical_field_bytes')}), flush=True)


if __name__ == '__main__':
    main(sys.argv)
