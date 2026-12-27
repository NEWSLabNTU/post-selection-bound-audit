"""Read only: the digest of the program list, open places in the delivery text, the first and last line of a CHECK, lines of both texts that matter."""
import json
from hashlib import sha256
from pathlib import Path

R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
d = json.loads((R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes())
w = (json.dumps(d['code'], sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')
print('files', len(d['code']), 'digest of the list', sha256(w).hexdigest())
print('here equal', all(sha256((R / 'code' / k).read_bytes()).hexdigest() == v for k, v in d['code'].items()))
t = (R.parent / 'scratch_1224/deliver_try/D14.md').read_text('utf-8').splitlines()
print('open places in the delivery', [i for i, z in enumerate(t, 1) if '{{' in z])
c = (R / 'code/check_records42.py').read_text('utf-8').splitlines()
for i in range(738, 760):
    if i <= len(c):
        print(i, c[i - 1][:200])
s = (R / 'code/staged_r11.py').read_text('utf-8').splitlines()
print([(i, z.strip()[:160]) for i, z in enumerate(s, 1) if 'def unfinished' in z or 'def kept' in z])
for i, z in enumerate((R / 'WATCH_MTR_WOMD_FIRST_READ_20261224.md').read_text('utf-8').splitlines(), 1):
    if any(k in z for k in ('半小时', 'START', 'expires', '放行期', '9.28')):
        print('watch', i, z[:220])
