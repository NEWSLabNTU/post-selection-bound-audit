#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
from pathlib import Path

root = Path('/tmp3/thsxw_wf/cl807/r4_s04_a02')
trace = root/'records/cpu_exec_01'
parent = int((trace/'pid.txt').read_text())
entry = str(root/'bundle/cl807_wayformer_noise_production/code/run_cl807.py')
def proc(pid):
    try:
        return (Path('/proc')/str(pid)/'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        return []
parent_cmd = proc(parent)
children_path = Path('/proc')/str(parent)/'task'/str(parent)/'children'
children = [int(x) for x in children_path.read_text().split()] if children_path.is_file() else []
actual = [dict(pid=pid, argv=[x.decode() for x in proc(pid) if x]) for pid in children if entry.encode() in proc(pid)]
stdout = (trace/'stdout.txt').read_text()
stderr = (trace/'stderr.txt').read_text()
baseline = root/'records/cpu_training_baseline.json'
exit_path = trace/'exit.txt'
print('CL807_S4_CPU_LIVE', json.dumps(dict(
    time=datetime.now().astimezone().isoformat(timespec='seconds'), parent_pid=parent,
    parent_matches=b'cl807_cpu' in parent_cmd, python_children=actual,
    baseline=json.loads(baseline.read_bytes()) if baseline.is_file() else None,
    stdout_tail=stdout.splitlines()[-4:], stderr_tail=stderr.splitlines()[-4:],
    exit_code=int(exit_path.read_text()) if exit_path.is_file() else None),sort_keys=True), flush=True)
CL807_PY
