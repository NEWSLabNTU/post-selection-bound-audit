nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server243
test "$(id -u)" = 1000090
exec /usr/bin/timeout 150s env CUDA_VISIBLE_DEVICES= /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
from pathlib import Path
import hashlib
import json
import os
import sys

import numpy as np

base = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
select = Path('/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01')
job = base / 'code/task_CL107_formal_v3/job_payload.json'
writer = base / 'code/task_CL75_h5_serial_v4/base_dataset_provenance.py'
config = base / 'code/task_D_batch6_recovery_v0_5/inputs/by_sha/c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103/autobot_read_config.json'
native = base / 'isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'


def emit(label, value):
    print(label, json.dumps(value, sort_keys=True), flush=True)


def pin_file(path, expected):
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f'noncanonical source: {path}')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(data)
    observed = digest.hexdigest()
    emit('NATIVE_PIN', dict(path=str(path), observed_sha256=observed, expected_sha256=expected))
    if observed != expected:
        raise ValueError(f'source SHA differs: {path}')


pin_file(job, '384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363')
pin_file(writer, '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6')
pin_file(config, 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103')
pin_file(native / 'unitraj/datasets/base_dataset.py', 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3')
pin_file(native / 'unitraj/datasets/autobot_dataset.py', '620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41')
pin_file(select / '3242_stdout.txt', '3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466')
registered = (select / '3242_stdout.txt').read_text().splitlines()
wanted = {json.loads(line.split(' ', 1)[1])['root_id'] for line in registered if line.startswith('TRAIN_ROOT_DONE ')}
roots = json.loads(job.read_bytes())['roots']
if isinstance(roots, dict):
    roots = list(roots.values())
bound = {r['root_id']: r for r in roots if r['root_id'] in wanted}
if not wanted or set(bound) != wanted:
    raise ValueError('bound historical training root set differs')
for root_id, meta in sorted(bound.items()):
    original = base / 'data/h5' / root_id / 'provenance.jsonl'
    expected = meta['provenance_sha256']
    pin_file(original, expected)
    h5 = Path(meta['h5_dir']) / '0.h5'
    if h5.parent != base / 'data/h5_trainorder' / root_id or h5.resolve(strict=True) != h5:
        raise ValueError('wrong training H5 path')
    with original.open() as source:
        first = json.loads(next(source))
    required = {'group_name', 'scenario_id', 'center_objects_id', 'slot_object_ids', 'n_valid_slots'}
    if not required <= set(first):
        raise ValueError('training provenance is missing CL131 fields')
    emit('CACHE_SOURCE', dict(root_id=root_id, provenance=str(original), provenance_sha256=expected,
          h5_path=str(h5), h5_bytes=h5.stat().st_size, expected_h5_sha256=meta['artifact_sha256'],
          sample_key_pattern=meta['key_pattern'], provenance_required_fields=sorted(required)))
output = Path('/home/thsxw')
cache = output / 'cl799_train_cache_20261130_01'
space = os.statvfs(output)
emit('CACHE_SITE', dict(cache=str(cache), available_bytes=space.f_bavail * space.f_frsize,
     exists=os.path.lexists(cache), writable=os.access(output, os.W_OK), device=output.stat().st_dev,
     training_device=(base / 'data/h5_trainorder').stat().st_dev, python=sys.version.split()[0], numpy=np.__version__))
print('CACHE_NATIVE_AUTHORITY_COMPLETE', flush=True)
PY
