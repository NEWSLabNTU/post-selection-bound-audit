#!/usr/bin/env bash
set -eu
date -Is
w=/tmp3/thsxw_wf/womd_v1
work="$w/launch/formal-s07-v1"
root="$w/train/womd-s20261007-v1"
if test ! -r "$work/pid.txt"; then echo WOMD07_NO_SUBMISSION; exit 0; fi
pid="$(cat "$work/pid.txt")"
ps -p "$pid" -o pid=,stat=,etimes=,args= || true
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -B -I -S - "$root" <<'PY'
import json,sys
from collections import deque
from pathlib import Path
root=Path(sys.argv[1])
path=root/'RUN_LINEAGE.jsonl'
if not path.is_file():
    print('WOMD07_RUN_START_PENDING')
    raise SystemExit(0)
with path.open('rb') as f: rows=[json.loads(s) for s in f if s.endswith(b'\n')]
a=[r for r in rows if r.get('kind')=='run_start']
if not a:
    print('WOMD07_RUN_START_PENDING')
    raise SystemExit(0)
start,=a
assert start['root_id']=='womd-s20261007-v1' and start['mode']=='train'
assert start['manifest_sha256']=='53c1903bcff8a4e7bd429662af619e64e5ef9a168c2ce36f885bbb2d4d2f5f54'
print('WOMD07_SAME_SEED_MANIFEST_PASS',start['run_id'])
run=root/'runs'/start['run_id']
f=run/'step_log_rank0.jsonl'
if f.is_file():
    with f.open('rb') as h: last=[json.loads(l) for l in deque(h,maxlen=2) if l.endswith(b'\n')]
    if last:
        print('WOMD07_LAST_STEP', {k:last[-1][k] for k in ('epoch','batch_idx','global_step')})
ck=[{k:r.get(k) for k in ('epoch','global_step')} for r in rows if r.get('kind')=='checkpoint_complete']
if ck: print('WOMD07_LAST_CHECKPOINT',ck[-1])
for end in (run/'run_end_record.json',root/'run_end_record.json'):
    if end.is_file():
        print('WOMD07_END_RECORD',end.read_text())
        break
PY
tail -c 2600 "$work/stdout.txt" | tail -8
tail -c 1600 "$work/stderr.txt" | tail -8

