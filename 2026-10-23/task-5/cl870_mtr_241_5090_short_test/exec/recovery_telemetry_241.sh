set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
cd /home/thsxw/cl870_mtr_5090_short
exec nice -n 19 python3 -I -S -B - <<'PY'
import hashlib, json, os, sys, time
from pathlib import Path
from datetime import datetime

root = Path.cwd()
expected = json.loads((root / 'frozen.json').read_bytes())['run_files']['supervisor.py']
raw = (root / 'supervisor.py').read_bytes()
if hashlib.sha256(raw).hexdigest() != expected:
    raise ValueError('Original telemetry source changed')
sys.path.insert(0, str(root))
from supervisor import apps, children, disk_io, in_group, inventory

pid = 1605421
proc = Path(f'/proc/{pid}')
if not in_group(pid, pid) or proc.stat().st_uid != os.geteuid() or os.readlink(proc / 'cwd') != str(root):
    raise ValueError('Previously recovered supply PID is no longer active')
start_id = (proc / 'stat').read_text().rpartition(') ')[2].split()[19]
cards = inventory()
selected, = [card for card in cards if any(job['pid'] == pid for job in apps(card['uuid'], {pid}))]
previous = {}
tracked = {pid}
start = time.monotonic()
scheduled = start
with (root / 'recovery_supply_telemetry.jsonl').open('x', encoding='utf-8', buffering=1) as backup:
    while in_group(pid, pid):
        try:
            if (proc / 'stat').read_text().rpartition(') ')[2].split()[19] != start_id:
                break
        except FileNotFoundError:
            break
        tracked.update(children(pid))
        card = next(card for card in inventory() if card['uuid'] == selected['uuid'])
        jobs = apps(card['uuid'], tracked)
        disk, previous = disk_io(tracked, previous)
        row = {'mode': 'supply', 'time': datetime.now().astimezone().isoformat(),
               'gpu': card, 'apps': jobs, 'disk': disk, 'elapsed_after_reconnect_s': time.monotonic() - start}
        backup.write(json.dumps(row) + '\n')
        scheduled += 10
        if time.monotonic() - start > 1800:
            break
        while in_group(pid, pid) and time.monotonic() < scheduled:
            time.sleep(min(0.5, scheduled - time.monotonic()))
    print('CL870_RECOVERY_TELEMETRY_END', json.dumps({'tracked': sorted(tracked), 'original_child_active': in_group(pid, pid)}))
print('CL870_RECOVERY_TELEMETRY_SHA256', hashlib.sha256((root / 'recovery_supply_telemetry.jsonl').read_bytes()).hexdigest())
PY
