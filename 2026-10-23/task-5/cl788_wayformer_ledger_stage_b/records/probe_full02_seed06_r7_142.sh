#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006')
attempt = root/'certificate_r7_a01'
launch = json.loads((attempt/'launch.json').read_bytes())
op = json.loads((attempt/'parallel.gpu.before.json').read_bytes())
argv = (Path('/proc')/str(launch['pid'])/'cmdline').read_bytes().split(b'\x00')[:-1]
if argv != [part.encode() for part in launch['command']]:
    raise ValueError('r7 parent PID differs from launch')
runner_lines = (attempt/'runner.stdout.txt').read_bytes().split(b'\n')[:-1]
child_ids = [int(line.removeprefix(b'R7_CHILD role=parallel pid=')) for line in runner_lines
             if line.startswith(b'R7_CHILD role=parallel pid=')]
compute = subprocess.run(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_gpu_memory','--format=csv,noheader'],
                         capture_output=True,check=True,text=True)
apps = []
for line in compute.stdout.splitlines():
    uuid,pid,memory = [field.strip() for field in line.split(',')]
    if int(pid) in child_ids:
        apps.append(dict(uuid=uuid,pid=int(pid),memory=memory))
count = sum(1 for path in (attempt/'ledger').iterdir() if re.fullmatch('[0-9a-f]{64}\\.json',path.name))
formal = root/'formal/COMPLETE.json'
formal_data = formal.read_bytes()
status = dict(time=datetime.now().astimezone().isoformat(timespec='seconds'), seed=20261006,
              r7_started=launch['time'], r7_pid=launch['pid'], worker_pids=child_ids, worker_gpu_apps=apps,
              fresh_baseline=op['baseline'], cuda_visible=op['cuda_visible'], observed_window_receipts=count,
              formal_complete=json.loads(formal_data), formal_complete_sha256=sha256(formal_data).hexdigest())
print('FULL02_R7_SEED06_LIVE',json.dumps(status,sort_keys=True),flush=True)
CL788_PY
