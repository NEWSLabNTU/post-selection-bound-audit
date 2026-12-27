# read-only, seed 08: files of its run folder, keys of one step row, all checkpoint times, and the step number every 20 s for 5 minutes
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
R=/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1
ls -l --time-style=full-iso $R $R/runs/*/
nice -n 10 /usr/bin/python3 -B -I -S - $R <<'PY'
import json, sys, time
from pathlib import Path
root = Path(sys.argv[1])
f = next((root / 'runs').glob('*/step_log_rank0.jsonl'))


def last():
    with f.open('rb') as h:
        h.seek(0, 2); n = h.tell(); h.seek(n - 5000)
        return json.loads([x for x in h.read().split(b'\n')[:-1]][-1])


row = last()
print('KEYS', sorted(row))
for c in sorted((root / 'checkpoints').glob('epoch=*.ckpt')):
    print('CKPT %d %s' % (c.stat().st_mtime, c.name))
for i in range(16):
    r = last()
    print('STEP %.1f mtime %.1f epoch %d batch_idx %d global_step %d' % (time.time(), f.stat().st_mtime, r['epoch'], r['batch_idx'], r['global_step']), flush=True)
    if i < 15:
        time.sleep(20)
PY
grep -E ' (nvme|sd|md|dm)' /proc/diskstats | awk '$4>1000000' | cut -c1-200; sleep 5; date -Is
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
