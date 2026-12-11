nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'PY'
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl417_exposure/cl799_train_20261130_01')
worker = root / 'ledger_worker.sh'
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid():
    raise ValueError('not the bound CL799 output root')
if hashlib.sha256(worker.read_bytes()).hexdigest() != 'a6491c5b3d5f2bc98b7114b96ace9f5dc7081c47ff5a1566e01d3618a892bfc5':
    raise ValueError('deployed ledger worker differs')
pid = int((root / 'ledger_worker.pid').read_text())
proc = Path('/proc') / str(pid)
if (proc.stat().st_uid != os.getuid() or
        str(worker).encode() not in (proc / 'cmdline').read_bytes().split(b'\0')):
    raise ValueError('ledger worker PID no longer belongs to the established job')
children = [int(value) for value in (proc / 'task' / str(pid) / 'children').read_text().split()]
live = []
for child in children:
    child_proc = Path('/proc') / str(child)
    try:
        if child_proc.stat().st_uid != os.getuid():
            continue
        command = (child_proc / 'cmdline').read_bytes().split(b'\0')
        if str(root / 'ledger_pair_241.py').encode() not in command:
            continue
        io = {}
        for line in (child_proc / 'io').read_text().splitlines():
            label, value = line.split(':', 1)
            if label in ('rchar', 'wchar', 'read_bytes', 'write_bytes'):
                io[label] = int(value)
        live.append({'pid': child, 'io': io})
    except FileNotFoundError:
        continue
cache_members = root / 'cache/w'
shards = {'npz': 0, 'json': 0}
if cache_members.is_dir() and cache_members.resolve(strict=True) == cache_members:
    with os.scandir(cache_members) as paths:
        for item in paths:
            suffix = item.name.rsplit('.', 1)[-1]
            if suffix in shards and item.is_file(follow_symlinks=False):
                shards[suffix] += 1
archive = root / 'incoming.CACHE_TRAIN.tar.gz'
print('CACHE_INGEST_STATE', json.dumps({'worker_pid': pid, 'worker_children': live,
      'archive_bytes': archive.stat().st_size, 'cache_members': shards,
      'header_exists': (root / 'cache/HEADER.json').is_file(),
      'index_exists': (root / 'cache/WINDOWS.jsonl').is_file()}, sort_keys=True), flush=True)
PY
