#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
import datetime
import json
import math
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import time

MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
PARENT = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
TRAIN_GPU = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
RUN = 'formal-s20261008-v1'
STATE = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
BASELINE_N = 60
MIN_BYTES = 160_000_000_000

def query(*args):
    p = subprocess.run(['nvidia-smi', *args], text=True, capture_output=True, timeout=10)
    if p.returncode != 0 or p.stderr.strip():
        raise ValueError(f'nvidia-smi status={p.returncode} stdout={p.stdout!r} stderr={p.stderr!r}')
    return p.stdout

now = datetime.datetime.now().astimezone()
smi = query('-L').splitlines()
gpu0 = next(line for line in smi if line.startswith('GPU 0:'))
next_gpu = next(i for i, line in enumerate(smi) if line.startswith('GPU 1:'))
mig_rows = [line for line in smi[1:next_gpu] if 'MIG' in line]
if PARENT not in gpu0 or len(mig_rows) != 1 or MIG not in mig_rows[0] or TRAIN_GPU not in smi[next_gpu]:
    raise ValueError('observed device set differs from pinned GPUs')
active = []
for line in query('--query-compute-apps=gpu_uuid,pid,used_gpu_memory', '--format=csv,noheader').splitlines():
    bits = [b.strip() for b in line.split(',')]
    if len(bits) != 3 or not re.fullmatch(r'(GPU|MIG)-[a-f0-9-]+', bits[0]) or not bits[1].isdigit():
        raise ValueError(f'unknown compute-process row {line!r}')
    active.append(dict(gpu=bits[0], pid=int(bits[1]), memory=bits[2]))
idle = not any(row['gpu'] in (PARENT, MIG) for row in active)
sp = shutil.disk_usage('/tmp3/thsxw_wf')
print('CL788_142', json.dumps(dict(taipei=now.isoformat(), stage_root='/tmp3/thsxw_wf',
          device=Path('/tmp3/thsxw_wf').stat().st_dev, gpu0_mig=MIG, gpu0_idle=idle,
          gpu_apps=active, free_bytes=sp.free, required_work_bytes=MIN_BYTES,
          enough_space=sp.free >= MIN_BYTES), sort_keys=True), flush=True)
run = json.loads(STATE.read_bytes())['runs'][RUN]
lineage = Path('/tmp3/thsxw_wf/train') / RUN / 'RUN_LINEAGE.jsonl'
last = json.loads(lineage.read_bytes().splitlines()[-1])
report = {k: run.get(k) for k in ('state', 'pid', 'card', 'config_sha256', 'result')}
report.update(seed=20261008, last_complete_epoch=last['epoch'])
if run['state'] == 'running':
    if run['card'] != 'gpu1' or not any(row['pid'] == run['pid'] and row['gpu'] == TRAIN_GPU for row in active):
        raise ValueError('the active trainer is not bound to GPU 1 by process readback')
    base = (lineage.parent / 'runs').resolve()
    f = (base / last['run_id'] / 'timing_rank0.jsonl').resolve()
    if base not in f.parents:
        raise ValueError('timing path escaped the running seed')
    with f.open('rb') as stream:
        st = os.fstat(stream.fileno())
        begin = max(0, st.st_size - 131072)
        stream.seek(begin)
        raw = stream.read(st.st_size - begin)
        if begin:
            raw = raw.partition(b'\n')[2]
        if not raw.endswith(b'\n'):
            raw = raw.rsplit(b'\n', 1)[0] + b'\n'
        lines = raw.splitlines(keepends=True)[-BASELINE_N:]
        end = st.st_size
        if st.st_size and not stream.closed:
            stream.seek(st.st_size - 1)
            if stream.read(1) != b'\n':
                stream.seek(begin)
                last_chunk = stream.read(st.st_size - begin)
                end = begin + last_chunk.rfind(b'\n') + 1
    records = [json.loads(line) for line in lines]
    steps = [r['batch_s'] for r in records]
    waits = [r['before_batch_s'] for r in records]
    if len(records) != BASELINE_N or not all(math.isfinite(s) and s > 0 for s in steps):
        raise ValueError('observed batch_s baseline is incomplete')
    if time.time() - st.st_mtime > 60:
        raise ValueError('training timing baseline is stale')
    report.update(timing=str(f), timing_device=st.st_dev, timing_inode=st.st_ino,
                  ending_offset=end, beginning_offset=end - sum(map(len, lines)),
                  training_epoch=records[-1]['epoch'], last_batch_idx=records[-1]['batch_idx'],
                  rows=len(records), batch_s_median=statistics.median(steps),
                  before_batch_s_median=statistics.median(waits),
                  batch_plus_wait_s_median=statistics.median(s+w for s, w in zip(steps, waits)))
elif run['state'] != 'finished':
    raise ValueError(f'unknown training regime: {run["state"]!r}')
print('CL788_142_TRAINING', json.dumps(report, sort_keys=True), flush=True)
CL788_PY
