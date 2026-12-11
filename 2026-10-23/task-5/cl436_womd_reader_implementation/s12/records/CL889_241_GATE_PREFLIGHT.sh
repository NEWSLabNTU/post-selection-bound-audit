nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits
set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
from contextlib import ExitStack
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import stat
from zoneinfo import ZoneInfo

mount = Path('/mnt/evo')
task = mount / 'thsxw/cl436_a_dev35'
with open('/proc/meminfo', encoding='ascii') as stream:
    available = int(re.search(r'^MemAvailable:\s+(\d+)', stream.read(), re.M)[1]) * 1024
with open('/proc/swaps', encoding='ascii') as stream:
    swap_devices = len(stream.read().splitlines()) - 1
fs = os.statvfs(mount)
free = fs.f_frsize * fs.f_bavail
resource = {'host': socket.gethostname(), 'taipei': datetime.now(ZoneInfo('Asia/Taipei')).isoformat(timespec='seconds'),
            'mem_available_bytes': available, 'free_evo_bytes': free, 'swap_devices': swap_devices,
            'task_present': os.path.lexists(task), 'same_filesystem': os.stat(task.parent).st_dev == os.stat(mount).st_dev}
print(json.dumps(resource, sort_keys=True), flush=True)
if not (free >= 40 * 10**9 and available >= 24 * 2**30 and swap_devices == 0
        and resource['same_filesystem'] and not resource['task_present']):
    raise SystemExit('CL889 preflight capacity or fresh root refused')

base = Path('/home/thsxw/cl131/cl308_womd_noise_w1/work')
items = (
    ('wave1', base / 'gates_wave1_moved/GATE_PSEUDOTRUTH.json',
     'b8aec9547000e72bcaf37c7e3bc86fe240be4c897bfabfaf7b9a24ff913d1659'),
    ('wave2', base / 'gates/GATE_PSEUDOTRUTH.json',
     '86649a855091c889b32a37d8da36d20192e51f27fad65dcdbcfea02ef4d0375b'),
)
flags = os.O_RDONLY | os.O_NOFOLLOW
for wave, path, expected in items:
    try:
        with ExitStack() as stack:
            def open_dir(name, parent=None):
                fd = os.open(name, flags | os.O_DIRECTORY, dir_fd=parent)
                stack.callback(os.close, fd)
                return fd
            parent = open_dir(path.anchor)
            for component in path.parts[1:-1]:
                parent = open_dir(component, parent)
            with os.fdopen(os.open(path.name, flags, dir_fd=parent), 'rb') as stream:
                if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                    raise ValueError('not regular')
                digest = hashlib.sha256()
                for chunk in iter(lambda: stream.read(65536), b''):
                    digest.update(chunk)
                matches = digest.hexdigest() == expected
    except (OSError, ValueError):
        raise SystemExit(f'CL889 receipt {wave}: scoped read refused')
    if not matches:
        raise SystemExit(f'CL889 receipt {wave}: digest mismatch')
    print(json.dumps({'receipt': wave, 'digest_match': True}), flush=True)
PYEOF
