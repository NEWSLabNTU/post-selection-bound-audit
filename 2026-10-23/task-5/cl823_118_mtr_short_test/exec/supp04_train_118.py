"""Bound native MTR timing on the free 118 RTX 4090 and the verified 1024-row subset."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from trial_import_route_r4 import install_route_packages


ROOT = Path('/home/thsxw/cl820/cl823')
CARD = os.environ['CL823_GPU_UUID']


def file_sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda: stream.read(4 * 2**20), b''):
            digest.update(data)
    return digest.hexdigest()


def smi(*args):
    result = subprocess.run(['nvidia-smi', *args], capture_output=True, text=True, check=True, timeout=10)
    if result.stderr:
        raise ValueError('Unexpected nvidia-smi diagnostic')
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def gpu_state():
    rows = smi('--query-gpu=index,uuid,name,compute_cap,memory.total,memory.used,pci.bus_id', '--format=csv,noheader,nounits')
    target = next((tuple(x.strip() for x in row.split(',')) for row in rows
                   if row.split(',')[1].strip() == CARD), None)
    expected = (os.environ['CL823_GPU_INDEX'], CARD, 'NVIDIA GeForce RTX 4090', '8.9',
                os.environ['CL823_GPU_TOTAL_MIB'])
    if target is None or target[:5] != expected or target[6] != os.environ['CL823_GPU_BUS']:
        raise ValueError(f'118 RTX 4090 identity differs: observed={target!r} expected={expected!r}')
    apps = [tuple(x.strip() for x in row.split(',')) for row in smi('--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader')]
    if any(uuid == CARD for uuid, _ in apps):
        raise ValueError('118 target GPU currently has one or more compute applications')
    return {'target': target, 'non_target_apps': sorted(apps)}


class Cycle:
    def __init__(self, source, count):
        self.source = source
        self.count = count
        self.collate_fn = source.collate_fn

    def __len__(self):
        return self.count

    def __getitem__(self, index):
        return self.source[index % len(self.source)]

    def close_files(self):
        self.source.close_files()


def main():
    if Path.cwd() != ROOT or os.environ.get('PYTORCH_CUDA_ALLOC_CONF') != 'expandable_segments:True':
        raise ValueError('118 task or allocator binding differs')
    mode, encoded = sys.argv[1:]
    batch, cap = {'768': (64, 768), '256': (128, 256)}[mode]
    named = json.loads(encoded)
    data_root = Path('/home/thsxw/labdrive_home/cl820_sample1024')
    for name, fact in named.items():
        p = data_root / name
        if p.resolve(strict=True) != p or p.stat().st_size != fact['bytes'] or file_sha(p) != fact['sha256']:
            raise ValueError('Subset identity differs')
    shm = shutil.disk_usage('/dev/shm').free
    with open('/proc/meminfo') as f:
        ram = next(int(line.split()[1]) * 1024 for line in f if line.startswith('MemAvailable:'))
    row = 1957464 if cap == 768 else 753240
    bound = batch * row * 8 * 2
    host = bound + 8 * batch * (1957464 + row) + 2 * batch * row
    if 2 * bound > shm or 2 * host > ram:
        raise ValueError('Eight-worker shared/host memory bound refused')
    before = gpu_state()
    print('CL823_GPU_BEFORE', json.dumps(before, sort_keys=True), flush=True)
    os.environ['CUDA_VISIBLE_DEVICES'] = CARD
    os.environ['CUDA_DEVICE_ORDER'] = 'PCI_BUS_ID'
    source = ROOT / 'src'
    install_route_packages(source)
    from omegaconf import OmegaConf
    import pytorch_lightning as pl
    import torch
    from unitraj.models.mtr.MTR import MotionTransformer
    from trial_data import ExistingTrainingCache
    from trial_train_r5 import train

    if torch.cuda.device_count() != 1:
        raise ValueError('Only the guarded GPU may be visible')
    base, method = (source / 'unitraj/configs' / p for p in ('config.yaml', 'method/MTR.yaml'))
    if file_sha(base) != 'd26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b' or file_sha(method) != '19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74':
        raise ValueError('MTR configuration layer differs')
    cfg = OmegaConf.to_container(OmegaConf.merge(OmegaConf.load(base), OmegaConf.load(method)), resolve=True)
    saved = ROOT / 'mtr_read_config.json'
    if file_sha(saved) != 'c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b':
        raise ValueError('MTR read config differs')
    settings = json.loads(saved.read_bytes())
    for key in ('past_len', 'future_len', 'max_num_agents', 'max_num_roads', 'object_type', 'center_offset_of_map'):
        cfg[key] = settings[key]
    intention = (source / 'unitraj' / cfg['MOTION_DECODER']['INTENTION_POINTS_FILE']).resolve(strict=True)
    if source not in intention.parents:
        raise ValueError('Native MTR anchor escaped the bound source copy')
    cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'] = str(intention)
    seed = int(cfg['seed'])
    pl.seed_everything(seed, workers=False)
    torch.set_float32_matmul_precision(cfg.get('float32_matmul_precision', 'medium'))
    real_input = ExistingTrainingCache(data_root, named['file_list.pkl']['sha256'], '0.h5', 768,
                                       slice_to=256 if cap == 256 else None)
    if len(real_input) != 1024:
        raise ValueError('Subset count differs')
    output = ROOT / f'train_{mode}'
    output.mkdir(mode=0o700)
    total = torch.cuda.get_device_properties(0).total_memory
    result = train(MotionTransformer(cfg), Cycle(real_input, 24 * batch), str(output), batch, cap, 8, 24, 4,
                   cfg['grad_clip_norm'], seed)
    result.update(gpu_total_bytes=total, before=before, workload='cyclic 1024-row manifest order',
                  shared_bound_bytes=bound, host_bound_bytes=host)
    with (output / 'trial_result.json').open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
    print('CL823_TRAIN_RESULT', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
