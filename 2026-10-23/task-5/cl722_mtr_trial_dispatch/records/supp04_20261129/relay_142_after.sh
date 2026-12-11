set -euo pipefail
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_mtr_trial_20261128
set -C
umask 077
ionice -c 2 -n 7 cat sample1024/0.h5.chunk0 sample1024/0.h5.chunk1 sample1024/0.h5.chunk2 sample1024/0.h5.chunk3 > sample1024/0.h5
ionice -c 2 -n 7 cat sample1024/file_list.pkl.chunk0 > sample1024/file_list.pkl
/usr/bin/python3 -B - '{"run":{"run_identity":"formal-s20261008-v1","pid":1040823,"state":"running","card":"gpu1","config":"/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json","config_sha256":"c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b"},"path":"/tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl","snapshot":{"device":2080,"inode":147861876,"offset":46722236}}' <<'PY'
import json, sys
from pathlib import Path
from trial_guard import active_wayformer
from phase_c_windows import clean_pair, snapshot
start = json.loads(sys.argv[1]); file = Path(start['path']); before = start['snapshot']
assert start['run'] == active_wayformer()
after = snapshot(file)
floor = {'device': 2080, 'inode': 147861876, 'offset': 32336640}
print('SUPP04_RELAY_R7', json.dumps(clean_pair(file, floor, before, after, include_median=True), sort_keys=True))
PY
printf '%s  %s\n' bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8 sample1024/0.h5 | ionice -c 2 -n 7 sha256sum -c -
printf '%s  %s\n' f3ef008b1b0f48c9badf42ed1460cff2c93f42f66d71671c37541fc84f840756 sample1024/file_list.pkl | ionice -c 2 -n 7 sha256sum -c -
