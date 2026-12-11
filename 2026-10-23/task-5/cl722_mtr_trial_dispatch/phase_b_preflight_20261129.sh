set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
df -B1 --output=avail,target .
timeout 35s /usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

task = Path.cwd()
files = {
    'trial_segment_r4.sh': 'efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c',
    'trial_run_r4.py': '28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d',
    'trial_input_plan.json': 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc',
    'trial_import_route_r4.py': '8310fde5bb6c16aa2c96d73a9ae395bee7a1d769b0537e9fa0b08328160ef0b8',
    'trial_guard_r3.py': 'ce923b458c2a70f9d6ca1c9fb603fcfeaf9c27b00747318e85b047b1dff92e0e',
    'trial_guard.py': 'e77dc41c687bf796d6198cb8e5750fa6247c3ce6fc4aa7ad141a7cea3d9812a3',
    'trial_stats.py': '5556404617f00d9b655f6f4a36ff34365fcb286ad180212c6df83fd37e29ba40',
    'trial_train.py': '375904e5cd90e39ca5aa725c9bf3ea863fdb859c05a155254f50eb6ff6e2526b',
    'trial_data.py': '3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393',
    'trial_eval.py': 'db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298',
    'timing_windows.py': '4d80efe0152e9b7ea9fa4929233b033ad795bd614fcd062dd65800c024d4b4be',
}
for name, expected in files.items():
    path = task / name
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    print('BINDING', name, 'observed=' + actual, 'expected=' + expected, flush=True)
    if path.resolve(strict=True) != path or actual != expected:
        raise SystemExit('Remote binding differs: ' + name)

state = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
rid = 'formal-s20261008-v1'
run = json.loads(state.read_text(encoding='utf-8'))['runs'].get(rid, {})
pid = run.get('pid')
proc = Path('/proc') / str(pid)
live = isinstance(pid, int) and proc.exists() and proc.stat().st_uid == os.getuid()
print('WAYFORMER', json.dumps({'run_identity': rid, 'pid': pid, 'state': run.get('state'),
      'card': run.get('card'), 'same_account_live': live}, sort_keys=True), flush=True)
print('WAYFORMER_EXPECTED', 'formal-s20261008-v1 pid=1040823 state=running card=gpu1 live=true', flush=True)
if not live or (pid, run.get('state'), run.get('card')) != (1040823, 'running', 'gpu1'):
    raise SystemExit('Formal Wayformer differs from Phase A readback')

sys.path.insert(0, str(task))
from trial_guard import resource_free
from trial_guard_r3 import command, require_idle_mig

plan = json.loads((task / 'trial_input_plan.json').read_bytes())
gpu = require_idle_mig(plan['mig_uuid'])
print('GPU0', json.dumps(gpu, sort_keys=True))
print('GPU0_EXPECTED', json.dumps({key: plan[key] for key in ('mig_uuid', 'mig_total_mib', 'gpu0_selected_smi')}, sort_keys=True))
if gpu['nvidia_smi_mig_total_mib'] != plan['mig_total_mib'] or gpu['gpu0_selected_smi'] != plan['gpu0_selected_smi']:
    raise SystemExit('GPU 0 capacity or selected telemetry differs from plan')
observed = command('nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_gpu_memory', '--format=csv,noheader')
print('COMPUTE_ROWS', json.dumps(observed.splitlines()))
if not any(line.partition(',')[0].strip() == 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
           and line.split(',')[1].strip() == str(pid) for line in observed.splitlines()):
    raise SystemExit('Formal Wayformer process is absent from the GPU 1 compute rows')

own = []
ancestors = {os.getpid()}
parent = os.getppid()
while parent > 1 and parent not in ancestors:
    ancestors.add(parent)
    status = (Path('/proc') / str(parent) / 'status').read_text().splitlines()
    parent = int(next(row.split()[1] for row in status if row.startswith('PPid:')))
for entry in Path('/proc').iterdir():
    if not entry.name.isdecimal() or int(entry.name) in ancestors:
        continue
    try:
        if entry.stat().st_uid != os.getuid():
            continue
        cwd = (entry / 'cwd').readlink()
        if cwd == task or task in cwd.parents:
            own.append(int(entry.name))
    except (FileNotFoundError, PermissionError, ProcessLookupError):
        continue
print('TASK_WORKLOAD_PROCESSES', json.dumps(sorted(own)), 'expected=[]')
if own:
    raise SystemExit('A task process is already present')

resources = resource_free()
row = plan['memory']['R1']
print('R1_RESOURCES', json.dumps({**resources, 'shm_bound': row['shared_tensor_bound_bytes'],
      'host_bound': row['ram_tensor_bound_bytes']}, sort_keys=True))
if (2 * row['shared_tensor_bound_bytes'] > resources['shm_free_bytes']
        or 2 * row['ram_tensor_bound_bytes'] > resources['ram_available_bytes']):
    raise SystemExit('R1 shared or host memory envelope exceeds the bound')

sampler = subprocess.run(['nvidia-smi', '-i', '0', '--query-gpu=memory.used', '--format=csv,noheader,nounits'],
                         text=True, capture_output=True, timeout=8)
print('R1_SAMPLER', json.dumps({'status': sampler.returncode, 'stdout': sampler.stdout, 'stderr': sampler.stderr},
      sort_keys=True), flush=True)
print('R1_SAMPLER_EXPECTED', 'status=0 stdout=integer stderr=empty', flush=True)
if sampler.returncode != 0 or not re.fullmatch(r'[0-9]+', sampler.stdout.strip()) or sampler.stderr:
    raise SystemExit('R1 sampler tooling failure before launch')
print('CL722_PHASE_B_INITIAL_PREFLIGHT_PASS')
PY
date -Ins
