# read-only, seed 08: its own timing log (tail), first and last rows raw, then the numeric fields per quarter of an hour by mapping steps to checkpoint times
date -Is
nice -n 10 /usr/bin/python3 -B -I -S - /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1 <<'PY'
import base64, json, sys, zlib
from pathlib import Path
root = Path(sys.argv[1])
f = next((root / 'runs').glob('*/timing_rank0.jsonl'))
n = f.stat().st_size
with f.open('rb') as h:
    first = [h.readline().decode().strip()[:700] for _ in range(2)]
    h.seek(max(0, n - 2600000))
    rows = h.read().split(b'\n')[1:-1]
print('SIZE', n, 'tail rows', len(rows))
for x in first + [r.decode()[:700] for r in rows[:2] + rows[-3:]]:
    print('ROW', x)
b = base64.b64encode(zlib.compress(b'\n'.join(rows), 9)).decode()
print('BEGIN64'); print(b); print('END64')
g = next((root / 'runs').glob('*/budget_log.jsonl'))
for x in g.read_text().splitlines()[-3:]:
    print('BUDGET', x[:900])
PY
date -Is
