nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,utilization.gpu --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
python3 -I -B -S - <<'STATUS'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl417_exposure/cl770_eval_20261129_01')
print('TAIPEI_SAMPLE', datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'), flush=True)
if not os.path.lexists(root):
    print('CL770_ROOT_ABSENT', root, flush=True)
    raise SystemExit(0)
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid():
    raise SystemExit('CL770_ROOT_UNVERIFIED')


def plain(path):
    return path.is_file() and not path.is_symlink() and path.resolve(strict=True) == path


state = {'root': str(root)}
for name in ('worker.sh', 'verify_stage.py'):
    path = root / name
    if plain(path):
        state[name] = hashlib.sha256(path.read_bytes()).hexdigest()
pidfile = root / 'worker.pid'
if plain(pidfile):
    pid = int(pidfile.read_text())
    proc = Path('/proc') / str(pid)
    state['worker_pid'] = pid
    try:
        if proc.stat().st_uid == os.getuid():
            cmd = (proc / 'cmdline').read_bytes().split(b'\x00')
            state['same_worker_alive'] = str(root / 'worker.sh').encode() in cmd
    except FileNotFoundError:
        state['same_worker_alive'] = False
events = root / 'events.log'
if plain(events):
    state['event_tail'] = events.read_text().splitlines()[-10:]
for arm in ('mx', 'my'):
    path = root / arm
    info = {stage + '_pass': plain(path / (stage + '.pass')) for stage in ('ledger', 'checks')}
    index = path / 'ledger/LEDGER.jsonl'
    if plain(index):
        with index.open('rb') as stream:
            info['ledger_rows'] = sum(line.endswith(b'\n') for line in stream)
    for name in ('ledger.log', 'checks.log'):
        log = path / name
        if plain(log):
            raw = log.read_bytes()
            info[name + '_bytes'] = len(raw)
            info[name + '_sha256_of_sample'] = hashlib.sha256(raw).hexdigest()
            info[name + '_diagnostic_tail'] = raw.decode(errors='replace').splitlines()[-6:]
    state[arm] = info
print('CL770_STATUS ' + json.dumps(state, sort_keys=True), flush=True)
STATUS
