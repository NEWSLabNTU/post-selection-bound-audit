#!/usr/bin/env bash
set -eu
nvidia-smi -L
date -Iseconds
df -B1 /tmp3
trace='/tmp3/thsxw_wf/cl807/r4_20261130_a01/records/cpu_exec_01'
if test -f "$trace/exit.txt"; then
    printf 'CL807_CPU_EXIT %s\n' "$(cat "$trace/exit.txt")"
    sha256sum "$trace/stdout.txt" "$trace/stderr.txt"
else
    ps -p 1580063,1580064 -o pid=,ppid=,stat=,lstart=,etimes=,nice=,pcpu=,psr=
fi
tail -n 3 "$trace/stdout.txt"
tail -n 8 "$trace/stderr.txt"
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

root = Path('/tmp3/thsxw_wf')
cert = root / 'cl788/full02_20261130_r6/seed_20261006/certificate_r7_a01'
for name in ('terminal.json', 'launch.json'):
    path = cert / name
    raw = path.read_bytes()
    doc = json.loads(raw)
    report = dict(path=str(path), sha256=sha256(raw).hexdigest(), bytes=len(raw), record=doc)
    print('CL788_CERT_STOP_RECORD', json.dumps(report, sort_keys=True), flush=True)

train = json.loads((root / 'formal_v3_2/daemon_state.json').read_bytes())['runs']['formal-s20261008-v1']
print('CL807_S3_TRAIN', json.dumps({k: train.get(k) for k in ('state', 'pid', 'card')}, sort_keys=True))
source = root / 'train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl'
with source.open('rb') as stream:
    meta = source.stat()
    if (meta.st_dev, meta.st_ino) != (2080, 147861876):
        raise ValueError('bound timing identity has changed')
    end = 74791878
    stream.seek(end - 16384)
    seen = stream.read(16384).splitlines()[1:]
    if not seen or len(seen) < 60:
        raise ValueError('baseline anchor lacks the surrounding timing rows')
    stream.seek(end - 1)
    if stream.read(1) != b'\n':
        raise ValueError('baseline anchor splits a timing row')
sample = json.loads(seen[-1])
sample_clock = {k: v for k,v in sample.items() if any(t in k.lower() for t in ('time', 'date', 'stamp', 'ts'))}
print('CL807_S3_TIMING_SOURCE', json.dumps(dict(path=str(source), inode=meta.st_ino, device=meta.st_dev,
      keys=sorted(sample), clock_fields=sample_clock, epoch=sample.get('epoch'), batch_idx=sample.get('batch_idx'),
      batch_s=sample.get('batch_s'), bytes=meta.st_size, anchor=end,
      observation=datetime.now().astimezone().isoformat(timespec='seconds')), sort_keys=True))
CL807_PY
