nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server243
test "$(id -u)" = 1000090
exec /usr/bin/timeout 20s python3 -I -B -S - <<'PY'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path

root = Path('/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01')
worker = root / 'selection_worker.sh'
worker_sha = '759f3d53a4289e961a6af329868a78d179e6aa0c02b20db7a1106b19a54407a0'
if root.resolve(strict=True) != root or worker.resolve(strict=True) != worker or root.stat().st_uid != os.getuid():
    raise ValueError('not the reserved CL799 site')
if hashlib.sha256(worker.read_bytes()).hexdigest() != worker_sha:
    raise ValueError('deployed worker digest differs')
pid = int((root / 'worker.pid').read_text())
lines = (root / 'selection.stdout.txt').read_text().splitlines()
records = [json.loads(line.split(' ', 1)[1]) for line in lines if line.startswith('TRAIN_ROOT_COMPLETE ')]
complete = root / 'selection.pass.json'
state = Path('/proc') / str(pid)
proof = None
alive = False
if state.is_dir() and state.stat().st_uid == os.getuid():
    try:
        cmd = (state / 'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        pass
    else:
        alive = str(worker).encode() in cmd and f'pid={pid}' in lines[0] and ('boot=' +
                Path('/proc/sys/kernel/random/boot_id').read_text().strip()) in lines[0]
if complete.is_file():
    raw = complete.read_bytes()
    content = json.loads(raw)
    if content['status'] != 'P1_PASS':
        raise ValueError('wrong selection completion marker')
    proof = {'selection_sha256': hashlib.sha256(raw).hexdigest(), **content}
print('CL799_SELECTION_STATUS', json.dumps({'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
      'root': str(root), 'pid': pid, 'alive_and_bound': alive, 'root_receipts': len(records), 'selection': proof}, sort_keys=True),
      flush=True)
for entry in lines[-4:]:
    print(entry, flush=True)
if not alive and not proof:
    print('SELECTION_STDERR')
    print((root / 'selection.stderr.txt').read_text(errors='replace')[-6000:])
    raise SystemExit(2)
PY
