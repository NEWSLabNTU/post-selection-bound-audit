#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_20261130_a01'
trace="$root/records/cpu_exec_01"
pid=$(cat "$trace/pid.txt")
date -Iseconds
if test -f "$trace/exit.txt"; then
    printf 'CL807_CPU_EXIT %s\n' "$(cat "$trace/exit.txt")"
    sha256sum "$trace/stdout.txt" "$trace/stderr.txt"
else
    ps -p "$pid" --ppid "$pid" -o pid=,ppid=,stat=,etime=,cputimes=,rss=,wchan=
fi
tail -n 10 "$trace/stdout.txt"
if test -s "$trace/stderr.txt"; then tail -n 12 "$trace/stderr.txt"; fi
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
import json
from pathlib import Path
state = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
data = state.read_bytes()
entry = json.loads(data)['runs']['formal-s20261008-v1']
print('CL807_DAEMON_FORMAT', json.dumps(dict(bytes=len(data), final_lf=data.endswith(b'\n'),
      json_decoded=True, state=entry['state']), sort_keys=True), flush=True)
root = Path('/tmp3/thsxw_wf/cl807/r4_20261130_a01')
baseline = root/'records/cpu_training_baseline.json'
if baseline.is_file():
    print('CL807_CPUBASELINE', baseline.read_text().strip(), flush=True)
print('CL807_STATUS_DIAG_DONE', flush=True)
CL807_PY
