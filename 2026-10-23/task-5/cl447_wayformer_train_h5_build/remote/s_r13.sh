# CL447 read-only: resume 0006 progress + v3 step timings
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; uptime; grep MemAvailable /proc/meminfo
echo "--- resume"; pgrep -af wf_resume_xcheck | cut -c1-120; tail -c 1500 $S/runtime/resume-0006.stdout.log; tail -c 400 $S/runtime/resume-0006.stderr.log
N=$(ls -t $S/runtime/driver-run-*.stdout.log | head -1)
grep -E '"step"' $N | python3 -c "
import sys,json
for l in sys.stdin:
    d=json.loads(l)
    if d['step'].startswith('shell_') or d['step'] in ('xcheck',): print(d['t'][5:19], d['batch'][-4:], d['step'], d.get('returncode',''), d.get('ok',''))" | tail -12
grep -E 'shell_start' $N | tail -3 | cut -c1-150
grep -o '"batch": "[^"]*", "h5_bytes[^}]*"status": "[A-Z]*"' $S/runtime/progress.jsonl | tail -3 | cut -c1-200
