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
