set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
mkdir -m 700 /home/thsxw/cl722_supp04_20261129
cd /home/thsxw/cl722_supp04_20261129
printf '%s' 'ewogImNlbnRlcl9vZmZzZXRfb2ZfbWFwIjogWwogIDMwLjAsCiAgMC4wCiBdLAogImZ1dHVyZV9sZW4iOiA2MCwKICJsaW5lX3R5cGUiOiBbCiAgImxhbmUiLAogICJzdG9wX3NpZ24iLAogICJyb2FkX2VkZ2UiLAogICJyb2FkX2xpbmUiLAogICJjcm9zc3dhbGsiLAogICJzcGVlZF9idW1wIgogXSwKICJsb2FkX2RhdGFfd29ya2VycyI6IDEsCiAibWFudWFsbHlfc3BsaXRfbGFuZSI6IHRydWUsCiAibWFwX3JhbmdlIjogMTAwLAogIm1hc2tlZF9hdHRyaWJ1dGVzIjogWwogICJ6X2F4aXMiLAogICJzaXplIgogXSwKICJtYXhfbnVtX2FnZW50cyI6IDMyLAogIm1heF9udW1fcm9hZHMiOiA3NjgsCiAibWF4X3BvaW50c19wZXJfbGFuZSI6IDIwLAogIm1ldGhvZCI6IHsKICAibW9kZWxfbmFtZSI6ICJNVFIiCiB9LAogIm51bV9wb2ludHNfZWFjaF9wb2x5bGluZSI6IDIwLAogIm9iamVjdF90eXBlIjogWwogICJWRUhJQ0xFIgogXSwKICJvbmx5X3RyYWluX29uX2VnbyI6IGZhbHNlLAogIm92ZXJ3cml0ZV9jYWNoZSI6IGZhbHNlLAogInBhc3RfbGVuIjogMjEsCiAicG9pbnRfc2FtcGxlZF9pbnRlcnZhbCI6IDEsCiAicmVtb3ZlX291dGxpZXJzIjogZmFsc2UsCiAic3RhcnRpbmdfZnJhbWUiOiAwLAogInN0b3JlX2RhdGFfaW5fbWVtb3J5IjogZmFsc2UsCiAidHJhamVjdG9yeV9zYW1wbGVfaW50ZXJ2YWwiOiAxLAogInVzZV9jYWNoZSI6IGZhbHNlLAogInZlY3Rvcl9icmVha19kaXN0X3RocmVzaCI6IDEuMAp9Cg==' | base64 -d > mtr_read_config.json
cat > supp04_womd_shard_241.py <<'CL722_BUILD'
"""Run the native CL680 MTR input-producing method on one existing training shard."""

import contextlib
import hashlib
import json
import os
import pickle
import shutil
import sys
import time
import types
from pathlib import Path


ROOT = Path('/home/thsxw/cl722_supp04_20261129')
TRAJECTORY_ROOT = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008')
IDENTITY = Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')
IDENTITY_SHA = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
CODE = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
SOURCES = {'unitraj/datasets/base_dataset.py': 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
           'unitraj/datasets/MTR_dataset.py': '4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c'}
CFG_SHA = 'c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b'


def checked(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'Unexpected SHA-256 for {path}')
    return raw


def main():
    if Path.cwd() != ROOT or shutil.disk_usage(ROOT).free < 3 * 3231078608:
        raise ValueError('Wrong task domain or less than three historical shard products free')
    for name, digest in SOURCES.items():
        checked(CODE / name, digest)
    cfg = json.loads(checked(ROOT / 'mtr_read_config.json', CFG_SHA))
    sys.path.insert(0, str(CODE))
    for name in ('unitraj', 'unitraj.datasets'):
        mod = types.ModuleType(name)
        mod.__path__ = [str(CODE / name.replace('.', '/'))]
        mod.__package__ = name
        sys.modules[name] = mod
    from omegaconf import OmegaConf
    from unitraj.datasets import base_dataset as base
    from unitraj.datasets.MTR_dataset import MTRDataset

    raw = checked(IDENTITY, IDENTITY_SHA)
    cache_keys = {row['record_key'] for line in raw.splitlines() if (row := json.loads(line))['root_id'] == 'training-00008'}
    if len(cache_keys) != 4722:
        raise ValueError('Shard identity manifest keys differ')
    meta = json.loads((TRAJECTORY_ROOT / 'conversion_stats.json').read_bytes())
    mapping = pickle.loads((TRAJECTORY_ROOT / 'dataset_mapping.pkl').read_bytes())
    names = list(pickle.loads((TRAJECTORY_ROOT / 'dataset_summary.pkl').read_bytes()))
    if meta['failures'] or meta['stop'] or meta['converted'] != 472 or set(names) != set(mapping) or len(names) != 472:
        raise ValueError('Selected converted shard provenance differs')
    seen = set()
    native = base.read_scenario

    def bounded(data_path, source_mapping, name):
        if name not in mapping or name in seen or data_path != str(TRAJECTORY_ROOT):
            raise ValueError('Native build requested an unbound or repeated scene')
        target = (TRAJECTORY_ROOT / source_mapping[name] / name).resolve(strict=True)
        if TRAJECTORY_ROOT not in target.parents or target.suffix != '.pkl':
            raise ValueError('Native build scene escapes the training shard')
        record = native(data_path, source_mapping, name)
        if 'tracks_to_predict' in record['metadata']:
            raise ValueError('The existing CL211 conversion branch differs')
        seen.add(name)
        return record

    out = ROOT / 'womd_shard_00008'
    out.mkdir(mode=0o700)
    work = ROOT / 'womd_build_work'
    work.mkdir(mode=0o700)
    (work / 'tmp').mkdir(mode=0o700)
    with (work / 'tmp/0.pkl').open('xb') as stream:
        pickle.dump((str(TRAJECTORY_ROOT), mapping, names, 'womd_training_00008'), stream)
    data = MTRDataset.__new__(MTRDataset)
    data.config, data.is_validation, data.starting_frame = OmegaConf.create(cfg), False, 0
    data.cache_path, data.data_loaded_memory, data.file_cache = str(out), [], {}
    os.chdir(work)
    base.read_scenario = bounded
    print('SUPP04_WOMD_BUILD_BEGIN', len(names), len(cache_keys), flush=True)
    begin = time.monotonic()
    try:
        with open(os.devnull, 'w') as sink, contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
            produced = data.process_data_chunk(0)
    finally:
        base.read_scenario = native
        os.chdir(ROOT)
    if len(seen) != len(names) or not produced:
        raise ValueError('Native MTR build did not visit the whole named shard')
    with (out / 'file_list.pkl').open('xb') as stream:
        pickle.dump(produced, stream, protocol=pickle.HIGHEST_PROTOCOL)
    result = {'training_shard': '00008', 'scenes_visited': len(seen), 'identity_records': len(cache_keys),
              'mtr_records': len(produced), 'native_seconds': time.monotonic() - begin,
              'h5_bytes': (out / '0.h5').stat().st_size, 'file_list_bytes': (out / 'file_list.pkl').stat().st_size,
              'unitraj_base_sha256': SOURCES['unitraj/datasets/base_dataset.py']}
    with (out / 'build_result.json').open('x', encoding='utf-8') as stream:
        json.dump(result, stream, sort_keys=True, indent=2)
    print('SUPP04_WOMD_BUILD_RESULT', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
CL722_BUILD
printf '%s  %s\n' 41450d3f662fdb12cc4dbcbf9945da53f6f9c4697e05eb1b7ae5dddb62b78c16 supp04_womd_shard_241.py | sha256sum -c -
mkdir -m 700 tmp cache
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
timeout 1800s nice -n 15 ionice -c 2 -n 7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp04_womd_shard_241.py
date -Ins
