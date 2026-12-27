"""cases.py <run folder> <case> : the dead seed as it was (root and spare from a copy), one change, then the line of the entry; an order when asked."""
import shutil
import sys
from lib import *
at, case = Path(sys.argv[1]), sys.argv[2]
keep = at / 'kept'
if not keep.exists():
    keep.mkdir()
    shutil.copytree(at / 'root', keep / 'root')
    if (at / 'spare').exists():
        shutil.copytree(at / 'spare', keep / 'spare')
k = 1
while (at / ('used_%02d' % k)).exists():
    k += 1
used = at / ('used_%02d' % k)
used.mkdir()
for n in ('root', 'spare'):
    if (at / n).exists():
        os.rename(at / n, used / n)
    if (keep / n).exists():
        shutil.copytree(keep / n, at / n)
x = Case('fix' if at.name.startswith('fix') else 'new', at=at)
R = x.root / ('records_' + S)
print('=== %s : %s' % (at.name, case), 'states', [p.name for p in x.states()], 'folders', [f.name for f in sorted(R.iterdir())])


def find(arm):
    p, = [p for b in (R, *(at.glob('spare/*/records_' + S))) for p in b.glob('*/' + arm)]
    return p


def flip(p, i=-1):
    b = bytearray(p.read_bytes())
    b[i] ^= 1
    p.write_bytes(bytes(b))


def go(order=True, step=S):
    for again in range(2 if order else 1):
        n = len(x.states())
        rc, _, said = x.entry(step)
        outs = sorted(x.admin.glob(S + '_*.out'))
        out = [json.loads(l) for l in outs[-1].read_bytes().splitlines()] if outs and any(s.get('state') == 'started' for s in said) else said
        print('  line%s: exit' % (' with an order' if again else ''), rc, [{k: v for k, v in o.items() if k in ('state', 'category', 'kind', 'rc', 'open', 'changed', 'unlogged')} for o in out], 'new states', len(x.states()) - n, 'HANDED', x.handed.exists())
        if x.handed.exists() or not x.states():
            break
        x.order()
    if x.handed.exists():
        h = J(x.handed)
        print('  handed: acceptance', h['acceptance'], 'judged', h['judged'] != 'none', 'open', h['open'], 'changed', h.get('changed'), 'unlogged', h.get('unlogged'), 'spare', h.get('spare'), 'failure', h['handed']['failure'], 'receipts', sorted(h['handed']['receipts']))


def joint():
    rc, _, said = x.entry('all')
    print('  all: exit', rc, [(s['step'], s['state'], s.get('rc')) for s in said][-2:])
    for p in sorted(x.admin.glob('JOINT_step_*.json')):
        j = J(p)
        print('  joint', j['acceptance'], 'status', j['status'], '\n    ' + j['out'].replace('\n', '\n    '))
        c = Path(j['folder']) / 'MTR_C_STATUS.json'
        if c.exists():
            print('  C status', {s: {k: v for k, v in d.items() if k in ('state', 'error', 'reason', 'failure')} for s, d in J(c)['seeds'].items()})


def away(*ps):
    return x.aside(*ps)


exec(compile((W / 'what' / (case + '.txt')).read_text(), case, 'exec'))
