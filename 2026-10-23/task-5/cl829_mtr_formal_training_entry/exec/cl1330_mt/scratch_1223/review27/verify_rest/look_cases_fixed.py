"""look41 (copy) on admin/ folders cut out of made-up runs. look_cases.py <new folder>"""
import io, json, os, shutil, sys, time
from contextlib import redirect_stdout
from collections import namedtuple
from pathlib import Path
V = Path(__file__).resolve().parent
sys.path.insert(0, str(V / 'fixed/watch'))
import look41
RUNS = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2')
OUT = Path(sys.argv[1]); OUT.mkdir()
real_usage = shutil.disk_usage
U = namedtuple('U', 'total used free')
print('python', sys.version.split()[0])


def cut(run, name, drop, orders=True):
    src, new = RUNS / run / 'root', OUT / name
    shutil.copytree(src / 'admin', new / 'admin', ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))])
    shutil.copytree(src / 'orders', new / 'orders') if orders else (new / 'orders').mkdir()
    return new


def ask(what, root, alive='none asked', free=None, stay=0):
    look41.processes = lambda: None if alive == 'none asked' else alive
    look41.shutil.disk_usage = real_usage if free is None else lambda p: U(1, 1, int(free * 1e9))
    b = io.StringIO()
    try:
        with redirect_stdout(b):
            rc = look41.main(root, stay)
        said = b.getvalue().splitlines()
    except BaseException as e:
        rc, said = 'traceback %s %s' % (type(e).__name__, str(e)[:80]), b.getvalue().splitlines() + ['-']
    print('\n###', what, '\nexit', rc, '| last line:', said[-1], '| HOLD in the output:', any('HOLD_' in x for x in said))
    for x in said[1:-1]:
        print('   ', x[:210])
    look41.shutil.disk_usage = real_usage
    return rc


late = [k + s for s in ('20261007', '20261008') for k in ('START_', 'EXIT_', 'ACCESS_', 'STORE_', 'STATE_', 'HOLD_', 'CHECK_', 'HANDED_', '%s')] + ['START_joint', 'EXIT_joint', 'JOINT']
argv = lambda r, n: tuple(json.loads((r / 'admin' / ('START_%s.json' % n)).read_bytes())['argv'])

# 1: 06 refused at its first start (nothing spent), second start waits at HOLD_01
r = cut('expires_07', 'c1', late + ['EXIT_20261006_02', 'HANDED_20261006', 'CHECK_20261006_02', 'STATE_20261006_02', 'STATE_20261006_03'], orders=False)
me = argv(r, '20261006_02')
ask('1 HOLD_01 of the second start, process there', r, {me})
ask('1 the same, staying 6 s', r, {me}, stay=6)
# the same moment of a seed with a single start, for comparison
(r2 := OUT / 'c1_single'); shutil.copytree(r, r2)
(r2 / 'admin/EXIT_20261006_01.json').unlink(); (r2 / 'admin/START_20261006_01.json').unlink(); (r2 / 'admin/START_20261006_02.json').rename(r2 / 'admin/START_20261006_01.json')
ask('1 control: single start', r2, {me})
# before F_product is sealed: stage_failed after a refused first start
r = cut('expires_07', 'c1b', late + ['EXIT_20261006_02', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006', 'STORE_20261006'], orders=False)
h = json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())
(r / 'admin/HOLD_20261006_01.json').write_bytes(json.dumps(dict(h, state='stage_failed', allowed=['stage', 'end'])).encode())
ask('1b stage_failed before F_product is sealed', r, {me})
# killed at its second HOLD
r = cut('person_16', 'c1c', late + ['HANDED_20261006'], orders=False)
print(sorted(x.name for x in (r / 'admin').glob('*20261006*')))
e = json.loads((r / 'admin/EXIT_20261006_01.json').read_bytes())
(r / 'admin/EXIT_20261006_01.json').write_bytes(json.dumps(dict(e, rc=-9)).encode())
h = json.loads((r / 'admin/HOLD_20261006_01.json').read_bytes())
(r / 'admin/HOLD_20261006_02.json').write_bytes(json.dumps(dict(h, at='later')).encode())
(r / 'admin/HOLD_20261006_01.json').unlink()
ask('1c killed at HOLD_02, single start, EXIT_01 rc -9', r, set())

# 2: C broke off, disk full, no HOLD, no STATE
r = cut('C_again_08', 'c2', late + ['EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006', 'HOLD_20261006'], orders=False)
p = r / 'admin/STORE_20261006.jsonl'
rows = [x for x in p.read_bytes().split(b'\n') if x]
keep = []
for x in rows:
    y = json.loads(x)
    keep.append(x)
    if y['arm'] == 'C':
        break
p.write_bytes(b'\n'.join(keep) + b'\n')
me = argv(r, '20261006_01')
ask('2 C broke off, no HOLD on the disk, 0 GB free, process there', r, {me}, free=0)
ask('2 control: F_product not sealed', r, {me}, free=0) if False else None
ask('2 staying 6 s', r, {me}, free=0, stay=6)

# 3 / 4
r = cut('plain_19', 'c4', late + ['EXIT_20261006', 'HANDED_20261006'], orders=False)
for w, q in (('the folder above the root', OUT), ('root/admin', r / 'admin'), ('root/orders', r / 'orders'), ('a folder that is not there', OUT / 'nothing')):
    ask('4 ' + w, q, set())

# half a line
r = cut('plain_19', 'c5', late + ['EXIT_20261006', 'HANDED_20261006'], orders=False)
p = r / 'admin/STORE_20261006.jsonl'
rows = p.read_bytes().split(b'\n')
p.write_bytes(b'\n'.join([rows[0], rows[1][:40] + rows[2], *rows[3:]]))
ask('5 half a line in STORE', r, {argv(r, '20261006_01')})

# parent of prelabel died
r = cut('plain_19', 'c6', late + ['EXIT_prelabel', 'EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006'], orders=False)
ask('6 prelabel without EXIT, receipts there, 06 running', r, {argv(r, '20261006_01')})
t = time.time(); ask('6 staying 20 s', r, {argv(r, '20261006_01')}, stay=20); print('came back after %.1f s' % (time.time() - t))
r = cut('plain_19', 'c6b', late + ['EXIT_prelabel_20261007', 'START_20261006', 'EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006', 'ACCESS_20261006', 'STORE_20261006'], orders=False)
ask('6b one pass just ended, the parent has not written EXIT yet', r, set())
r = cut('plain_19', 'c6c', ['EXIT_joint'], orders=False)
ask('6c joint ended well, its EXIT not written yet', r, set())
