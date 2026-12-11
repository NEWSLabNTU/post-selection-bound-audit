nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,memory.total,utilization.gpu --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'PY'
from datetime import datetime, timedelta, timezone
from pathlib import Path
import json
import os
import subprocess

host = {'time': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
        'hostname': os.uname().nodename, 'uid': os.getuid()}
print('HOST', json.dumps(host), flush=True)
for parent in (Path('/home/thsxw/cl417_exposure'), Path('/mnt/evo/thsxw')):
    real = parent.resolve(strict=True)
    target = parent / 'cl799_train_20261130_01'
    space = os.statvfs(parent)
    row = {'parent': str(parent), 'canonical': real == parent, 'target': str(target),
           'exists': os.path.lexists(target), 'writable': os.access(parent, os.W_OK),
           'available_bytes': space.f_bavail * space.f_frsize, 'available_inodes': space.f_favail,
           'device': parent.stat().st_dev}
    print('VOLUME', json.dumps(row, sort_keys=True), flush=True)
manager = subprocess.run(['df', '-PB1', '--', '/home/thsxw/cl417_exposure', '/mnt/evo/thsxw'], check=True)
print('SITE241_READONLY_COMPLETE', flush=True)
PY
