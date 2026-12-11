set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
timeout 45s /usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

task = Path.cwd()
files = {
    'RELEASE_CL722_PHASE_B_20261129_r3.md': 'c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1',
    'trial_formal_config.py': 'd1fef081d65774da5231b6ca1c81337106a4fa3ea611a522aaab6d83b0f83e3c',
    'trial_train_r5.py': '4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a',
    'trial_run_r5.py': '9c8354e3d7264f1d240ab40ed11f123167b49b8190f9d558d6a594c0ec2e5bc8',
    'trial_segment_r5.sh': 'ee8da9b369aa438dafa4a82b5940ef506eb34ae8289ec5c091bf9201fa53300e',
    'trial_phase_b_r4_to_r5_20261129.diff': '18a9b9bcef31cc54839c336a62ee50f0f7b5d2fd92a1150bc2503febfa5bce07',
    'check_phase_b_lambda_lr_r5.py': '6e10c89610138cbd53e976cd7001f2a5bea8983b344c095840ab2078c00dcd7a',
    'TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md': 'a103251e91aec76c2b311ee566882cdd8b127dd799e2d9f464a4279d2a1a9b0d',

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

segment = 'R2r5'
previous = 'R1r5'
post = False
terminal = task / f'trial_{segment}_terminal.txt'
result_dir = task / f'trial_{segment.lower()}'
if not post:
    if previous is not None:
        prior = task / f'trial_{previous}_terminal.txt'
        record = prior.read_text(encoding='ascii').strip()
        print('PREVIOUS_TERMINAL', prior.name, record, 'expected rc=0')
        if not record.endswith(' rc=0'):
            raise SystemExit('Previous segment has no successful terminal status')
    for candidate in (terminal, result_dir, *(task / f'trial_{segment}_{name}.log'
                         for name in ('stdout', 'stderr', 'session'))):
        if candidate.exists() or candidate.is_symlink():
            raise SystemExit('Label is already used: ' + str(candidate))
    resources = resource_free()
    row = plan['memory'].get(segment[:2])
    if row is not None:
        print('MEMORY_ENVELOPE', json.dumps({**resources, 'shm_bound': row['shared_tensor_bound_bytes'],
              'host_bound': row['ram_tensor_bound_bytes']}, sort_keys=True))
        if (2 * row['shared_tensor_bound_bytes'] > resources['shm_free_bytes']
                or 2 * row['ram_tensor_bound_bytes'] > resources['ram_available_bytes']):
            raise SystemExit('Shared or host memory envelope exceeds the bound')
        import shutil
        fincore = shutil.which('fincore')
        if fincore is None:
            print('PAGE_CACHE_UNAVAILABLE fincore not installed')
        else:
            reading = subprocess.run([fincore, '--bytes', '--noheadings', '--raw', '--output',
                                      'RES,SIZE,PAGES', str(task / '0.h5')],
                                     text=True, capture_output=True, timeout=12)
            print('PAGE_CACHE_RAW', json.dumps({'status': reading.returncode, 'stdout': reading.stdout,
                  'stderr': reading.stderr}, sort_keys=True))
            truth = re.fullmatch(r'\s*([0-9]+)\s+([0-9]+)\s+([0-9]+)\s*', reading.stdout)
            if reading.returncode == 0 and not reading.stderr and truth is not None:
                cached, size, pages = map(int, truth.groups())
                print('PAGE_CACHE', json.dumps({'resident_bytes': cached, 'file_bytes': size,
                      'pages': pages, 'resident_fraction': min(cached, size) / size}, sort_keys=True))
            else:
                print('PAGE_CACHE_UNAVAILABLE fincore did not return a usable residency reading')
else:
    if not terminal.is_file():
        raise SystemExit('Terminal file has not appeared')
    for path in (terminal, *(task / f'trial_{segment}_{suffix}.log'
                  for suffix in ('stdout', 'stderr', 'session')),
                 *(result_dir / name for name in ('before.json', 'after.json', 'trial_result.json',
                                                  'r7_wayformer_timing.json'))):
        if not path.is_file():
            print('MISSING', path.relative_to(task))
            continue
        raw = path.read_bytes()
        print('ARTIFACT', path.relative_to(task), len(raw), hashlib.sha256(raw).hexdigest())
        if path == terminal or path.suffix == '.json':
            print('CONTENT', path.relative_to(task), raw.decode('utf-8').strip())
        elif not terminal.read_text(encoding='ascii').strip().endswith(' rc=0'):
            print('LOG_TAIL', path.relative_to(task), raw.decode('utf-8', errors='replace')[-4500:])
print('CL722_PHASE_B_READBACK_PASS', segment, 'post' if post else 'pre')
PY
date -Ins
