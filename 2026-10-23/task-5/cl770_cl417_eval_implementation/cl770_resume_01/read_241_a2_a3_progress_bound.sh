nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,utilization.gpu --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'PROGRESS'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess

ROOT = Path('/home/thsxw/cl417_exposure/cl770_eval_20261129_01')
WORKER_SHA = 'f84de27fe92acbe431226f50053a5eacbd8868890ebddbaf2d6699edb4620d23'
GPU_UUID = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'


def plain(path):
    return path.is_file() and path.resolve(strict=True) == path


def proc_parent(pid):
    proc = Path('/proc') / str(pid)
    if proc.stat().st_uid != os.getuid():
        return 0
    return int((proc / 'stat').read_text().rsplit(')', 1)[1].split()[1])


def descends_from(pid, worker):
    try:
        for _ in range(8):
            if pid == worker:
                return True
            if pid <= 1:
                return False
            pid = proc_parent(pid)
    except FileNotFoundError:
        return False
    return False


if ROOT.resolve(strict=True) != ROOT or ROOT.stat().st_uid != os.getuid():
    raise SystemExit('CL770_ROOT_UNVERIFIED')
worker_path = ROOT / 'worker.sh'
if not plain(worker_path) or hashlib.sha256(worker_path.read_bytes()).hexdigest() != WORKER_SHA:
    raise SystemExit('CL770_WORKER_UNVERIFIED')
pid_path = ROOT / 'worker.pid'
events_path = ROOT / 'events.log'
if not plain(pid_path) or not plain(events_path):
    raise SystemExit('CL770_WORKER_RECORD_MISSING')
worker = int(pid_path.read_text())
events = events_path.read_text().splitlines()
proc = Path('/proc') / str(worker)
try:
    live = proc.stat().st_uid == os.getuid() and str(worker_path).encode() in (proc / 'cmdline').read_bytes().split(b'\0')
except FileNotFoundError:
    live = False
gpu_rows = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid',
                                    '--format=csv,noheader,nounits'], text=True)
gpu_own = []
for raw in gpu_rows.splitlines():
    uuid, pid = (field.strip() for field in raw.split(',', 1))
    if live and uuid == GPU_UUID and descends_from(int(pid), worker):
        gpu_own.append(int(pid))
arms = {}
for arm in ('mx', 'my'):
    path = ROOT / arm
    ledger = path / 'ledger/LEDGER.jsonl'
    actions = windows = 0
    if plain(ledger):
        with ledger.open('rb') as stream:
            for line in stream:
                if line.endswith(b'\n'):
                    windows += 1
                    actions += json.loads(line)['n_actions']
    arms[arm] = {'windows': windows, 'actions': actions,
                 'ledger_pass': plain(path / 'ledger.pass'), 'checks_pass': plain(path / 'checks.pass')}
    for log_name in ('ledger.log', 'checks.log'):
        log_path = path / log_name
        if plain(log_path):
            raw = log_path.read_bytes()
            complete_prefix = raw[:raw.rfind(b'\n') + 1]
            arms[arm][log_name] = {'lines': complete_prefix.count(b'\n'), 'sha256': hashlib.sha256(complete_prefix).hexdigest()}
            if not live and events and not events[-1].startswith('EXIT 0 '):
                arms[arm][log_name]['diagnostic_tail'] = raw.decode(errors='replace').splitlines()[-12:]
print('CL770_PROGRESS ' + json.dumps({'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
                                      'worker_pid': worker, 'same_worker_alive': live, 'gpu1_own_cuda_pids': gpu_own,
                                      'events': events[-12:], 'arms': arms}, sort_keys=True), flush=True)
PROGRESS
