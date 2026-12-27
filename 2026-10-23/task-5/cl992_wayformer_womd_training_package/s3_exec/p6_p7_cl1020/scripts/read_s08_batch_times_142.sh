# read-only, seed 08's own step log: raw lines for format, then batch times per 15 minutes since 12:00 of 12-13
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
nice -n 10 /usr/bin/python3 -B -I -S - /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1 <<'PY'
import base64, json, sys, zlib
from pathlib import Path
root = Path(sys.argv[1])
for f in sorted((root / 'runs').glob('*/step_log_rank0.jsonl')):
    n = f.stat().st_size
    with f.open('rb') as h:
        first = [h.readline().decode()[:500].strip() for _ in range(3)]
        h.seek(max(0, n - 6000000))
        rows = h.read().splitlines()[1:]
    print('LOG', f, n, 'tail rows', len(rows))
    for x in first + [r.decode()[:500] for r in rows[:1] + rows[-2:]]:
        print('ROW', x)
for f in sorted((root / 'checkpoints').glob('epoch=*.ckpt'))[-8:]:
    print('CKPT %d %s' % (f.stat().st_mtime, f.name))
print('CKPTS', len(list((root / 'checkpoints').glob('epoch=*.ckpt'))))
PY
date -Is
