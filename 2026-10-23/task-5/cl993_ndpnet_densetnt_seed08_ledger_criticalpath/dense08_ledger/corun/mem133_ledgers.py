"""CL1017-11: GPU memory of the DenseTNT 06 and 07 main-ledger processes on 133, from the stored readings (read-only).
Usage: python -B mem133_ledgers.py <out (new)>
Source: every dense07_concurrency/records/server_*.txt (and show_server_*.txt) whose last JSON line has gpu_apps
(read133.sh output: nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory in MiB, and per seed the supervise PID
'launch.pid' and its 'children'). A ledger process is a gpu_apps PID equal to the supervise PID of seed 06/07 or one of
its listed children. Prints one row per (reading, seed) and the per-seed maximum, with the reading time.
"""
import json, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[2]
R = CP / 'dense07_concurrency/records'
rows = []
for p in sorted(R.glob('server_*.txt')) + sorted(R.glob('show_server_*.txt')):
    js = [x for x in p.read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('{')]
    if not js:
        continue
    j = json.loads(js[-1])
    if 'gpu_apps' not in j:
        continue
    apps = {}
    for line in j['gpu_apps']['stdout'].strip().splitlines():
        uuid, pid, mib = [x.strip() for x in line.split(',')]
        apps[int(pid)] = int(mib)
    gpu = [x.strip() for x in j['gpu']['stdout'].strip().split(',')]
    for seed, led in sorted(j.get('ledgers', {}).items()):
        launch = led.get('launch') or {}
        pids = set()
        if launch.get('pid'):
            pids.add(int(launch['pid']))
        for c in led.get('children') or []:
            pids.add(int(c['pid']) if isinstance(c, dict) else int(c))
        hit = {pid: apps[pid] for pid in pids if pid in apps}
        rows.append(dict(file=p.name, start=j.get('start'), seed=seed, ledger_pids_on_gpu=hit,
                         gpu_total_used_free=gpu[1:4], other_apps={k: v for k, v in apps.items() if k not in pids}))
lines = []
for r in rows:
    lines.append(f"{r['file']} {r['start']} seed {r['seed']} ledger_on_gpu {r['ledger_pids_on_gpu']} gpu_total_used_free_MiB {r['gpu_total_used_free']} others {r['other_apps']}")
peak = {}
for r in rows:
    for pid, mib in r['ledger_pids_on_gpu'].items():
        if mib > peak.get(r['seed'], (0,))[0]:
            peak[r['seed']] = (mib, r['file'], r['start'], pid)
for s, v in sorted(peak.items()):
    lines.append(f'MAX seed {s}: {v[0]} MiB (pid {v[3]}, {v[1]}, {v[2]})')
lines.append(f'READINGS {len({r["file"] for r in rows})}')
body = '\n'.join(lines) + '\n'
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
