#!/usr/bin/env bash
set -eu
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import check_output

root = Path('/tmp3/thsxw_wf')
wave = root / 'cl807/r4_s04_a02'
ledger_root = root / 'cl788/full02_20261130_r6'
cert = ledger_root / 'seed_20261006'
old = cert/'certificate_r7_a01'
new = cert/'certificate_r7_a02'
mig = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
gpu = 'GPU-d675772b-2b14-5155-8855-14786b425f58'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_bytes())


def bound(path, expected):
    data = path.read_bytes()
    observed = sha256(data).hexdigest()
    need(observed == expected, f'{path}: observed {observed}, expected {expected}')
    return data


def active_training(pid):
    try:
        return b'/home/thsxw/wf_train/entry/train_entry.py' in (Path('/proc')/str(pid)/'cmdline').read_bytes()
    except FileNotFoundError:
        return False


runs = read_json(root/'formal_v3_2/daemon_state.json')['runs']
third = runs['formal-s20261008-v1']
need((third['state'], (third.get('result') or {}).get('completed_epochs')) == ('finished',150),
     'Supplement 04 requires normal finish and 150 completed epochs')
pids = {1040823, *(row['pid'] for row in runs.values() if isinstance(row.get('pid'), int))}
need(not any(active_training(pid) for pid in pids) and not any(row['state'] == 'running' for row in runs.values()),
     'one of the registered training processes is still active')
free = os.statvfs('/tmp3')
available = free.f_bavail*free.f_frsize
need(available >= 10**12, 'shared task volume is below the CL807 1 TB floor')
apps = check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'], text=True)
need(not any(x.split(',')[0].strip() in (mig,gpu) for x in apps.splitlines()), 'the bound certificate card is busy')
need(not new.exists(), 'the new CL788 a02 attempt path exists')
need(not (wave/'records/cpu_exec_01').exists(), 'the new CL807 CPU trace path exists')
bound(wave/'WAVE.json', '7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1')
bound(wave/'bundle/cl807_wayformer_noise_production/code/run_cl807.py',
      '1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057')
bound(ledger_root/'bundle_r7/run_full_ledger02_r7.py',
      '6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d')
bound(ledger_root/'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt',
      'e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4')
terminal = json.loads(bound(old/'terminal.json', 'f58ce275f30aef609d0e230237fbd0f2bd42839bd378eeacf6cf6e71a987018c'))
need(terminal['status']=='stopped' and terminal['seed']==20261006, 'old certificate identity differs')
bound(old/'PLAN.json', '9d0a596db2e617fcfbafcc1023dfae2807785862a84ab84bcfece99bec34a63d')
bound(old/'ledger/HEADER.json','e4426dc35d4768c9a0620b637314658c2ddc45719b5e4c741176a564caf10ae2')
previous = tuple(p for p in (old/'ledger').glob('*.json')
                 if len(p.stem)==64 and all(ch in '0123456789abcdef' for ch in p.stem))
need(len(previous)==818 and all(p.with_suffix('.npz').is_file() for p in previous),
     'the 818 verified resume windows are no longer present in scope')
print('CL788_S4_SPAWN_ADMISSION', json.dumps(dict(time=datetime.now().astimezone().isoformat(timespec='seconds'),
      finished_epochs=150, registered_running=0, available=available, prior_windows=len(previous),
      cuda_visible=mig, original_attempt='a01', attempt='a02'), sort_keys=True), flush=True)
CL788_PY
root='/tmp3/thsxw_wf/cl788/full02_20261130_r6'
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export PYTHONDONTWRITEBYTECODE=1
exec /home/thsxw/cl464/venv310/bin/python -B "$root/bundle_r7/run_full_ledger02_r7.py" launch 20261006 a02 \
    e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4 --workers 8 --previous a01
