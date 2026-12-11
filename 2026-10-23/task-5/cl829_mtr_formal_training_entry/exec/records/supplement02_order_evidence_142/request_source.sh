nvidia_smi_output=$(nvidia-smi 2>&1)
nvidia_smi_rc=$?
printf '%s
' "$nvidia_smi_output"
printf 'FIRST_NVIDIA_SMI_EXIT observed=%s
' "$nvidia_smi_rc"
if [ "$nvidia_smi_rc" -ne 0 ]; then
    if [ "$nvidia_smi_rc" -ne 14 ] ||
       [ "$(printf '%s
' "$nvidia_smi_output" | awk '/^(WARNING|ERROR|Failed)/ { print }')" != 'WARNING: infoROM is corrupted at gpu 0000:01:00.0' ]; then
        exit "$nvidia_smi_rc"
    fi
fi
python3 -I -S -B - 142 <<'CL829_READ_ONLY'
"""Read only source, order inputs, or configuration path metadata."""

import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def emit(marker, value):
    print(marker, json.dumps(value, sort_keys=True), flush=True)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def path_status(path):
    try:
        metadata = path.stat()
    except OSError as error:
        return {'path': str(path), 'errno': error.errno, 'exists': False}
    return {'path': str(path), 'exists': True, 'mode': oct(metadata.st_mode),
            'canonical': path.resolve() == path}


def order_142():
    base = Path('/tmp3/thsxw_wf/formal_v3_2/configs')
    configs = []
    for run in ('formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261008-v1'):
        path = base / (run + '.json')
        configs.append({key: field['value'] for key, field in
                        json.loads(path.read_bytes())['fields'].items()})
    first = configs[0]
    for relative in ('unitraj/datasets/base_dataset.py', 'unitraj/datasets/wayformer_dataset.py',
                     'unitraj/models/wayformer/wayformer.py', 'unitraj/models/wayformer/wayformer_utils.py'):
        path = Path(first['unitraj_root']) / relative
        raw = path.read_bytes()
        actual = sha(raw)
        expected = [cfg['bound_source_sha256'][relative] for cfg in configs]
        matches = [{'line': n, 'text': line} for n, line in enumerate(raw.decode().splitlines(), 1)
                   if re.search(r'(self\.get_data_list\(|^ *def get_data_list\(|\bnp\.random\.|np\.random|class WayformerDataset|class Wayformer\()', line)]
        emit('BOUND_ORDER_SOURCE', {'path': str(path), 'observed_sha256': actual,
                                    'expected_sha256': expected, 'matched_lines': matches})
        if any(expected_sha != actual for expected_sha in expected):
            raise ValueError('Formal source binding differs')

    roots = [cfg['train_roots'][0] for cfg in configs]
    if any(root != roots[0] for root in roots):
        raise ValueError('The first root differs across formal seeds')
    manifest = Path(roots[0]['h5_dir']) / 'file_list.pkl'
    if not manifest.is_file() or not manifest.parent.is_relative_to('/tmp3/thsxw_wf/repack/lzf'):
        raise ValueError('First root manifest is outside the authorized training inputs')
    # Match the source's shuffle of a list of dictionary items; do not open the H5.
    calculation = '''
import hashlib, json, pickle, sys
import numpy as np
with open(sys.argv[1], 'rb') as handle:
    payload = handle.read()
source_hash = hashlib.sha256(payload).hexdigest()
for order_seed in map(int, sys.argv[2:]):
    listing = list(pickle.loads(payload).items())
    np.random.seed(order_seed)
    np.random.shuffle(listing)
    ordered_keys = [key for key, _ in listing]
    print('ORDER_REPLAY', json.dumps({'data_order_seed': order_seed, 'records': len(ordered_keys),
          'first_record_key': ordered_keys[0], 'source_file_list_sha256': source_hash,
          'numpy': np.__version__, 'order_sha256': hashlib.sha256(json.dumps(ordered_keys).encode()).hexdigest()}, sort_keys=True))
'''
    subprocess.run([first['interpreter_path'], '-I', '-B', '-c', calculation, str(manifest),
                    *(str(cfg['data_order_seed']) for cfg in configs)], check=True,
                   env={**os.environ, 'CUDA_VISIBLE_DEVICES': '', 'OPENBLAS_NUM_THREADS': '1'})


def paths_241():
    parent = Path('/home/thsxw/womd_training/cl213')
    paths = [parent]
    for seed in (20261006, 20261007, 20261008):
        identity = f'womd-s{seed}-v1'
        config = parent / identity / 'configs' / (identity + '.json')
        paths.extend((config.parent, config))
    for path in paths:
        emit('FORMAL_CONFIG_PATH', path_status(path))


def paths_243():
    root = Path('/mnt/disk1/thsxw/cl447_wayformer_h5/h5')
    names = ['train-s02-batch-0001-wayformer-full-a2'] + [
        f'train-s02-batch-{number:04d}-wayformer-full' for number in range(2, 21)]
    files = {name: {leaf: (root / name / leaf).is_file() for leaf in ('0.h5', 'file_list.pkl')}
             for name in names}
    emit('WAYFORMER_REFERENCE_FILES', {'root': str(root), 'expected_batches': 20,
                                      'observed_batches': sum(all(fields.values()) for fields in files.values()),
                                      'files': files})


if __name__ == '__main__':
    emit('OBSERVED', {'host': os.uname().nodename, 'time': datetime.now().astimezone().isoformat()})
    {'142': order_142, '241': paths_241, '243': paths_243}[sys.argv[1]]()

CL829_READ_ONLY
