#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
from pathlib import Path
from statistics import median
import time

root = Path('/tmp3/thsxw_wf')
program = root / 'cl788/full02_20261130_r6/bundle_r7/run_full_ledger02_r7.py'
for n, line in enumerate(program.read_text(encoding='utf-8').splitlines(), 1):
    if any(word in line for word in ('gpu_receipt', 'terminal.json', 'PLAN.json', 'training_watch', 'prior_for', 'ParallelGuard')):
        print('CL788_CERT_DRIVER', n, line.strip(), flush=True)

trainer = Path('/proc/1040823')
argv = (trainer / 'cmdline').read_bytes().split(b'\0')
python = [x.decode() for x in argv if x.endswith(b'.py')]
print('CL807_S3_TRAIN_SOURCE', json.dumps(dict(now=datetime.now().astimezone().isoformat(),
      wall=time.time(), monotonic=time.monotonic(), program=python, cwd=str((trainer/'cwd').resolve())), sort_keys=True))

source = root / 'train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl'
with source.open('rb') as file:
    state = source.stat()
    if (state.st_dev,state.st_ino) != (2080,147861876):
        raise ValueError('training timing source identity changed')
    for name, end in (('old_cpu_anchor', 74791878), ('tail', state.st_size)):
        start = end - 32768
        file.seek(start)
        rows = file.read(32768).split(b'\n')
        if len(rows) < 62:
            raise ValueError('expected more than 60 complete rows in the timing sample')
        rows = rows[1:-1]
        timing = [json.loads(row) for row in rows if row]
        cut = timing[-60:]
        print('CL807_S3_TIMING_SAMPLE', json.dumps(dict(which=name,
              mtime=datetime.fromtimestamp(state.st_mtime).astimezone().isoformat(),
              offset=end, median_batch_s=median(x['batch_s'] for x in cut),
              first=cut[0], before_last=cut[-2], last=cut[-1]), sort_keys=True))
CL807_PY
