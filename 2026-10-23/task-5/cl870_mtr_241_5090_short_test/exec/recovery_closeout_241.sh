set -euo pipefail
date -Ins
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader,nounits
export PYTHONDONTWRITEBYTECODE=1
python3 -I -S -B - <<'PY'
import hashlib, json, os, time
from datetime import datetime
from pathlib import Path

root = Path('/home/thsxw/cl870_mtr_5090_short')
pid = 1605421
proc = Path(f'/proc/{pid}')
pids = {1587235, 1590237, 1605421, *range(1605761, 1605769)}
live = []
for row in Path('/proc').iterdir():
    if not row.name.isdigit():
        continue
    try:
        if row.stat().st_uid == os.geteuid() and os.readlink(row / 'cwd') == str(root):
            live.append(int(row.name))
    except (OSError, ValueError):
        continue
telemetry = root / 'recovery_supply_telemetry.jsonl'
info = {'live_task_pids': sorted(live), 'original_supply_child': pid in live,
        'recent_backup_rows': None}
if pid in live:
    ticks = int((proc / 'stat').read_text().rpartition(') ')[2].split()[19])
    boot = int(next(line.split()[1] for line in Path('/proc/stat').read_text().splitlines() if line.startswith('btime ')))
    start = boot + ticks / os.sysconf('SC_CLK_TCK')
    info['child_started'] = datetime.fromtimestamp(start).astimezone().isoformat()
    info['child_age_s'] = time.time() - start
if telemetry.is_file():
    rows = telemetry.read_text().splitlines()
    info['recent_backup_rows'] = len(rows)
    if rows:
        info['first_backup_time'] = json.loads(rows[0])['time']
        info['last_backup_time'] = json.loads(rows[-1])['time']
print('CL870_RECOVERY_STATE', json.dumps(info))
if pid not in live:
    print('CL870_RECOVERY_SHM', json.dumps(sorted(name for name in os.listdir('/dev/shm')
          if name.startswith(('sem.cl870-', *(f'torch_{item}_' for item in pids))))))
    for mode in ('compute', 'supply'):
        file = root / mode / 'result.json'
        if file.is_file():
            data = file.read_bytes()
            print('CL870_RECOVERY_' + mode.upper(), json.dumps({'mtime': datetime.fromtimestamp(file.stat().st_mtime).astimezone().isoformat(),
                   'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'result': json.loads(data)}))
        else:
            print('CL870_RECOVERY_' + mode.upper(), json.dumps({'status': 'absent'}))
    if telemetry.is_file():
        for row in rows:
            print('CL870_RECOVERY_TELEMETRY', row)
PY
