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
