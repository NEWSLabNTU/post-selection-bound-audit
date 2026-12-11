#!/usr/bin/env bash
# CL807 seed 08: read-only status of the GPU chain (start_s08_gpu_chain_142.sh): trace files, phase exits, the last
# progress lines, the R/V evidence row counts, GPU receipts, the MIG and the MTR ratio to B0. Writes nothing.
set -u
root='/tmp3/thsxw_wf/cl807/s08_gates_r1'
t="$root/launch/gpu_chain_01"
echo "=== date"; date -Iseconds
echo "=== chain"; ps -u thsxw -o pid,ppid,stat,etimes,rss,args | grep -F -e 'cl807_s08_chain' -e 'run_cl807_s08.py' | grep -v -F 'grep' | cut -c1-220
for f in pid.txt zero_exit.txt rehearsal_exit.txt access_exit.txt failed_phase.txt exit.txt; do
    printf '=== %s: %s\n' "$f" "$(cat "$t/$f" 2>/dev/null || echo absent)"
done
echo "=== stdout (phase lines and last line)"; grep -F 'CL807_CHAIN_PHASE' "$t/stdout.txt" 2>/dev/null; tail -n 1 "$t/stdout.txt" 2>/dev/null | cut -c1-500
echo "=== stderr (tail)"; tail -n 15 "$t/stderr.txt" 2>/dev/null | grep -v -F 'UserWarning' | grep -v -F 'torch.as_tensor' | cut -c1-400
echo "=== evidence rows"; for f in "$root"/records/*_windows.jsonl; do [ -e "$f" ] && printf '%s %s\n' "$(wc -l < "$f")" "$(basename "$f")"; done
echo "=== GPU receipts"; ls -l --time-style=+%H:%M:%S "$root/records" 2>/dev/null | grep -E '_(R|V|B10|RANK)\.json|gpu\.json|admission\.json|rehearsal_|access' | grep -v -E 'rehearsal_(P|T|U|K|PREFIX|PSEUDO|CONSTRUCTED_LOCAL|ZERO_RS|RECON)\.json' | cut -c1-200
for f in "$root"/records/*.gpu.json; do [ -e "$f" ] && { printf '=== %s\n' "$(basename "$f")"; head -c 600 "$f"; echo; }; done
echo "=== MIG"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
import os
from pathlib import Path
import statistics
import time

root = Path('/tmp3/thsxw_wf/cl807/s08_gates_r1')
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
out = dict(B0_s=b0['B0_s'], mtr_latest_complete_hours=mtr,
           mtr_timing_mtime=datetime.fromtimestamp(st.st_mtime, tz).isoformat(timespec='seconds'),
           mtr_run_end_record=(run / 'run_end_record.json').is_file(), loadavg=Path('/proc/loadavg').read_text().split()[:3],
           tmp3_free_bytes=os.statvfs('/tmp3').f_bavail * os.statvfs('/tmp3').f_frsize)
print('CL807_S08_GPU_STATUS', json.dumps(out, sort_keys=True), flush=True)
CL807_PY
