#!/usr/bin/env bash
# CL807 seed 08, dispatch 46d78c38 section 4 memory rule: after shard 0 has committed its first window, read its
# resident memory and MemAvailable; start shards 1-7 if 8 x RSS < MemAvailable / 2, otherwise as many as that bound
# allows (and report). Writes launch/LAUNCH_RECEIPT_MEMORY.json and one trace folder per started shard.
set -eu
root='/tmp3/thsxw_wf/cl807/s08_gates_r1'
wave='df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_s08.py"
echo "=== date"; date -Iseconds
free=$(df -B1 --output=avail "$root" | tail -n 1)
test "$free" -ge 1000000000000
test ! -e "$root/launch/LAUNCH_RECEIPT_MEMORY.json"
wrapper=$(cat "$root/launch/shard_k0_of_8/pid.txt")
test ! -e "$root/launch/shard_k0_of_8/exit.txt"
count=$(/usr/bin/python3 -I -S -B - "$root" "$wrapper" "$free" <<'CL807_PY'
from datetime import datetime
import json
from pathlib import Path
import sys

root, wrapper, free = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
children = [p for p in Path('/proc').iterdir() if p.name.isdigit()
            and (p / 'stat').read_text().split(') ')[-1].split()[1] == str(wrapper)]
pythons = []
for p in children:
    cmd = (p / 'cmdline').read_bytes().split(b'\0')
    if any(c.endswith(b'run_cl807_s08.py') for c in cmd) and b'cpu-shard' in cmd:
        pythons.append(p)
if len(pythons) != 1:
    raise SystemExit(f'expected one shard-0 python under the wrapper, found {len(pythons)}')
status = dict(line.split(':', 1) for line in (pythons[0] / 'status').read_text().splitlines() if ':' in line)
rss_kb = int(status['VmRSS'].split()[0])
meminfo = dict(line.split(':', 1) for line in Path('/proc/meminfo').read_text().splitlines())
available_kb = int(meminfo['MemAvailable'].split()[0])
records = sorted(p.name for p in (root / 'cpu_windows').iterdir() if not p.name.startswith('.'))
if not records:
    raise SystemExit('shard 0 has not committed a window yet')
allowed = 8 if 8 * rss_kb < available_kb / 2 else max(1, min(8, int((available_kb / 2 - 1) // rss_kb)))
receipt = dict(purpose='CL807 seed 08 shard memory rule (dispatch 46d78c38 section 4)',
               taken_at=datetime.now().astimezone().isoformat(timespec='seconds'), shard0_pid=int(pythons[0].name),
               shard0_vmrss_kb=rss_kb, mem_available_kb=available_kb, rule='start all 8 if 8*RSS < MemAvailable/2',
               eight_times_rss_kb=8 * rss_kb, half_available_kb=available_kb // 2, shards_allowed=allowed,
               committed_records_at_reading=records, tmp3_free_bytes=free)
with (root / 'launch/LAUNCH_RECEIPT_MEMORY.json').open('xb') as handle:
    handle.write((json.dumps(receipt, sort_keys=True) + '\n').encode())
print('CL807_S08_MEMORY_RULE', json.dumps(receipt, sort_keys=True), file=sys.stderr, flush=True)
print(allowed)
CL807_PY
)
echo "shards allowed in total: $count"
export CUDA_VISIBLE_DEVICES=''
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
k=1
while [ "$k" -lt "$count" ]; do
    trace="$root/launch/shard_k${k}_of_8"
    mkdir "$trace"
    cd "$trace"
    nohup /usr/bin/bash --noprofile --norc -c '
        /usr/bin/nice -n 15 /usr/bin/ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" cpu-shard "$5" 8 --scopes both
        rc=$?
        printf "%s\n" "$rc" > "$4/exit.txt"
        exit "$rc"
    ' cl807_s08_shard "$entry" "$root" "$wave" "$trace" "$k" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
    pid=$!
    printf '%s\n' "$pid" > "$trace/pid.txt"
    printf 'CL807_S08_SHARD_STARTED shard=%s shards=8 pid=%s started=%s\n' "$k" "$pid" "$(date -Iseconds)"
    k=$((k + 1))
done
sleep 3
ps -u thsxw -o pid,ppid,stat,etimes,rss,args | grep -F 'cpu-shard' | grep -F 's08_gates_r1' | grep -v -F 'grep' | cut -c1-220
