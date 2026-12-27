"""damage.py <new|old> <run folder> <arm or 'spare'> : a finished live seed is put back to the moment before HANDED with its STATE files, then one record
is damaged (one bit in its last byte) or the spare disk is taken away; the line is given, with a person's order if it is asked for."""
import sys
from lib import *
x = Case(sys.argv[1], at=sys.argv[2])
live = J(x.handed)
x.aside(x.handed)
if sys.argv[3] == 'spare':
    os.rename(x.here / 'spare', x.here / 'spare_gone')
    (x.here / 'spare').mkdir(mode=0o700)
else:
    p, = [Path(f) / sys.argv[3] for f in live['folders'] if (Path(f) / sys.argv[3]).exists()]
    b = p.read_bytes()
    p.write_bytes(b[:-1] + bytes([b[-1] ^ 1]))
    print('one bit changed in', p.name)
for again in range(3):
    if x.handed.exists():
        break
    rc, _, said = x.entry(S)
    out = [json.loads(l) for l in sorted(x.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()]
    print(sys.argv[1], 'close exit', rc, [{k: v for k, v in o.items() if k in ('state', 'category', 'rc', 'open', 'unlogged')} for o in out], 'HANDED', x.handed.exists())
    x.order()
if x.handed.exists():
    h = J(x.handed)
    print('acceptance', h['acceptance'], 'judged', h['judged'] != 'none', 'receipts as live', h['handed']['receipts'] == live['handed']['receipts'])
