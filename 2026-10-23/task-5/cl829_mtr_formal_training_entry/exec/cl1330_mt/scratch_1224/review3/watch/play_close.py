"""F_product never sealed, a STATE is there (records_open answered with end, or the process died while it waited): what the line of the parent and the closing say. On a copy."""
import contextlib, io, json, shutil, sys
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parent
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
sys.path[:0] = [str(F / 'watch'), str(F / 'code')]
import common41 as c, look41, seed41
from store41 import named, Refused
k = 1
while (HERE / ('close_%02d' % k)).exists():
    k += 1
root = HERE / ('close_%02d' % k)
root.mkdir()
six = '20261006'
later = ('_20261007', '_20261008')
for x in ('admin', 'orders', 'records_20261006'):
    shutil.copytree(V / 'plain_03/root' / x, root / x, ignore=lambda d, n: [i for i in n if any(s in i for s in later) and 'PRELABEL' not in i or 'joint' in i.lower() or i.startswith(('HANDED', 'CHECK', 'F_product')) or i.startswith('20261007') or i.startswith('20261008')])
p = root / 'admin/STORE_20261006.jsonl'
p.write_bytes(b'\n'.join(x for x in p.read_bytes().split(b'\n') if b'"F_product"' not in x))
e = root / 'admin/EXIT_20261006_01.json'
e.write_bytes(json.dumps(dict(json.loads(e.read_bytes()), rc=20)).encode())
doc = json.loads((root / 'admin/RELEASE.json').read_bytes())
print('spare_root of the copy:', doc['spare_root'], '| states:', sorted(x.name for x in (root / 'admin').glob('STATE_*')))
doc = dict(doc, root=str(root), spare_root='none')
rel = NS(doc=doc, sha=json.loads((root / 'admin/PRELABEL_20261006.json').read_bytes())['release'], free=False, mode='made-up')
r = c.Run(rel)
begun = r.path('ACCESS', 20261006).exists()
passes = not begun or any(r.admin.glob('STATE_%s_*.json' % six)) or any(named(p.name) for p in r.records(20261006, False).glob('*/F_product*'))
print('parent41.step: ACCESS there %s, its need() %s' % (begun, 'passes, so seed41 close is started' if passes else 'refuses with attempt_consumed'))
try:
    print('close ->', seed41.close(rel, 20261006))
except Exception as x:
    print('close -> refused, category', x)
look41.processes = lambda: set()
look41.PARENT_S = 0
lines, codes, _ = look41.look(root)
print('look41 codes', codes)
print('\n'.join('  ' + x[:300] for x in lines))
