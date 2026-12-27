"""A process that is killed inside put(): the name stands with a part of the bytes. What the next start of the same line does with it."""
import json, sys
from pathlib import Path
from types import SimpleNamespace as NS
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
sys.path.insert(0, str(W / 'next5/code'))
import common41 as c, parent41, seed41
from store41 import wire
ONE = Path(__file__).resolve().parent
k = 1
while (ONE / ('partial_%02d' % k)).exists():
    k += 1
root = ONE / ('partial_%02d' % k)
for x in ('admin', 'orders', 'joint'):
    (root / x).mkdir(parents=True)
rel = NS(sha='ab' * 32, mode='made-up', doc=dict(root=str(root), spare_root='none', run='partial', poll_seconds=.1))
r = c.Run(rel)
s = 20261006
good = sorted(ONE.glob('refused_then_dead_*'))[-1] / 'root/admin'
(r.path('ACCESS', s)).write_bytes(b'{}\n')
state = wire(dict(json.loads((good / ('STATE_%d.json' % s)).read_bytes()), release=rel.sha))
seed41.acceptance = lambda *a: 0                         # the records would be accepted


def tell(what, f, *a):
    try:
        print(what, '->', f(*a))
    except Exception as e:
        print(what, '->', type(e).__name__, e)


print('HANDED begun and not finished (0 bytes), STATE whole:')
r.path('STATE', s).write_bytes(state)
r.path('HANDED', s).write_bytes(b'')
tell('  parent done()', parent41.done, r, rel, str(s))
tell('  close()', seed41.close, rel, s)
r.path('HANDED', s).rename(r.path('HANDED', s).with_suffix('.aside'))
print('the part set aside by hand:')
tell('  close()', seed41.close, rel, s)
