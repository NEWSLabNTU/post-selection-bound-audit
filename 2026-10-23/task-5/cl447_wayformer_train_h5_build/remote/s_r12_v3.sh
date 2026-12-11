# CL447 read-only: v3 driver progress (steps with durations) for 0007+
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; uptime; grep MemAvailable /proc/meminfo; cat $S/runtime/LANES_V3
N=$(ls -t $S/runtime/driver-run-*.stdout.log | head -1); echo $N
grep -E '"step"' $N | python3 -c "
import sys,json
for l in sys.stdin:
    d=json.loads(l)
    if d['step'].startswith('shell_') or d['step'] in ('xcheck','space_gate'): print(d['t'][11:19], d['batch'][-4:], d['step'], d.get('returncode',''), d.get('ok',''))"
grep -E 'shell_start' $N | tail -4 | cut -c1-170
