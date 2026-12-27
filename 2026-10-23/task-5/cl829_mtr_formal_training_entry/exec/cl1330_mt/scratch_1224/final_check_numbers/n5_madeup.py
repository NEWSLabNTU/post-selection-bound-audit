import json
from pathlib import Path
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
A = V / 'plain_13/root/admin'
rel = json.loads((A / 'RELEASE.json').read_text('utf-8'))
print('labels field', json.dumps(rel['labels'], ensure_ascii=False)[:400])
for s in ('20261006', '20261007', '20261008'):
    size = {}
    for arm in ('F', 'C', 'O', 'O_CERT'):
        w = V / 'varied_ppp/ledgers' / s / arm / 'w'
        size[arm] = (sum(p.stat().st_size for p in w.iterdir()), sum(1 for _ in w.iterdir()))
    first = sum(a for a, _ in size.values())
    P, H = (json.loads((A / ('%s_%s.json' % (k, s))).read_text('utf-8')) for k in ('PRELABEL', 'HANDED'))
    print(s, size, 'first pass', first, 'PRELABEL - HANDED', P['bytes'] - H['bytes'], 'so HANDED holds beyond PRELABEL less the first pass', H['bytes'] - (P['bytes'] - first), 'bytes in', H['files'] - (P['files'] - sum(n for _, n in size.values())), 'files')
r = 13.35e0
# unit reading of the threshold of N6: metres over thirty frames -> per frame in mm
for s, x in (('06', 7.334577389883634e-12), ('07', 4.7126746949288645e-12), ('08', 3.772981926886132e-12)):
    print(s, 'as mm %.2e' % (1000 * x), 'per frame, mm %.2e' % (1000 * x / 30))
print('peaks in decimal GB', [round(x * 2**20 / 1e9, 2) for x in (5433, 5323, 5541)], round(16297 * 2**20 / 1e9, 2), 'GiB', round(16297 / 1024, 2))
