# CL447 read-only: 0006 resume progress, v3c steps, IO snapshot of CL447 workers
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; uptime; cat /proc/pressure/io | head -1
tail -c 700 $S/runtime/resume-0006.stdout.log; echo
for f in $(ls -t $S/runtime/driver-run-*.stdout.log | head -3); do grep -q wf_config_v5c $f 2>/dev/null; done
N=$(grep -l '6192a02cb3e9c64e' $S/runtime/driver-run-*.stdout.log | head -1); echo "v3c log $N"
grep -E '"step"' $N | python3 -c "
import sys,json
for l in sys.stdin:
    d=json.loads(l)
    if d['step'].startswith('shell_') or d['step'] in ('xcheck','serial_lock_acquired','space_gate'): print(d['t'][5:19], d['batch'][-4:], d['step'], d.get('returncode',''), d.get('ok',''), d.get('waited_seconds',''))"
for p in $(pgrep -f "wf_xcheck|expected_set.py|run_full_wayformer|verify_full_h5_wf|corrected_target_gate"); do a=$(awk '/^read_bytes/{print $2}' /proc/$p/io); echo "$p $a $(tr '\0' ' ' < /proc/$p/cmdline | cut -c60-200)"; done 
