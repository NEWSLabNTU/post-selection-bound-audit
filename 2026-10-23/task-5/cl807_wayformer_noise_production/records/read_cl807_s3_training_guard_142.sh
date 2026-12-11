#!/usr/bin/env bash
set -eu
exec /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -I -S -B - <<'CL807_PY'
from bisect import bisect_left, insort
from datetime import datetime
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import median
import time

ROOT = Path('/tmp3/thsxw_wf')
CUTOFF = datetime.fromisoformat('2026-11-30T21:33:12+08:00')
N = 60
MAX_RATIO = 1.10
PREVIOUS_END = 74791878
PREVIOUS_MTIME = 1796045611.0525072
SOURCE = ROOT / 'train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl'
TRAINER = ROOT / 'formal_v3_2/daemon_state.json'
TRACE = ROOT / 'cl807/r4_20261130_a01/records/cpu_exec_01'


def observed(tag, value):
    print(tag, json.dumps(value, sort_keys=True), flush=True)


def local(ts):
    return datetime.fromtimestamp(ts).astimezone().isoformat(timespec='milliseconds')


def read_rows(handle, start, stop):
    handle.seek(start)
    offset = start
    seen = []
    for i, row in enumerate(handle.read(stop-start).splitlines(keepends=True)):
        current = offset
        offset += len(row)
        if i == 0:
            continue
        if not row.endswith(b'\n'):
            break
        doc = json.loads(row)
        dt = doc['batch_s']
        if not (math.isfinite(dt) and dt > 0 and math.isfinite(doc['end_s'])):
            raise ValueError('expected positive duration and finite monotonic end')
        seen.append((doc['end_s'], dt, current, offset, doc['epoch'], doc['batch_idx']))
    return seen


def sample(rows, offset, seconds=None):
    a, b = rows[0], rows[-1]
    return dict(rows=len(rows), median_batch_s=median(r[1] for r in rows) if seconds is None else seconds,
                first_time=local(a[0]+offset), last_time=local(b[0]+offset),
                first_epoch=a[4], first_batch=a[5], last_epoch=b[4], last_batch=b[5],
                begin_offset=a[2], end_offset=b[3])


def rolling(rows):
    ranked = []
    for i, row in enumerate(rows):
        if i >= N:
            leaving = rows[i-N][1]
            ranked.pop(bisect_left(ranked, leaving))
        insort(ranked, row[1])
        if len(ranked) == N:
            yield i, (ranked[29]+ranked[30])/2


writer = Path('/home/thsxw/wf_train/entry/train_entry.py')
for number, line in enumerate(writer.read_text(encoding='utf-8').splitlines(), 1):
    if any(word in line for word in ('timing_rank0', "'end_s'", '"end_s"', 'perf_counter')):
        print('CL807_S3_TRAIN_WRITER', number, line.strip(), flush=True)

state = json.loads(TRAINER.read_bytes())['runs']['formal-s20261008-v1']
if state['state'] == 'finished':
    if (state.get('result') or {}).get('completed_epochs') != 150:
        raise ValueError('reported completion differs from the registered 150 epochs')
elif (state['state'], state.get('pid'), state.get('card')) != ('running', 1040823, 'gpu1'):
    raise ValueError('training process or admitted device changed')
with SOURCE.open('rb') as handle:
    st = SOURCE.stat()
    if (st.st_dev, st.st_ino) != (2080, 147861876):
        raise ValueError('training timing inode changed')
    if st.st_size <= PREVIOUS_END:
        raise ValueError('training timing file lacks the bound saved interval')
    rows = read_rows(handle, PREVIOUS_END-32768, st.st_size)
wall_before = time.time()
monotonic = time.monotonic()
wall_after = time.time()
wall_offset = (wall_before+wall_after)/2-monotonic
monotonic_ends = [r[0] for r in rows]
if any(b <= a for a, b in zip(monotonic_ends, monotonic_ends[1:])):
    raise ValueError('training end times do not increase within the bound run')
old = [r for r in rows if r[3] == PREVIOUS_END]
if len(old) != 1:
    raise ValueError('expected one row ending at the saved timing offset')
anchor_offset = PREVIOUS_MTIME-old[0][0]
tail_offset = st.st_mtime-rows[-1][0]
calibration = max(abs(anchor_offset-wall_offset), abs(tail_offset-wall_offset))
if calibration > .075:
    raise ValueError(f'wall and monotonic calibration disagree by {calibration:.6f} s')
margin = .075
bound = CUTOFF.timestamp()-wall_offset
before = [r for r in rows if r[0] < bound-margin]
after = [r for r in rows if r[0] >= bound+margin]
ambiguous = [r for r in rows if bound-margin <= r[0] < bound+margin]
if len(before) < N or len(after) < N:
    raise ValueError('expected 60 complete samples strictly on each side of launch')
baseline = sample(before[-N:], wall_offset)
start = sample(after[:N], wall_offset)
latest = sample(after[-N:], wall_offset)
maximum = max(rolling(after), key=lambda x: x[1])
index, seconds = maximum
peak = sample(after[index-N+1:index+1], wall_offset, seconds)
base = baseline['median_batch_s']
for item in (start, latest, peak):
    item['ratio'] = item['median_batch_s']/base
    item['guard_exceeded'] = item['ratio'] > MAX_RATIO
fresh = wall_after-st.st_mtime
if state['state'] == 'running' and not 0 <= fresh <= 60:
    raise ValueError('training timing stream is not fresh')
terminal = TRACE / 'exit.txt'
terminal_code = terminal.read_text(encoding='ascii').strip() if terminal.is_file() else None
for label, item in (('BASELINE', baseline), ('FIRST_POST', start), ('LATEST', latest), ('PEAK', peak)):
    observed('CL807_S3_GUARD_'+label, item)
observed('CL807_S3_GUARD_RESULT', dict(time=local(wall_after), training=state['state'],
    cutoff=CUTOFF.isoformat(), source=str(SOURCE), dev=st.st_dev, inode=st.st_ino,
    wall_minus_monotonic=wall_offset, previous_mtime_minus_end=anchor_offset,
    current_mtime_minus_end=tail_offset, calibration_residual_s=calibration, ambiguity_margin_s=margin,
    excluded_rows=len(ambiguous), after_rows=len(after), full_windows=len(after)-N+1,
    threshold_ratio=MAX_RATIO, threshold_s=base*MAX_RATIO, peak_exceeded=peak['guard_exceeded'],
    latest_exceeded=latest['guard_exceeded'], fresh_seconds=fresh, cpu_terminal_code=terminal_code))
if terminal_code is not None:
    for name in ('stdout.txt', 'stderr.txt', 'exit.txt'):
        path = TRACE / name
        with path.open('rb') as handle:
            digest = sha256()
            for chunk in iter(lambda: handle.read(1 << 20), b''):
                digest.update(chunk)
        observed('CL807_S3_CPU_TERMINAL_FILE', dict(name=name, sha256=digest.hexdigest(), bytes=path.stat().st_size))
CL807_PY
