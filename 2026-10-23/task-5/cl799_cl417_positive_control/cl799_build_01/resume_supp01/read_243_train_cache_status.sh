nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server243
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'PY'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl799_train_cache_20261130_01')
worker = root / 'cache_worker.sh'
runner = root / 'run_cache_243.py'
runner_sha = '3ce4ee959a830a9b5682fcacff84f6057e1a865e462172d15a415238c1e037f8'
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid() or runner.resolve(strict=True) != runner:
    raise ValueError('not the reserved cache root')
if hashlib.sha256(runner.read_bytes()).hexdigest() != runner_sha:
    raise ValueError('deployed cache runner digest differs')
pid = int((root / 'worker.pid').read_text())
lines = (root / 'cache.stdout.txt').read_text().splitlines()
proc = Path('/proc') / str(pid)
alive = False
if proc.is_dir() and proc.stat().st_uid == os.getuid():
    try:
        cmd = (proc / 'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        pass
    else:
        alive = str(worker).encode() in cmd and f'pid={pid}' in lines[0] and ('boot=' +
                Path('/proc/sys/kernel/random/boot_id').read_text().strip()) in lines[0]
progress = [json.loads(line.split(' ', 1)[1]) for line in lines if line.startswith('CACHE_PROGRESS ')]
proof = None
passed = root / 'cache.pass.json'
if passed.is_file():
    content = passed.read_bytes()
    data = json.loads(content)
    if data['status'] != 'P3_PASS':
        raise ValueError('wrong cache completion marker')
    proof = dict(receipt_sha256=hashlib.sha256(content).hexdigest(), **data)
exits = [line for line in lines if line.startswith('EXIT ')]
print('CL799_CACHE_STATUS', json.dumps({'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
      'root': str(root), 'pid': pid, 'alive_and_bound': alive, 'progress': progress[-1] if progress else None,
      'cache': proof, 'exits': exits}, sort_keys=True), flush=True)
for line in lines[-4:]:
    print(line, flush=True)
if not alive and (proof is None or len(exits) != 1 or not exits[0].startswith('EXIT 0 ')):
    print('CACHE_STDERR')
    print((root / 'cache.stderr.txt').read_text(errors='replace')[-6000:])
    tool_stderr = root / 'cl131_cache.stderr.txt'
    if tool_stderr.is_file():
        print('CL131_TOOL_STDERR')
        print(tool_stderr.read_text(errors='replace')[-6000:])
    raise SystemExit(2)
PY
