#!/usr/bin/env bash
# CL807 seed 07, dispatch 46d78c38 section 4, plan b6928f96 section 3: take the MTR baseline B0 now (latest complete
# server-clock hour before the first shard starts, plus the six complete hours before it), write it into the CPU launch
# receipt, then start shard 0 of 8 (both scopes) detached with seed 06's CPU launcher settings.
set -eu
root='/tmp3/thsxw_wf/cl807/s07_gates_r1'
wave='8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_s07.py"
echo "=== date"; date -Iseconds
printf '%s  %s\n' "$wave" "$root/WAVE.json" \
    'ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722' "$entry" \
    '7bcde2f59f15e33f052cd6bdb9eafbdaa23104e8fc71011a7cedb678452b3324' "$root/bundle/cl807_wayformer_noise_production/code/cl807_shard_records.py" | sha256sum -c
free=$(df -B1 --output=avail "$root" | tail -n 1)
test "$free" -ge 1000000000000
test ! -e "$root/launch"
mkdir "$root/launch"
/usr/bin/python3 -I -S -B - "$root/launch/LAUNCH_RECEIPT_B0.json" "$free" <<'CL807_PY'
from datetime import datetime
import json
import os
from pathlib import Path
import statistics
import sys
import time

target, free = Path(sys.argv[1]), int(sys.argv[2])
run = Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9')
tf = run / 'timing_rank0.jsonl'
st = tf.stat()
rows, bad = [], 0
with tf.open() as f:
    for s in f:
        try:
            rows.append(json.loads(s))
        except json.JSONDecodeError:
            bad += 1
now = time.time()
last = rows[-1]
unix = abs(last['end_s'] - now) < 86400
offset = 0.0 if unix else st.st_mtime - last['end_s']
hours = {}
prev = None
for r in rows:
    if prev is not None and r['epoch'] == prev['epoch']:
        hb = int((r['end_s'] + offset) // 3600) * 3600
        q = hours.setdefault(hb, dict(gap=[], sum=[]))
        q['gap'].append(r['end_s'] - prev['end_s'])
        q['sum'].append(r['batch_s'] + r.get('before_batch_s', 0.0))
    prev = r
current = int(now // 3600) * 3600
complete = [hb for hb in sorted(hours) if hb + 3600 <= current][-7:]
tz = datetime.now().astimezone().tzinfo
table = [dict(hour=datetime.fromtimestamp(hb, tz).isoformat(timespec='minutes'), intervals=len(hours[hb]['gap']),
              median_interval_s=round(statistics.median(hours[hb]['gap']), 4),
              median_batch_plus_before_s=round(statistics.median(hours[hb]['sum']), 4)) for hb in reversed(complete)]
if not table or table[0]['hour'] != datetime.fromtimestamp(current - 3600, tz).isoformat(timespec='minutes'):
    raise SystemExit('the latest complete hour has no MTR intervals; B0 not taken')
receipt = dict(
    purpose='CL807 seed 07 CPU gate launch receipt (dispatch 46d78c38 section 4): MTR baseline B0',
    taken_at=datetime.fromtimestamp(now, tz).isoformat(timespec='seconds'),
    B0_s=table[0]['median_interval_s'], B0_hour=table[0]['hour'], B0_intervals=table[0]['intervals'],
    six_hours_before=table[1:],
    method='median of end_s differences between consecutive rows of the same epoch whose end falls in the hour (supply wait included, epoch-crossing intervals left out); end_s anchored to wall time by the file mtime when it is not a unix time',
    excess_rule='an excess over 10% is recorded only; shards are not reduced or stopped (section 6 item 3a, signed by forwarding)',
    timing=dict(path=str(tf), inode=st.st_ino, device=st.st_dev,
                mtime=datetime.fromtimestamp(st.st_mtime, tz).isoformat(timespec='seconds'), end_s_is_unix=unix,
                anchor_offset_s=offset, bad_lines=bad, last_row=last, run_end_record=(run / 'run_end_record.json').is_file()),
    tmp3_free_bytes=free, shard_count=8, scopes='both')
data = (json.dumps(receipt, sort_keys=True) + '\n').encode()
with target.open('xb') as handle:
    handle.write(data)
print('CL807_S07_B0', json.dumps(receipt, sort_keys=True), flush=True)
CL807_PY
trace="$root/launch/shard_k0_of_8"
mkdir "$trace"
export CUDA_VISIBLE_DEVICES=''
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
    /usr/bin/nice -n 15 /usr/bin/ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" cpu-shard 0 8 --scopes both
    rc=$?
    printf "%s\n" "$rc" > "$4/exit.txt"
    exit "$rc"
' cl807_s07_shard "$entry" "$root" "$wave" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
printf 'CL807_S07_SHARD_STARTED shard=0 shards=8 pid=%s started=%s free=%s\n' "$pid" "$(date -Iseconds)" "$free"
sleep 3
ps -o pid,ppid,stat,etimes,rss,args --ppid "$pid" | cut -c1-220
