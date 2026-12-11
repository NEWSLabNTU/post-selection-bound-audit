# CL447 read-only: xcheck v3 test, v3c steps, 0006 resume tail
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5; T=$S/runtime/tests/xcheck_v3_0001
date -Iseconds; ls $T; cat $T/rc 2>/dev/null; cat $T/t_start $T/t_end 2>/dev/null; head -c 400 $T/stdout.json; tail -c 300 $T/stderr.txt
test -f $T/xcheck.json && python3 -c "
import json; x=json.load(open('$T/xcheck.json')); print(x['ok'], json.dumps(x['records']['per_key'])); print(x['records']['value_differ_keys'], x['records']['non_model_shape_keys'], x['keys'], x['provenance']['pair_differences'])"
N=$(grep -l '6192a02cb3e9c64e' $S/runtime/driver-run-*.stdout.log | head -1)
grep -E '"step"' $N | python3 -c "
import sys,json
for l in sys.stdin:
    d=json.loads(l)
    if d['step'].startswith('shell_') or d['step'] in ('xcheck','serial_lock_acquired','space_gate'): print(d['t'][5:19], d['batch'][-4:], d['step'], d.get('returncode',''), d.get('ok',''), d.get('waited_seconds',''), d.get('seconds',''))"
tail -c 400 $S/runtime/resume-0006.stdout.log
