#!/bin/bash
set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08
date -Is
python3 -IB - <<'PY'
from pathlib import Path
import hashlib,json
for a,b in [(4500,5250),(5250,5858)]:
 p=Path('out/s08_zero/zero/seg_%d_%d'%(a,b))
 d=Path('run_s08/state/zero__08__%d__%d.done'%(a,b))
 print(p,p.is_dir(),d,d.is_file(),flush=True)
 v=p/'SEG_VERIFIED.json'
 if v.is_file():
  t=json.loads(v.read_bytes())
  print('receipt_digest',hashlib.sha256(v.read_bytes()).hexdigest())
  print({k:t.get(k) for k in ('range','seed','set','checkpoint_sha256','verified_utc','R_registered','files','end_receipt','sha256sums_sha256')})
  print('sumlist_matches',hashlib.sha256((p/'SHA256SUMS.txt').read_bytes()).hexdigest()==t['sha256sums_sha256'])
PY
sha256sum pkg/zero_queue.py pkg/verify_zero_seg.py
tail -n 2 run_s08/queue.log
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv
tmux list-panes -a -F '#{session_name} #{pane_dead} #{pane_current_command}'
