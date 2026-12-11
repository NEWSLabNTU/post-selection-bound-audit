#!/usr/bin/env bash
# CL807 seed 08: read-only status of the 8 CPU shards in s08_gates_r1 and the MTR ratio to B0 (record only). Writes nothing.
# Run with --timeout 120: parses the MTR timing file once (the step-1 reader did the same within seconds).
set -u
root='/tmp3/thsxw_wf/cl807/s08_gates_r1'
echo "=== date"; date -Iseconds
echo "=== shard processes"; ps -u thsxw -o pid,ppid,stat,etimes,rss,args | grep -F 'cpu-shard' | grep -F 's08_gates_r1' | grep -v -F 'grep' | cut -c1-200
for d in "$root"/launch/shard_k*_of_8; do
    [ -d "$d" ] || continue
    printf '=== %s pid=%s exit=%s\n' "$(basename "$d")" "$(cat "$d/pid.txt" 2>/dev/null)" "$(cat "$d/exit.txt" 2>/dev/null || echo running)"
    tail -n 1 "$d/stdout.txt" | cut -c1-330
    tail -n 3 "$d/stderr.txt" | grep -v -F 'UserWarning' | grep -v -F 'torch.as_tensor' | cut -c1-300
done
echo "=== DONE files"; ls "$root/cpu_shards" 2>/dev/null | grep -F 'DONE_' || true
/usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
import os
from pathlib import Path
import statistics
import time

root = Path('/tmp3/thsxw_wf/cl807/s08_gates_r1')
names = os.listdir(root / 'cpu_windows') if (root / 'cpu_windows').is_dir() else []
counts = dict(rehearsal=sum(n.startswith('rehearsal_') for n in names), production=sum(n.startswith('production_') for n in names),
              temporary=sum(n.startswith('.') for n in names))
b0 = json.loads((root / 'launch/LAUNCH_RECEIPT_B0.json').read_bytes())
run = Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9')
tf = run / 'timing_rank0.jsonl'
st = tf.stat()
rows = []
with tf.open() as f:
    for s in f:
        try:
            rows.append(json.loads(s))
        except json.JSONDecodeError:
            pass
now = time.time()
last = rows[-1]
offset = 0.0 if abs(last['end_s'] - now) < 86400 else st.st_mtime - last['end_s']
hours = {}
prev = None
for r in rows:
    if prev is not None and r['epoch'] == prev['epoch']:
        hb = int((r['end_s'] + offset) // 3600) * 3600
        hours.setdefault(hb, []).append(r['end_s'] - prev['end_s'])
    prev = r
current = int(now // 3600) * 3600
complete = [hb for hb in sorted(hours) if hb + 3600 <= current][-3:]
tz = datetime.now().astimezone().tzinfo
mtr = [dict(hour=datetime.fromtimestamp(hb, tz).isoformat(timespec='minutes'), intervals=len(hours[hb]),
            median_interval_s=round(statistics.median(hours[hb]), 4),
            ratio_to_B0=round(statistics.median(hours[hb]) / b0['B0_s'], 4)) for hb in reversed(complete)]
mem = dict(line.split(':', 1) for line in Path('/proc/meminfo').read_text().splitlines())
out = dict(records=counts, expected=dict(rehearsal=5, production=2915), B0_s=b0['B0_s'], B0_hour=b0['B0_hour'],
           mtr_latest_complete_hours=mtr, mtr_timing_mtime=datetime.fromtimestamp(st.st_mtime, tz).isoformat(timespec='seconds'),
           mtr_run_end_record=(run / 'run_end_record.json').is_file(), loadavg=Path('/proc/loadavg').read_text().split()[:3],
           mem_available_kb=int(mem['MemAvailable'].split()[0]), tmp3_free_bytes=os.statvfs('/tmp3').f_bavail * os.statvfs('/tmp3').f_frsize)
print('CL807_S08_SHARDS_STATUS', json.dumps(out, sort_keys=True), flush=True)
CL807_PY
echo "=== MIG"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
