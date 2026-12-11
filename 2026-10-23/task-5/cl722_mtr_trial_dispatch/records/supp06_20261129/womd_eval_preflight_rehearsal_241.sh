set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
cd /home/thsxw/cl722_supp06_20261129
test ! -e eval_runtime && test ! -e eval_history_map && test ! -e supp06_womd_eval_history_241.py
test "$(id -u)" = 1000090
df -B1 --output=source,avail,target .
printf '%s  %s\n' 9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f build_bindings.json \
  88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6 mtr_build.py \
  34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475 supp06_pack_training.py | sha256sum -c -
set -C
mkdir -m 700 eval_rehearsal_00
cat > eval_rehearsal_00/candidate.txt <<'SUPP06_FIXTURE_candidate_txt'
set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
cd /home/thsxw/cl722_supp06_20261129
set -C
test ! -e eval_history_map
printf '%s  %s\n' 9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f build_bindings.json \
  88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6 mtr_build.py \
  34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475 supp06_pack_training.py | sha256sum -c -
cat > supp06_womd_eval_history_241.py <<'SUPP06_WOMD_HISTORY_SOURCE'
"""Build the CL250 window set through native MTR history/map preprocessing on 241."""

import contextlib
import datetime
import hashlib
import json
import os
import pickle
import stat
import subprocess
import sys
import time
from pathlib import Path

import h5py
import numpy as np

from supp06_pack_training import facts, put, record


ROOT = Path('/home/thsxw/cl722_supp06_20261129')
ORIGINAL = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
CONVERTED = ORIGINAL / 'converted'
WINDOWS = ORIGINAL / 'cache/WINDOWS.jsonl'
WINDOW_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
SOURCE = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
FIELDS = ('scenario_id', 'obj_trajs', 'obj_trajs_mask', 'track_index_to_predict', 'obj_trajs_pos',
          'obj_trajs_last_pos', 'center_objects_world', 'center_objects_id', 'center_objects_type', 'map_center',
          'map_polylines', 'map_polylines_mask', 'map_polylines_center', 'dataset_name')


def json_lines(raw):
    return [json.loads(line) for line in raw.splitlines()]


def window_plan(checked):
    windows = json_lines(checked(WINDOWS, WINDOW_SHA))
    wanted = [item['window_id'] for item in windows]
    if len(set(wanted)) != len(wanted) or len(wanted) != 5858 or any(row['scenario_id'] != row['window_id'] for row in windows):
        raise ValueError('Registered window key set differs')
    needed = set(wanted)
    sources = {}
    manifests = sorted(CONVERTED.glob('*/raw_identity.jsonl'))
    if len(manifests) != 20:
        raise ValueError('Registered converted validation shard metadata count differs')
    for m in manifests:
        if m.resolve(strict=True) != m or not stat.S_ISREG(m.stat().st_mode):
            raise ValueError('Converted validation metadata path is not canonical')
        for line in m.read_bytes().splitlines():
            row = json.loads(line)
            key = row['scenario_id']
            if key not in needed:
                continue
            path = Path(row['converted_file'])
            if key in sources or m.parent not in path.parents or path.suffix != '.pkl' or path.resolve(strict=True) != path:
                raise ValueError('Missing or ambiguous registered validation source')
            sources[key] = (path, row['sdc_id'])
    if set(sources) != needed:
        raise ValueError('Converted source mapping does not match the 5,858 registered keys')
    return wanted, sources


def history_only(scene):
    # CL250 input construction. Mask immediately after native pickled-scene deserialization.
    for track in scene['tracks'].values():
        for series in track['state'].values():
            series[21:] = 0
    for signal in scene['dynamic_map_states'].values():
        for key, series in signal['state'].items():
            signal['state'][key] = series[:21]
    ts = scene['metadata']['ts']
    ts[21:] = [0] * max(0, len(ts) - 21)
    scene['metadata'].pop('object_summary', None)


def append_access(path, kind, **values):
    row = {'kind': kind, 'time': datetime.datetime.now().astimezone().isoformat(), 'pid': os.getpid(),
           'file_set': str(CONVERTED / '*/raw_identity.jsonl') + ' referenced converted_file (registered windows only)',
           'purpose': '生成 MTR 評估輸入；反序列化後立即清除未來幀；不寫入評估未來欄位', 'window_manifest_sha256': WINDOW_SHA,
           **values}
    with path.open('a', encoding='utf-8') as log:
        log.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n')
        log.flush()
        os.fsync(log.fileno())


def unique_prediction(dataset, scene, key, sdc):
    outputs = dataset.process(dataset.preprocess(scene))
    if len(outputs) != 1:
        raise ValueError('The bound native MTR eval branch did not produce one ego prediction context')
    sample, = outputs
    if str(sample['scenario_id']) != key or str(sample['center_objects_id']) != str(sdc):
        raise ValueError('Bound scene or center key does not match the registered evaluation context')
    if sample['obj_trajs'].shape[:2] != (32, 21) or sample['map_polylines'].shape[:2] != (768, 20):
        raise ValueError('Unexpected MTR history or map capacity')
    return sample


def build(dataset, target, wanted, sources):
    phase = target / 'INPUT_PROCESS_ACCESS.jsonl'
    order = {}
    logical_bytes, count = 0, 0
    proof = target / 'record_digests.jsonl'
    output = target / '0.h5'
    append_access(phase, 'start', output_scope=str(target), output_future_field_count=0, registered_windows=len(wanted))
    begin = time.monotonic()
    try:
        with h5py.File(output, 'x') as dst, proof.open('x', encoding='utf-8') as catalog, (target / 'native_input_log.txt').open('x') as quiet:
            for key in wanted:
                path, sdc = sources[key]
                before = path.stat()
                with path.open('rb') as stream:
                    scene = pickle.load(stream)
                count += 1
                history_only(scene)
                after = path.stat()
                if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns):
                    raise ValueError('Evaluation conversion source changed during bounded read')
                with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
                    sample = unique_prediction(dataset, scene, key, sdc)
                group = dst.create_group(key)
                fingerprint = hashlib.sha256()
                for field in sorted(FIELDS):
                    data = sample[field]
                    if isinstance(data, str):
                        data = np.bytes_(data)
                    data = np.asarray(data)
                    if data.dtype.hasobject:
                        raise ValueError('Unbound variable-length field in evaluation storage')
                    fingerprint.update(json.dumps([field, data.dtype.str, data.shape, data.nbytes],
                                                  separators=(',', ':')).encode('ascii') + b'\n')
                    fingerprint.update(data.tobytes(order='C'))
                    options = {'compression': 'lzf', 'chunks': data.shape} if data.shape else {}
                    group.create_dataset(field, data=data, **options)
                    logical_bytes += data.nbytes
                catalog.write(json.dumps({'record_key': key, 'sha256': fingerprint.hexdigest()}, sort_keys=True) + '\n')
                order[key] = {'h5_path': str(output)}
                if count % 500 == 0:
                    print('SUPP06_WOMD_EVAL_PROGRESS', count, flush=True)
    finally:
        append_access(phase, 'end', deserialized_scenarios=count, stored_scenarios=len(order), output_future_field_count=0)
    build_seconds = time.monotonic() - begin
    if list(order) != wanted:
        raise ValueError('Written WOMD evaluation keys differ from the registered set')
    with (target / 'file_list.pkl').open('xb') as meta:
        pickle.dump(order, meta, protocol=pickle.HIGHEST_PROTOCOL)
    with h5py.File(output, 'r') as src, proof.open(encoding='utf-8') as expected:
        if set(src) != set(wanted):
            raise ValueError('Evaluation HDF5 key set differs')
        for key, line in zip(wanted, expected, strict=True):
            group = src[key]
            if set(group) != set(FIELDS):
                raise ValueError('Evaluation record has a field outside the approved history/map allow-list')
            if json.loads(line) != {'record_key': key, 'sha256': record(group)}:
                raise ValueError('A stored evaluation history/map record digest differs')
    files = {name: facts(target / name) for name in ('0.h5', 'file_list.pkl', 'record_digests.jsonl', 'INPUT_PROCESS_ACCESS.jsonl')}
    receipt = {'records': len(wanted), 'window_list_sha256': WINDOW_SHA, 'build_seconds': build_seconds,
               'verified_wall_seconds': time.monotonic() - begin, 'fields': sorted(FIELDS), 'files': files,
               'logical_uncompressed_field_bytes': logical_bytes, 'logical_to_lzf_h5_ratio': logical_bytes / files['0.h5']['bytes']}
    put(target / 'eval_build_receipt.json', receipt)
    print('SUPP06_WOMD_EVAL_COMPLETE', json.dumps(receipt, sort_keys=True), flush=True)


def main():
    from mtr_build import stub_and_import
    from omegaconf import OmegaConf
    from supp06_build_train import verified_config, checked

    if (Path.cwd() != ROOT or ROOT.resolve(strict=True) != ROOT or os.getuid() != 1000090
            or os.nice(0) != 19 or os.environ.get('CUDA_VISIBLE_DEVICES') != ''):
        raise ValueError('Wrong runtime, CPU priority or GPU visibility for WOMD evaluation input')
    if subprocess.check_output(['ionice', '-p', str(os.getpid())], text=True).strip() != 'idle':
        raise ValueError('WOMD evaluation builder requires idle-class I/O')
    assert h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF)
    readonly = json.loads((ROOT / 'build_bindings.json').read_bytes())['shared']['unitraj_source_sha256']
    for name, expected in readonly.items():
        checked(SOURCE / name, expected)
    wanted, sources = window_plan(checked)
    config = verified_config(ROOT)
    config['only_train_on_ego'] = True
    _base, dataset_type = stub_and_import(SOURCE)
    dataset = dataset_type.__new__(dataset_type)
    dataset.config, dataset.is_validation, dataset.starting_frame = OmegaConf.create(config), True, 0
    target = ROOT / 'eval_history_map'
    target.mkdir(mode=0o700)
    put(target / 'build_settings.json', config)
    build(dataset, target, wanted, sources)


if __name__ == '__main__':
    main()
SUPP06_WOMD_HISTORY_SOURCE
printf '%s  %s\n' 24ff71a599389fcc0452d0fc3687867c17f2c5ab973620ccc7cba0c624073486 supp06_womd_eval_history_241.py | sha256sum -c -
mkdir -m 700 eval_runtime eval_runtime/tmp eval_runtime/cache
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/eval_runtime/tmp" XDG_CACHE_HOME="$PWD/eval_runtime/cache" MPLCONFIGDIR="$PWD/eval_runtime/cache" XDG_CONFIG_HOME="$PWD/eval_runtime/cache"
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
ulimit -v 16777216
setsid nohup timeout 12h ionice -c3 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp06_womd_eval_history_241.py > eval_runtime/build.log 2>&1 < /dev/null &
printf '%s\n' "$!" > eval_runtime/build.pid
printf 'SUPP06_EVAL_LAUNCH_REQUESTED %s\n' "$!"
date -Ins
SUPP06_FIXTURE_candidate_txt
printf '%s  %s\n' b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a eval_rehearsal_00/candidate.txt | sha256sum -c -
cat > eval_rehearsal_00/rehearsal.py <<'SUPP06_FIXTURE_rehearsal_py'
"""Exercise the released history-only writer with generated arrays on 241."""

import json
import pickle
import sys
import types
from pathlib import Path

import numpy as np


def load_candidate(path):
    source = path.read_bytes().split(b"<<'SUPP06_WOMD_HISTORY_SOURCE'\n", 1)[1]
    source = source.split(b'\nSUPP06_WOMD_HISTORY_SOURCE\n', 1)[0] + b'\n'
    m = types.ModuleType('released_evaluation_candidate_rehearsal')
    exec(compile(source, m.__name__, 'exec'), m.__dict__)
    return m


class GuardedSample(dict):
    def __getitem__(self, key):
        if key.startswith('center_gt_') or 'future' in key:
            raise ValueError('Rehearsal opened a simulated future field')
        return super().__getitem__(key)


class SyntheticDataset:
    def preprocess(self, scene):
        assert not np.any(scene['tracks']['ego']['state']['position'][21:])
        assert np.all(scene['tracks']['ego']['state']['position'][:21] == 1)
        assert len(scene['dynamic_map_states']['light']['state']['signal']) == 21
        assert not any(scene['metadata']['ts'][21:]) and 'object_summary' not in scene['metadata']
        return scene

    def process(self, scene):
        return [GuardedSample(scenario_id='synthetic-window', center_objects_id='ego', center_objects_type='VEHICLE',
                              dataset_name='synthetic', obj_trajs=np.zeros((32, 21, 39), dtype=np.float32),
                              obj_trajs_mask=np.ones((32, 21), dtype=bool), track_index_to_predict=np.int64(0),
                              obj_trajs_pos=np.zeros((32, 21, 3), dtype=np.float32),
                              obj_trajs_last_pos=np.zeros((32, 3), dtype=np.float32),
                              center_objects_world=np.zeros((10,), dtype=np.float32),
                              map_center=np.zeros((3,), dtype=np.float32),
                              map_polylines=np.zeros((768, 20, 9), dtype=np.float32),
                              map_polylines_mask=np.ones((768, 20), dtype=bool),
                              map_polylines_center=np.zeros((768, 3), dtype=np.float32),
                              center_gt_trajs='synthetic forbidden field')]


def main():
    candidate, fixture = map(Path, sys.argv[1:])
    module = load_candidate(candidate)
    module.CONVERTED = fixture / 'synthetic_source'
    module.WINDOW_SHA = 'fixture-only'
    module.CONVERTED.mkdir()
    source = module.CONVERTED / 'synthetic.pkl'
    scene = {'tracks': {'ego': {'state': {'position': np.ones((81, 3))}}},
             'dynamic_map_states': {'light': {'state': {'signal': np.ones(81)}}},
             'metadata': {'ts': list(range(81)), 'object_summary': 'synthetic'}}
    source.write_bytes(pickle.dumps(scene))
    target = fixture / 'writer_output'
    target.mkdir()
    module.build(SyntheticDataset(), target, ['synthetic-window'], {'synthetic-window': (source, 'ego')})
    receipt = json.loads((target / 'eval_build_receipt.json').read_bytes())
    assert receipt['records'] == 1 and len(receipt['fields']) == 14
    module.history_only(scene)
    try:
        module.unique_prediction(SyntheticDataset(), scene, 'synthetic-window', 'different-center')
    except ValueError as exc:
        print('SUPP06_EVAL_SYNTHETIC_EXPECTED_REFUSAL', str(exc))
    else:
        raise ValueError('Synthetic center mismatch escaped the guard')
    print('SUPP06_EVAL_SYNTHETIC_PASS', module.WINDOW_SHA, 'one readback-verified fixture record and one center refusal')


if __name__ == '__main__':
    main()
SUPP06_FIXTURE_rehearsal_py
printf '%s  %s\n' ab31f403cfb53b719d0757789f1ccfbd7f3fb640d2faa6223a0aaad3fb73a8e9 eval_rehearsal_00/rehearsal.py | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH="$PWD"
timeout 65s nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B \
  eval_rehearsal_00/rehearsal.py eval_rehearsal_00/candidate.txt eval_rehearsal_00
date -Ins
