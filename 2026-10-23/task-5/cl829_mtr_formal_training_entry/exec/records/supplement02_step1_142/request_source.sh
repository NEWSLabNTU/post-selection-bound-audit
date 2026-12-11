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
"""Read the source and order metadata added by CL829 Supplement 02."""

import hashlib
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path


def emit(marker, value):
    print(marker, json.dumps(value, sort_keys=True, ensure_ascii=True), flush=True)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def inspect_config(path):
    raw = path.read_bytes()
    cfg = {key: record['value'] for key, record in json.loads(raw)['fields'].items()}
    roots = cfg['train_roots']
    head = {key: cfg.get(key) for key in ('seed', 'run_identity', 'train_shuffle', 'drop_last',
                                         'data_order_seed', 'use_cache', 'unitraj_root')}
    head.update(path=str(path), config_sha256=sha(raw),
                pythonhashseed=cfg.get('required_process_env', {}).get('PYTHONHASHSEED'),
                frozen_h_manifest=cfg.get('frozen_h_manifest'),
                frozen_root_record=cfg.get('frozen_root_record'),
                roots=roots, root_order_sha256=sha(json.dumps(roots, sort_keys=True).encode()))
    emit('FORMAL_ORDER_CONFIG', head)
    return cfg


def step_142():
    base = Path('/tmp3/thsxw_wf/formal_v3_2')
    checked = {}
    for path in sorted((base / 'configs').glob('formal-s2026100[678]-v*.json')):
        if not re.fullmatch(r'formal-s2026100[678]-v\d+\.json', path.name):
            continue
        if not path.is_file() or path.resolve() != path:
            raise ValueError('Noncanonical formal configuration path')
        cfg = inspect_config(path)
        for name in ('frozen_h_manifest', 'frozen_root_record'):
            binding = cfg[name]
            frozen = Path(binding['path'])
            if frozen.parent != base / 'frozen' or frozen.resolve() != frozen:
                raise ValueError('Frozen binding outside Supplement 02 scope')
            if frozen not in checked:
                raw = frozen.read_bytes()
                checked[frozen] = sha(raw), len(raw)
            observed, length = checked[frozen]
            emit('FROZEN_BINDING', {'field': name, 'path': str(frozen), 'expected': binding['sha256'],
                                    'observed': observed, 'bytes': length})
            if observed != binding['sha256']:
                raise ValueError('Formal frozen file digest differs')


def step_241():
    root = Path('/home/thsxw/womd_training/cl213')
    for run_dir in sorted(root.glob('womd-s2026100[678]-v*')):
        if not re.fullmatch(r'womd-s2026100[678]-v\d+', run_dir.name):
            continue
        path = run_dir / 'configs' / (run_dir.name + '.json')
        if path.is_file() and path.resolve() == path:
            inspect_config(path)
        else:
            emit('CONFIG_UNAVAILABLE', {'identity': run_dir.name, 'path': str(path)})


def step_243():
    root = Path('/mnt/disk1/thsxw/cl722_supp04_20261129')
    certificate = root / 'repack_result.json'
    raw = certificate.read_bytes()
    receipt = json.loads(raw)
    files = dict(receipt['files']['lzf768'])
    files['record_digests.jsonl'] = {'sha256': receipt['digest_manifest_sha256']}
    observed = {}
    for name in ('0.h5', 'file_list.pkl', 'record_digests.jsonl'):
        path = root / name if name == 'record_digests.jsonl' else root / 'lzf768' / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f'Missing or noncanonical batch 0001 file: {path}')
        observed[name] = {'path': str(path), 'expected': files[name], 'observed_bytes': path.stat().st_size}
        if name != '0.h5':
            observed[name]['observed_sha256'] = sha(path.read_bytes())
    emit('BATCH_0001_SOURCE', {'certificate': str(certificate), 'certificate_sha256': sha(raw),
                               'records': receipt['records'], 'files': observed})

    reference = Path('/mnt/disk1/thsxw/cl447_wayformer_h5/h5')
    observations = {}
    for number in range(1, 21):
        label = f'train-s02-batch-{number:04d}'
        path = reference / label
        observations[label] = {item: (path / item).is_file() for item in ('0.h5', 'file_list.pkl')}
    emit('WAYFORMER_TRAINING_BATCH_METADATA', {'root': str(reference), 'batches': observations})


if __name__ == '__main__':
    emit('OBSERVED', {'host': os.uname().nodename, 'time': datetime.now().astimezone().isoformat()})
    globals()['step_' + sys.argv[1]]()

CL829_READ_ONLY
