set -euo pipefail
date -Ins
nvidia-smi --query-gpu=index,uuid,name,compute_cap,memory.total,memory.used,pci.bus_id --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader,nounits
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -I -S -B - <<'PY'
import json, os, re, shutil
from pathlib import Path

old = Path('/home/thsxw/cl722_supp04_20261129')
new = Path('/home/thsxw/cl870_mtr_5090_short')
products = Path('/home/thsxw/cl722_supp06_20261129/products')
print('TASK_TARGET', json.dumps({'path': str(new), 'present': os.path.lexists(new),
                                'free_bytes': shutil.disk_usage(new.parent).free}))
for rel in ('src/setup.py', 'src/unitraj/configs/config.yaml', 'src/unitraj/configs/method/MTR.yaml',
            'mtr_read_config.json', 'sample1024/0.h5', 'sample1024/file_list.pkl',
            'trial_data.py', 'trial_stats.py', 'trial_import_route_r4.py', 'trial_train_r5.py'):
    path = old / rel
    print('REFERENCE', json.dumps({'rel': rel, 'bytes': path.stat().st_size if path.is_file() else None}))
for p in ['/usr/local/cuda-12.8/bin/nvcc',
          '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python']:
    print('TOOL', json.dumps({'path': p, 'executable': os.access(p, os.X_OK)}))
print('PRODUCT_ROOT', str(products), products.is_dir(), products.resolve() == products)
count = 0
if products.is_dir() and products.resolve() == products:
    for shard in sorted(products.iterdir()):
        if not re.fullmatch(r'[0-9]{5}', shard.name):
            continue
        required = [shard/'complete.json', shard/'lzf/0.h5', shard/'lzf/file_list.pkl']
        if not all(p.is_file() and p.resolve(strict=True) == p for p in required):
            continue
        receipt = json.loads(required[0].read_text())
        if receipt['label'] != shard.name:
            raise ValueError('WOMD product identity differs')
        sizes = [p.stat().st_size for p in required[1:]]
        print('TRAIN_SHARD', json.dumps({'label': shard.name, 'rows': receipt['pack']['records'], 'sizes': sizes}))
        count += 1
print('TRAIN_SHARDS', count)
print('MEMINFO', ' '.join(line.strip() for line in Path('/proc/meminfo').read_text().splitlines()
                          if line.startswith(('MemTotal:', 'MemAvailable:', 'MemFree:'))))
print('SHM_FREE', shutil.disk_usage('/dev/shm').free)
print('DISK_ROOT_DEVICE', os.major(old.stat().st_dev), os.minor(old.stat().st_dev))
PY
