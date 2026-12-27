"""Every sealed made-up seed through check_records38."""
import sys, json, time
from pathlib import Path
sys.path.insert(0, r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import check_records38 as K
S = Path(__file__).resolve().parent.parent / 'ff8'
for f in sorted(S.iterdir()):
    if not (f / 'F').exists(): continue
    t = time.time()
    c, bad, st, ofc, held, line = K.verdict(f)
    print(f.name, c, bad[:4], st, ofc[:3], len(held), line, '%.1f' % (time.time() - t), end='')
    if (f / 'later').exists():
        c, bad, st, ofc, held, line = K.verdict(f, f / 'later')
        print(' | with later:', c, bad[:3], st, ofc[:3], end='')
    print()
