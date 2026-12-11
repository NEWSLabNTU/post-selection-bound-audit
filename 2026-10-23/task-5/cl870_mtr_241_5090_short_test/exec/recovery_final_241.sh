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
    completed_supply = None
    for mode in ('compute', 'supply'):
        file = root / mode / 'result.json'
        if file.is_file():
            data = file.read_bytes()
            result = json.loads(data)
            if mode == 'supply':
                completed_supply = (len(result['rows']) + 4) * 64
            print('CL870_RECOVERY_' + mode.upper(), json.dumps({'mtime': datetime.fromtimestamp(file.stat().st_mtime).astimezone().isoformat(),
                   'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'result': result}))
        else:
            print('CL870_RECOVERY_' + mode.upper(), json.dumps({'status': 'absent'}))
    if completed_supply is not None:
        prefix = Path('/home/thsxw/cl722_supp06_20261129/products')
        import re
        facts = []
        count = 0
        for name in json.loads((root / 'frozen.json').read_bytes())['shards']:
            if re.fullmatch(r'[0-9]{5}', name) is None:
                raise ValueError('Unbound shard')
            cert = prefix / name / 'complete.json'
            if cert.resolve(True) != cert:
                raise ValueError('Noncanonical training product')
            meta = json.loads(cert.read_bytes())
            entry = {}
            for basename in ('0.h5', 'file_list.pkl'):
                path = prefix / name / 'lzf' / basename
                if path.resolve(True) != path:
                    raise ValueError('Noncanonical training file')
                st = path.stat()
                entry[basename] = {'bytes': st.st_size, 'atime_ns': st.st_atime_ns}
            facts.append({'label': name, 'files': entry, 'start': count, 'rows': meta['pack']['records']})
            count += meta['pack']['records']
            if count >= completed_supply:
                break
        print('CL870_RECOVERY_SUPPLY_FILES', json.dumps(facts))
    if telemetry.is_file():
        for row in rows:
            print('CL870_RECOVERY_TELEMETRY', row)
PY
