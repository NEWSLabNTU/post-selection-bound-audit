#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path

root=Path('/tmp3/thsxw_wf')
work=root/'cl807/r4_s04_a02'
cert=root/'cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02'
read=lambda p:json.loads(p.read_bytes())
runs=read(root/'formal_v3_2/daemon_state.json')['runs']
third=runs['formal-s20261008-v1']
if (third['state'],(third.get('result') or {}).get('completed_epochs'))!=('finished',150):
    raise ValueError('third seed is not finished at 150 epochs')
if any(row['state']=='running' for row in runs.values()):
    raise ValueError('another registered training is running')
if (work/'records/cpu_exec_01/exit.txt').read_text().strip()!='0':
    raise ValueError('CPU exit is not zero')
terminal=read(cert/'terminal.json')
audit=read(cert/'SERIAL_AUDIT.json')
comparison=read(cert/'compare/RECEIPT.json')
access=read(cert/'access_check.json')
if (terminal['status'],terminal['seed'],audit['all_identical'],len(audit['windows']),
    comparison['status'],access['status'],access['comparison'])!=('completed',20261006,True,4,'ready','settled','include'):
    raise ValueError('CL788 final checks do not match the required completed state')
if (work/'records/zero_exec_01').exists():
    raise ValueError('zero stage trace already exists')
entry=work/'bundle/cl807_wayformer_noise_production/code/run_cl807.py'
expected='1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057'
if sha256(entry.read_bytes()).hexdigest()!=expected:
    raise ValueError('approved entry bytes differ')
space=os.statvfs(work)
free=space.f_bavail*space.f_frsize
if free<10**12:
    raise ValueError('task volume below 1 TB')
print('CL807_ZERO_PREFLIGHT',json.dumps(dict(time=datetime.now().astimezone().isoformat(timespec='seconds'),
    third_finished_epochs=150,other_registered_running=0,cpu_exit=0,certificate='completed',
    serial_audit_identical=True,comparison='ready',access='settled',disk_free=free,
    entry_sha256=expected,new_zero_trace=True),sort_keys=True),flush=True)
CL807_PY
