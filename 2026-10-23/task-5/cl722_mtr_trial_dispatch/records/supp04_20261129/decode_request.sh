set -euo pipefail
set -C
umask 077
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_mtr_trial_20261128
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
cat > supp04_decode_142.py <<'SUPP04_STAGE_SUPP04_DECODE_142'
"""Measure 1024 LZF rows with the deployed MTR reader and eight CPU workers."""

import json
import os
import sys
import time
from pathlib import Path

from trial_guard import TASK, active_wayformer, file_sha, resource_free
from trial_import_route_r4 import install_route_packages


def cpu_seconds(pid):
    fields = (Path('/proc') / str(pid) / 'stat').read_text().rpartition(') ')[2].split()
    clock_hz = os.sysconf('SC_CLK_TCK')
    return (int(fields[11]) + int(fields[12])) / clock_hz


def main():
    if Path.cwd() != TASK or os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('The decode requires the 142 task root and CUDA hidden')
    formal = active_wayformer()
    if formal['pid'] != 1040823:
        raise ValueError('Formal Wayformer identity differs')
    root = TASK / 'sample1024'
    info = json.loads(sys.argv[1])
    for name in ('0.h5', 'file_list.pkl'):
        path = root / name
        if path.resolve(strict=True) != path or path.stat().st_size != info[name]['bytes'] or file_sha(path) != info[name]['sha256']:
            raise ValueError('Transferred subset identity differs')
    resources = resource_free()
    if 2 * (64 * 1957464 * 8 * 2) > resources['shm_free_bytes']:
        raise ValueError('Eight-worker shared-memory bound is insufficient')
    install_route_packages(TASK / 'src')
    import torch
    from torch.utils.data import DataLoader
    from trial_data import ExistingTrainingCache

    if torch.cuda.is_available():
        raise ValueError('GPU visibility changed')
    dataset = ExistingTrainingCache(root, info['file_list.pkl']['sha256'], '0.h5', 768)
    if len(dataset) != 1024:
        raise ValueError('Subset must have 1024 manifest rows')
    torch.set_num_threads(1)
    data = DataLoader(dataset, batch_size=64, num_workers=8, prefetch_factor=2, shuffle=False, drop_last=False,
                      persistent_workers=True, collate_fn=dataset.collate_fn)
    start = time.perf_counter()
    it = iter(data)
    pids = [worker.pid for worker in it._workers]
    count = 0
    for batch in it:
        if active_wayformer() != formal:
            raise ValueError('Formal Wayformer identity changed during decode')
        count += int(batch['input_dict']['map_polylines'].shape[0])
        del batch
    elapsed = time.perf_counter() - start
    cpu = {str(pid): cpu_seconds(pid) for pid in pids}
    if count != len(dataset):
        raise ValueError('Not all bound rows were consumed')
    result = {'rows': count, 'workers': len(pids), 'batch': 64, 'prefetch': 2, 'elapsed_s': elapsed,
              'samples_s': count / elapsed, 'wall_ms_sample': elapsed / count * 1000, 'worker_cpu_seconds': cpu,
              'resources': resources, 'wayformer': formal}
    print('SUPP04_DECODE_RESULT', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
SUPP04_STAGE_SUPP04_DECODE_142
printf '%s  %s\n' e2e5ec137783c16b7c67b8b998f3e03c02ad4d1f053b15e87b536d1233cc7f89 supp04_decode_142.py | sha256sum -c -
timeout -k 10s 250s nice -n 15 ionice -c 2 -n 7 /home/thsxw/cl464/venv310/bin/python -B supp04_decode_142.py '{"0.h5":{"bytes":426300738,"sha256":"bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8"},"file_list.pkl":{"bytes":706866,"sha256":"f3ef008b1b0f48c9badf42ed1460cff2c93f42f66d71671c37541fc84f840756"}}'
date -Ins
