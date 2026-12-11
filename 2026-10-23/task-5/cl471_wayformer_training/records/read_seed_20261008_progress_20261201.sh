#!/usr/bin/env bash
set -eu
exec /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -I -S -B - <<'WAYFORMER_PY'
from collections import defaultdict
from datetime import datetime, timedelta
import json
import math
import os
from pathlib import Path
import re
from statistics import median
import time

ROOT = Path('/tmp3/thsxw_wf')
RUN_NAME = 'formal-s20261008-v1'
TRAIN = ROOT / 'train' / RUN_NAME
TARGET_EPOCHS = 150
BATCHES = 5515


def emit(tag, **data):
    print(tag, json.dumps(data, sort_keys=True), flush=True)


def complete_rows(path, budget):
    with path.open('rb') as handle:
        state = os.fstat(handle.fileno())
        start = max(0, state.st_size - budget)
        if start:
            handle.seek(start - 1)
            aligned = handle.read(1) == b'\n'
        else:
            aligned = True
        data = handle.read(state.st_size - start)
    if not aligned:
        data = data.partition(b'\n')[2]
    if not data.endswith(b'\n'):
        data = data[:data.rfind(b'\n')+1]
    return [json.loads(row) for row in data.splitlines() if row], state


run = json.loads((ROOT / 'formal_v3_2/daemon_state.json').read_bytes())['runs'][RUN_NAME]
lineage, lineage_stat = complete_rows(TRAIN / 'RUN_LINEAGE.jsonl', 1 << 20)
lineage = [row for row in lineage if 'run_id' in row and 'epoch' in row]
if not lineage:
    raise ValueError('expected at least one completed epoch lineage row')
tail = lineage[-1]
run_id = tail['run_id']
if not re.fullmatch(r'[0-9a-f]{32}', run_id):
    raise ValueError('unexpected run identifier in the third-seed lineage')
result = run.get('result') or {}
emit('WF_SEED_08_STATE', seed=20261008, observed=datetime.now().astimezone().isoformat(timespec='seconds'),
     state=run['state'], pid=run.get('pid'), card=run.get('card'), run_id=run_id,
     lineage_epochs=[row['epoch'] for row in lineage[-6:]],
     lineage_last_mtime=datetime.fromtimestamp(lineage_stat.st_mtime).astimezone().isoformat(timespec='seconds'),
     finished_epochs=result.get('completed_epochs'))

if run['state'] == 'finished':
    if result.get('completed_epochs') != TARGET_EPOCHS:
        raise ValueError('daemon completion does not match the registered epoch target')
    raise SystemExit(0)

timing = (TRAIN / 'runs' / run_id / 'timing_rank0.jsonl').resolve()
if timing.parent.parent != (TRAIN/'runs').resolve():
    raise ValueError('timing file resolved outside the registered run')
rows, state = complete_rows(timing, 8 << 20)
rows_by_epoch = defaultdict(list)
for row in rows:
    rows_by_epoch[row['epoch']].append(row)
current = rows[-1]
if not 1 <= current['epoch'] <= TARGET_EPOCHS or not 0 <= current['batch_idx'] < BATCHES:
    raise ValueError('current progress does not match the epoch or batch scope')

def is_full(group):
    return len(group) == BATCHES and all(x['batch_idx'] == i for i, x in enumerate(group))


complete = [epoch for epoch in sorted(rows_by_epoch) if is_full(rows_by_epoch[epoch])]
last_full = complete[-1] if complete else None
current_rows = rows_by_epoch[current['epoch']]
if not all(x['batch_idx'] == i for i, x in enumerate(current_rows)):
    raise ValueError('current epoch timing rows are not contiguous starting with batch 0')
expected_full = current['epoch'] if len(current_rows) == BATCHES else current['epoch'] - 1
if last_full != expected_full or tail['epoch'] not in (expected_full, expected_full-1):
    raise ValueError(f'lineage, completed timing epochs and current epoch differ: lineage={tail["epoch"]}, '
                     f'timing_full={last_full}, timing_current={current["epoch"]}')

durations = [
    (b, rows_by_epoch[b][-1]['end_s'] - rows_by_epoch[a][-1]['end_s'])
    for a, b in zip(complete, complete[1:]) if b == a + 1
][-5:]
if not durations or any(not math.isfinite(s) or s <= 0 for _, s in durations):
    raise ValueError('no usable consecutive completed-epoch timing intervals')
speed = [x['batch_s'] for x in rows[-1000:]]
if not speed or any(not math.isfinite(s) or s <= 0 for s in speed):
    raise ValueError('recent training timing rows include invalid durations')
when = datetime.now().astimezone()
freshness = time.time() - state.st_mtime
done = (current['epoch'] - 1)*BATCHES + current['batch_idx'] + 1
remaining = TARGET_EPOCHS*BATCHES - done
periods = [s for _, s in durations]
period = median(periods)
eta = when + timedelta(seconds=remaining/BATCHES*period)
emit('WF_SEED_08_PROGRESS', observed=when.isoformat(timespec='seconds'),
     latest_complete_timing_epoch=last_full, latest_lineage_epoch=tail['epoch'],
     active_epoch=current['epoch'], active_epoch_batches=current['batch_idx']+1, batches_per_epoch=BATCHES,
     total_epochs=TARGET_EPOCHS, done_batches=done, remaining_batches=remaining,
     sample_batches=len(speed), mean_batch_s=math.fsum(speed)/len(speed), median_batch_s=median(speed),
     epoch_intervals=[dict(ended_epoch=e, wall_s=s) for e,s in durations],
     median_epoch_wall_s=period, age_s=freshness,
     eta=eta.isoformat(timespec='minutes') if run['state']=='running' and freshness<=60 else None,
     eta_low=(when+timedelta(seconds=remaining/BATCHES*min(periods))).isoformat(timespec='minutes'),
     eta_high=(when+timedelta(seconds=remaining/BATCHES*max(periods))).isoformat(timespec='minutes'))
WAYFORMER_PY
