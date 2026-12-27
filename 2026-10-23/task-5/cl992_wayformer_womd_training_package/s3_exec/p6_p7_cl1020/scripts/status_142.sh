#!/usr/bin/env bash
# CL1020-30 step 1 (read-only, 142): seed 06/07/08 state. nvidia-smi first, then the body of read_line_status_142.sh (2d6af51a).
nvidia-smi
# CL992 line status for the 12/29 to-do list (read-only): per seed 06/07/08 the last lineage rows (checkpoint
# times give the epoch pace), end records, GPU0/GPU1 compute processes, and the seed-08 waiter's last events.
set -u
w=/tmp3/thsxw_wf/womd_v1
date -Is
nvidia-smi --query-gpu=index,uuid,mig.mode.current,memory.used --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for s in 06 07 08; do
  echo "== seed $s"
  /usr/bin/python3 -B -I -S - "$w/train/womd-s202610$s-v1" <<'PY'
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
p = root / 'RUN_LINEAGE.jsonl'
if not p.is_file():
    print('LINEAGE_ABSENT', root); raise SystemExit(0)
rows = [json.loads(s) for s in p.read_bytes().splitlines() if s.strip()]
print('ROWS', len(rows), 'KINDS', sorted(set(r.get('kind') for r in rows)))
st = [r for r in rows if r.get('kind') == 'run_start']
for r in st:
    print('RUN_START', json.dumps({k: r.get(k) for k in sorted(r) if k not in ('config', 'env')}, sort_keys=True)[:900])
ck = [r for r in rows if r.get('kind') == 'checkpoint_complete']
print('CHECKPOINTS', len(ck))
for r in ck[:1] + ck[-6:]:
    print('CK', json.dumps(r, sort_keys=True)[:600])
for e in (root / 'run_end_record.json',) + tuple((root / 'runs').glob('*/run_end_record.json')):
    if e.is_file():
        print('END_RECORD', e, e.read_text()[:800])
for f in sorted((root / 'runs').glob('*/step_log_rank0.jsonl')):
    with f.open('rb') as h:
        h.seek(0, 2); n = h.tell(); h.seek(max(0, n - 4000))
        tail = [l for l in h.read().splitlines()[1:] if l.strip()]
    if tail:
        print('LAST_STEP', f.parent.name, tail[-1].decode()[:400])
PY
done
echo "== seed-08 waiter"
tail -n 3 "$w/launch/cl1008_s08_waiter/run_r1/events.jsonl" | cut -c1-300
ls "$w/launch/cl1008_s08_waiter/run_r1"
date -Is
echo "== training source and configs of seed 06 (names and digests only)"
ls -la "$w/configs" /home/thsxw/wf_train/entry
sha256sum "$w"/configs/*.json /home/thsxw/wf_train/entry/*.py
ls -la "$w/train/womd-s20261006-v1" "$w/train/womd-s20261006-v1/checkpoints" | tail -8
