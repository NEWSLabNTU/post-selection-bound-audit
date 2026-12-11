#!/usr/bin/env bash
# CL807 seed 08, dispatch 46d78c38 section 6 item 1 (training-control binding to the MTR run current at release time).
# Owner ruling 2026-12-07 93c75970 extends 8df8ccb8 item 2 to seed 08: a read-only query of the MTR process for the new 08 MTR binding.
# Reads, writes nothing:
# - the MTR process on GPU 1, taken from the nvidia-smi pid on GPU-548f003a: its /proc cmdline and start ticks;
# - its config path, --config-sha256 argument and producer path, from the command line (the config and producer files
#   lie outside the dispatch's MTR READ path, the run folder, and are not opened; the PC builder takes the producer digest
#   from seed 07's binding only if this is the same process instance);
# - the run lineage's last run_start row; the timing file's device and inode; whether run_end_record.json exists;
# - one 60-step timing window, taken with the registered guard kernels (timing_window and WINDOW_ROWS from the 08
#   bundle's gpu_rehearsal_r4.py, digest dcb15f83 checked), as cl807_mtr_record_r4.capture() takes it.
# Prints one CL807_S08_MTR_IDENTITY JSON line. No MTR checkpoint is opened.
set -u
echo "=== date"; date -Iseconds
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
/usr/bin/python3 -I -S -B - <<'CL807_PY'
import ast
from datetime import datetime
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import statistics
import subprocess
import time

GUARD = Path('/tmp3/thsxw_wf/cl807/s08_gates_r1/bundle/cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py')
GUARD_SHA = 'dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a'
GPU1 = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
RUN_DIR = Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002')


def kernels():
    raw = GUARD.read_bytes()
    if sha256(raw).hexdigest() != GUARD_SHA:
        raise ValueError('registered guard source differs')
    constants = {'MIG_UUID', 'MIG_PARENT', 'TRAIN_UUID', 'WINDOW_ROWS', 'POLL_SECONDS', 'EXCESS_RATIO'}
    functions = {'timing_window', 'guard_decision', 'gpu0_admission'}
    selected = []
    for node in ast.parse(raw).body:
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            selected.append(node)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in constants:
            selected.append(node)
    if len(selected) != len(constants) + len(functions):
        raise ValueError('registered guard definitions missing')
    env = dict(Path=Path, os=os, json=json, math=math, statistics=statistics, re=__import__('re'))
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(GUARD), 'exec'), env)
    return env


apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'], text=True)
rows = [tuple(s.strip() for s in r.split(',')) for r in apps.splitlines() if r.strip()]
pids = [p for g, p in rows if g == GPU1]
if len(pids) != 1:
    raise ValueError(f'expected one compute app on GPU 1, found {pids}')
pid = pids[0]
proc = Path('/proc') / pid
command = [v.decode() for v in (proc / 'cmdline').read_bytes().split(b'\0')[:-1]]
ticks = (proc / 'stat').read_text().split(') ', 1)[1].split()[19]
config_path = command[command.index('--config') + 1]
config_arg = command[command.index('--config-sha256') + 1]
producer = command[2]
# The config and producer files lie outside the dispatch's MTR READ path (the run folder only); they are not opened here.
lineage_path = RUN_DIR / 'RUN_LINEAGE.jsonl'
starts = [json.loads(r) for r in lineage_path.read_bytes().splitlines() if r.strip()]
starts = [r for r in starts if r.get('kind') == 'run_start']
last = starts[-1]
run_id = last['run_id']
timing = RUN_DIR / 'runs' / run_id / 'timing_rank0.jsonl'
if timing.resolve() != timing:
    raise ValueError('MTR timing path changed resolution')
st = os.stat(timing)
k = kernels()
sample = k['timing_window'](timing, (st.st_dev, st.st_ino))
age = time.time() - sample['source_mtime']
if sample['rows'] != k['WINDOW_ROWS'] or age > 60:
    raise ValueError('MTR timing window is not a fresh registered 60-step window')
out = dict(at=datetime.now().astimezone().isoformat(timespec='seconds'), pid=int(pid), pid_start_ticks=ticks, command=command,
           config_path=config_path, config_sha256_argument=config_arg, producer=producer, gpu_uuid=GPU1,
           output=str(RUN_DIR), lineage_path=str(lineage_path), run_id=run_id, run_start_identity=last,
           timing_path=str(timing), timing_device=st.st_dev, timing_inode=st.st_ino,
           run_end_record=(RUN_DIR / 'runs' / run_id / 'run_end_record.json').is_file(),
           registered_comparison_sha256=GUARD_SHA, baseline=sample, baseline_age_s=age, window_rows=k['WINDOW_ROWS'])
print('CL807_S08_MTR_IDENTITY', json.dumps(out, sort_keys=True, ensure_ascii=True), flush=True)
CL807_PY
