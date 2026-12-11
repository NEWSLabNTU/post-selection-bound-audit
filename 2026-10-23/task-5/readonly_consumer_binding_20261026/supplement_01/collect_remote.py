"""Approved exact ten-file, standard-library-only readback; supplied on stdin."""
import base64
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import time

ROOT = Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages')
NAMES = (
    'lightning_fabric/plugins/__init__.py',
    'lightning_fabric/plugins/precision/precision.py',
    'pytorch_lightning/trainer/connectors/data_connector.py',
    'pytorch_lightning/trainer/connectors/accelerator_connector.py',
    'pytorch_lightning/utilities/__init__.py',
    'lightning_fabric/utilities/__init__.py',
    'lightning_utilities/core/apply_func.py',
    'torch/utils/data/dataloader.py',
    'torch/utils/data/_utils/fetch.py',
    'torch/utils/data/_utils/collate.py',
)
LIMIT = 2 * 1024**2

def expire(signum, frame):
    raise TimeoutError('read-only supplement deadline')

def stat_record(path):
    st = path.stat()
    return {key: getattr(st, key) for key in
            ('st_dev', 'st_ino', 'st_mode', 'st_nlink', 'st_size', 'st_mtime_ns', 'st_ctime_ns')}

def main():
    signal.signal(signal.SIGALRM, expire)
    signal.alarm(55)
    result = {'schema': 'exact-source-supplement-v1', 'started_ns': time.time_ns(),
              'status': 'STOPPED', 'root': str(ROOT), 'files': [], 'missing': [],
              'total_source_bytes': 0, 'scientific_packages_imported': False,
              'server_business_files_written': False}
    code = 1
    try:
        gpu = subprocess.run(['nvidia-smi'], capture_output=True, timeout=5)
        result['nvidia_smi'] = {'argv': ['nvidia-smi'], 'exit_code': gpu.returncode,
                               'stdout': gpu.stdout.decode(), 'stderr': gpu.stderr.decode()}
        if gpu.returncode:
            raise RuntimeError('initial nvidia-smi failed')
        for name in NAMES:
            path = ROOT / name
            try:
                before = stat_record(path)
            except FileNotFoundError:
                result['missing'].append({'relative_path': name, 'path': str(path), 'reason': 'NOT_FOUND'})
                continue
            if result['total_source_bytes'] + before['st_size'] > LIMIT:
                raise ValueError('exact source byte budget exceeds 2 MiB at ' + str(path))
            with path.open('rb') as source:
                raw = source.read(LIMIT - result['total_source_bytes'] + 1)
            after = stat_record(path)
            row = {'relative_path': name, 'path': str(path), 'real_path': os.path.realpath(path),
                   'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
                   'before': before, 'after': after, 'stable': before == after,
                   'data_b64': base64.b64encode(raw).decode('ascii')}
            result['files'].append(row)
            result['total_source_bytes'] += len(raw)
            if len(raw) != before['st_size'] or before != after or result['total_source_bytes'] > LIMIT:
                raise RuntimeError('source changed or bound violated: ' + str(path))
        result['status'] = 'COMPLETE_WITH_MISSING' if result['missing'] else 'COMPLETE'
        code = 0
    except BaseException as exc:
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['finished_ns'] = time.time_ns()
        signal.alarm(0)
        print(json.dumps(result, ensure_ascii=True, separators=(',', ':')), flush=True)
    return code

raise SystemExit(main())
