set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp06_20261129/eval_history_map
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
timeout -k 15s 900s nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import base64
import hashlib
import json
import re
import time
from collections import Counter
from pathlib import Path

import h5py


def file_facts(p):
    value = hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda: f.read(8 * 2**20), b''):
            value.update(block)
    return {'bytes': p.stat().st_size, 'sha256': value.hexdigest()}


def read_json(path):
    return json.loads(Path(path).read_bytes())


def emit(kind, data):
    print(kind, json.dumps(data, sort_keys=True), flush=True)


root = Path('/home/thsxw/cl722_supp06_20261129/eval_history_map')
assert Path.cwd() == root and root.resolve(strict=True) == root
receipt_path = root / 'eval_build_receipt.json'
receipt = read_json(receipt_path)
settings = read_json('build_settings.json')
expected_cfg = {'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1, 'max_num_agents': 32,
                'max_num_roads': 768, 'starting_frame': 0, 'only_train_on_ego': True}
assert all(settings[key] == value for key, value in expected_cfg.items())
assert settings['method']['model_name'] == 'MTR'
window_sha = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
windows = Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl').read_bytes()
assert hashlib.sha256(windows).hexdigest() == window_sha == receipt['window_list_sha256']
ids = [json.loads(line)['window_id'] for line in windows.splitlines()]
assert len(ids) == len(set(ids)) == receipt['records'] == 5858
fields = {'scenario_id', 'obj_trajs', 'obj_trajs_mask', 'track_index_to_predict', 'obj_trajs_pos',
          'obj_trajs_last_pos', 'center_objects_world', 'center_objects_id', 'center_objects_type', 'map_center',
          'map_polylines', 'map_polylines_mask', 'map_polylines_center', 'dataset_name'}
assert set(receipt['fields']) == fields
began = time.monotonic()
assert set(receipt['files']) == {'0.h5', 'file_list.pkl', 'record_digests.jsonl', 'INPUT_PROCESS_ACCESS.jsonl'}
access_raw = Path('INPUT_PROCESS_ACCESS.jsonl').read_bytes()
start, end = (json.loads(line) for line in access_raw.splitlines())
assert (start['kind'], end['kind']) == ('start', 'end')
assert start['pid'] == end['pid'] and start['time'] < end['time']
assert start['registered_windows'] == end['deserialized_scenarios'] == end['stored_scenarios'] == 5858
assert start['output_future_field_count'] == end['output_future_field_count'] == 0
assert start['window_manifest_sha256'] == end['window_manifest_sha256'] == window_sha
emit('SUPP06_EVAL_POSTCHECK_ACCESS', {'seconds': time.monotonic() - began})
for name, expected in receipt['files'].items():
    observed = file_facts(root / name)
    assert observed == expected
    emit('SUPP06_EVAL_POSTCHECK_HASH', {'file': name, 'seconds': time.monotonic() - began})
shapes = {k: Counter() for k in fields}
with h5py.File('0.h5', 'r') as storage:
    assert set(storage) == set(ids)
    for index, key in enumerate(ids, 1):
        group = storage[key]
        if set(group) != fields:
            raise ValueError('Evaluation record includes a field outside the released schema')
        for name in fields:
            ds = group[name]
            if ds.shape and (ds.compression != 'lzf' or ds.chunks != ds.shape):
                raise ValueError('A recorded history/map array differs from the LZF layout')
            shapes[name][f'{ds.dtype.str}:{ds.shape}'] += 1
        assert group['obj_trajs'].shape[:2] == (32, 21) and group['map_polylines'].shape[:2] == (768, 20)
        if index % 1000 == 0 or index == len(ids):
            emit('SUPP06_EVAL_POSTCHECK_GROUPS', {'groups': index, 'seconds': time.monotonic() - began})
digests = [json.loads(line) for line in Path('record_digests.jsonl').read_bytes().splitlines()]
assert [row['record_key'] for row in digests] == ids
assert all(re.fullmatch(r'[0-9a-f]{64}', row['sha256']) for row in digests)
emit('SUPP06_EVAL_POSTCHECK_RECEIPT', {'receipt': receipt, 'root': str(root), 'receipt_sha256': file_facts(receipt_path)['sha256'],
      'settings': expected_cfg, 'shape_and_dtype_counts': shapes, 'future_fields_stored': 0, 'group_keys': len(ids), 'record_proofs': len(digests)})
emit('SUPP06_EVAL_ACCESS_RAW_B64', base64.b64encode(access_raw).decode('ascii'))
PY
date -Ins
