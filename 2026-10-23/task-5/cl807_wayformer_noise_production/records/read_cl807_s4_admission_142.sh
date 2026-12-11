#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from subprocess import check_output

ROOT = Path('/tmp3/thsxw_wf')
THIRD = 'formal-s20261008-v1'
PREVIOUS_PID = 1040823
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
PARENT = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
SEED_DIR = ROOT / 'cl788/full02_20261130_r6/seed_20261006'
OLD_CERT = SEED_DIR / 'certificate_r7_a01'
NEW_WORK = ROOT / 'cl807/r4_s04_a02'


def read(path):
    return json.loads(path.read_bytes())


def proc_cmd(pid):
    try:
        return (Path('/proc') / str(pid) / 'cmdline').read_bytes()
    except FileNotFoundError:
        return b''


def record(prefix, **doc):
    print(prefix, json.dumps(doc, sort_keys=True), flush=True)


runs = read(ROOT/'formal_v3_2/daemon_state.json')['runs']
state = runs[THIRD]
result = state.get('result') or {}
lineage = ROOT / 'train' / THIRD / 'RUN_LINEAGE.jsonl'
raw = lineage.read_bytes()
if not raw.endswith(b'\n'):
    raw = raw[:raw.rfind(b'\n')+1]
rows = raw.splitlines()
last = json.loads(rows[-1])
reported_pid = state.get('pid')
train_pids = sorted({PREVIOUS_PID, *([reported_pid] if isinstance(reported_pid,int) else [])})
live = [pid for pid in train_pids if b'/home/thsxw/wf_train/entry/train_entry.py' in proc_cmd(pid)]
other_registered_active = []
for name, row in sorted(runs.items()):
    if name == THIRD:
        continue
    pid = row.get('pid')
    active_process = isinstance(pid, int) and b'/home/thsxw/wf_train/entry/train_entry.py' in proc_cmd(pid)
    if row['state'] == 'running' or active_process:
        other_registered_active.append(dict(run=name, state=row['state'], pid=pid, active_process=active_process))

apps_raw = check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory',
                        '--format=csv,noheader,nounits'], text=True)
apps = []
for row in apps_raw.splitlines():
    if not row.strip():
        continue
    gpu, pid, memory = [part.strip() for part in row.split(',')]
    apps.append(dict(gpu_uuid=gpu, pid=int(pid), used_mib=memory))
on_card = [app for app in apps if app['gpu_uuid'] in (MIG, PARENT)]
third_on_gpu = [app for app in apps if app['pid'] in train_pids and app['pid'] in live]
vfs = os.statvfs('/tmp3')
free = vfs.f_bavail*vfs.f_frsize
finished = state['state'] == 'finished' and result.get('completed_epochs') == 150
record('CL807_S4_ADMISSION', time=datetime.now().astimezone().isoformat(timespec='seconds'),
       state=state['state'], completed_epochs=result.get('completed_epochs'), finished_and_150=finished,
       lineage_last_epoch=last['epoch'], lineage_run_id=last['run_id'], daemon_pid=reported_pid,
       checked_training_pids=train_pids, training_signature_live=live, training_gpu_processes=third_on_gpu,
       other_registered_active=other_registered_active, registered_runs=len(runs),
       available_bytes=free, cpu_floor_bytes=10**12, certificate_floor_bytes=160*10**9,
       mig_bound=MIG, same_card_processes=on_card, compute_apps=apps,
       four_checks_pass=finished and not live and not other_registered_active and free>=10**12)

terminal_bytes = (OLD_CERT/'terminal.json').read_bytes()
launch = read(OLD_CERT/'launch.json')
terminal = json.loads(terminal_bytes)
ledger = OLD_CERT/'ledger'
receipts = {p.stem for p in ledger.iterdir() if re.fullmatch(r'[a-f0-9]{64}\.json',p.name)}
shards = {p.stem for p in ledger.iterdir() if re.fullmatch(r'[a-f0-9]{64}\.npz',p.name)}
attempts = sorted(p.name for p in SEED_DIR.iterdir() if p.is_dir() and re.fullmatch(r'certificate_r7_a[0-9]+',p.name))
record('CL807_S4_ATTEMPTS', cpu_new=str(NEW_WORK), cpu_new_exists=NEW_WORK.exists(),
       certificate_attempts=attempts, certificate_current_state=terminal['status'],
       certificate_terminal_sha256=sha256(terminal_bytes).hexdigest(), certificate_receipts=len(receipts),
       certificate_matching=len(shards&receipts), certificate_uncommitted=len(shards-receipts),
       certificate_a01_pid=launch['pid'],
       certificate_a01_live=b'run_full_ledger02_r7.py' in proc_cmd(launch['pid']),
       certificate_a01_plan_sha256=sha256((OLD_CERT/'PLAN.json').read_bytes()).hexdigest())
CL807_PY
