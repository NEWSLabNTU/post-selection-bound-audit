"""Small questions: the reading text; exit code 2 with one passer; files beside the records; records whose numbers are another seed's."""
import json, copy
from pathlib import Path
import check_extra39 as X, check_records39 as R, mtr_sink39 as sink
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w'); T = W / 'ff9_t4'
J = lambda p: json.loads(Path(p).read_bytes())
for j in ('jointA', 'jointB'):
    s = J(T / j / 'aggregate' / sink.NAMES['projection'])['site']; print(j, repr(s['reading_text']), '| qualifier', s['seed_qualifier'], s['mean']['primary']['L'])
f = T / 'refuse/4 one passes'
seeds = [(J(T / s / 'receipts.json')['handed'], [T / s]) for s in ('s06', 's07_refused', 's08_refused')]
v = X.verdict(f, seeds); print('one seed passes: check_extra39', v[0], v[1], v[2][:4])
g = W / 'ff9_rev1/seed_extra'; g.mkdir(exist_ok=True)
for p in (T / 's06').iterdir():
    if p.suffix != '.json': (g / p.name).write_bytes(p.read_bytes())
(g / 'F_windows').write_bytes(json.dumps(dict(FDE=[1.5] * 25)).encode())
print('a file F_windows with one FDE per window beside the records: check_records39', R.verdict(g)[:4])
# item 12b of F and C of seed 07 under the headers of seed 06
h = W / 'ff9_rev1/seed_crossed'; h.mkdir(exist_ok=True)
for p in (T / 's06').iterdir():
    if p.suffix != '.json': (h / p.name).write_bytes(p.read_bytes())
for arm in ('F_profile', 'C_profile'):
    a, b = (json.loads((T / s / arm).read_bytes().partition(b'\n')[0]) for s in ('s06', 's07'))
    a['document'] = dict(b['document'], seed=20261006)
    (h / arm).write_bytes(json.dumps(a, sort_keys=True, separators=(',', ':')).encode() + b'\n')
print('item 12b (F and C) of 07 under the headers of 06: check_records39', R.verdict(h)[:4])
