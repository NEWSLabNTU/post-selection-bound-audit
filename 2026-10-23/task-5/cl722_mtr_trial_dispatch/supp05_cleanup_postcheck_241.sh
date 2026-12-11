set -euo pipefail
nvidia-smi -L
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import stat
from pathlib import Path


def emit(marker, value):
    print(marker, json.dumps(value, sort_keys=True), flush=True)


home = Path('/home/thsxw/cl722_supp04_20261129')
toshiba = Path('/mnt/toshiba/allen0814/cl722_supp04_20261129')
name = 'direct_io_random16g.bin'
for path in (toshiba, home / name):
    try:
        path.lstat()
    except FileNotFoundError:
        emit('SUPP05_POSTCHECK_ABSENT', str(path))
    else:
        raise ValueError(f'Unexpected path after cleanup: {path}')

folder = home.lstat()
if not stat.S_ISDIR(folder.st_mode) or folder.st_uid != 1000090 or home.resolve(strict=True) != home:
    raise ValueError('Preserved task directory identity differs')
entries = sorted(p.name for p in home.iterdir())
emit('SUPP05_POSTCHECK_HOME', {'path': str(home), 'device': folder.st_dev, 'inode': folder.st_ino, 'entries': entries})

paths = ('sample1024/0.h5', 'sample1024/file_list.pkl', 'src/unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so',
         'src/unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so',
         'trial_data.py', 'trial_train_r5.py', 'supp04_train_241.py', 'supp04_gpu_guard_241.py')
facts = {}
for relative in paths:
    path = home / relative
    item = path.lstat()
    if not stat.S_ISREG(item.st_mode) or item.st_uid != 1000090 or path.resolve(strict=True) != path:
        raise ValueError(f'Preserved staging artifact identity differs: {relative}')
    facts[relative] = ((item.st_dev, item.st_ino), item.st_size, item.st_mtime_ns)
emit('SUPP05_POSTCHECK_PRESERVED', facts)

for mount in ('/mnt/toshiba', '/home'):
    disk = os.statvfs(mount)
    emit('SUPP05_POSTCHECK_FREE', {'mount': mount, 'available_bytes': disk.f_bavail * disk.f_frsize})
print('SUPP05_POSTCHECK_COMPLETE', flush=True)
PY
date -Ins
