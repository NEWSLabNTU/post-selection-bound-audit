"""look41.py on copies of made-up runs, cut back to a moment. Usage: look_try.py <run41 base> <new folder>"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'pkg/watch'))
import look41
BASE, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
def newest(case):
    return max((p for p in BASE.glob(case + '_[0-9]*') if (p / 'root/admin/HANDED_20261008.json').exists()), key=lambda p: int(p.name.rsplit('_', 1)[1])) / 'root'
def cut(case, name, drop):
    src, new = newest(case), OUT / name
    for k in ('admin', 'orders'):
        shutil.copytree(src / k, new / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))])
    return new
def argv(root, *names):
    return {tuple(J(root / 'admin' / n)['argv']) for n in names}
def show(title, root, alive, free=None):
    look41.processes = lambda: alive
    right = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: right(p)._replace(free=free)
    try:
        lines, code, _ = look41.look(root)
        print('==', title, '\n   exit', code); print('\n'.join('     ' + x for x in lines))
    except Exception as e:
        print('==', title, '\n   LOOK DIES', type(e).__name__, str(e)[:120])
    finally:
        look41.shutil.disk_usage = right
kinds = ('START', 'EXIT', 'ACCESS', 'STORE', 'STATE', 'HOLD', 'CHECK', 'HANDED', 'ORDER')
later = tuple('%s_%s' % (k, s) for k in kinds for s in ('20261007', '20261008')) + ('START_joint', 'EXIT_joint', 'JOINT')

src = newest('expires')
print('source', src.parent.name, sorted(p.name for p in (src / 'admin').glob('*20261006*') if p.suffix == '.json'), sorted(p.name for p in (src / 'orders').iterdir()))
print('EXIT 01', J(src / 'admin/EXIT_20261006_01.json')['rc'], '| HOLD 01:', J(src / 'admin/HOLD_20261006_01.json')['state'], J(src / 'admin/HOLD_20261006_01.json')['allowed'])
r = cut('expires', 'first_start_refused_then_hold', later + ('EXIT_20261006_02', 'HANDED_20261006', 'ORDER_20261006', 'CHECK_20261006_02', 'STATE_20261006_03'))
show('1. first start of 06 refused with nothing spent, second start waits at HOLD_20261006_01, no order given', r, argv(r, 'START_20261006_02.json'))
x = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(HERE / 'pkg/watch/look41.py'), str(r)], capture_output=True, text=True, encoding='utf-8')
print('   as a program: exit', x.returncode, '| last line:', x.stdout.splitlines()[-1], '| HOLD in the output:', 'HOLD' in x.stdout)
# the same with the harder kind of hold: labels open, stage failed or C failed
h = J(r / 'admin/HOLD_20261006_01.json')
(r / 'admin/HOLD_20261006_01.json').write_bytes(json.dumps(dict(h, state='C_failed', allowed=['stage', 'accept'])).encode())
show('1b. the same, the HOLD says C_failed', r, argv(r, 'START_20261006_02.json'))

r = cut('C_again', 'died_at_second_hold', tuple('%s_%s' % (k, s) for k in kinds for s in ('20261006', '20261008')) + ('START_joint', 'EXIT_joint', 'JOINT', 'HANDED_20261007', 'CHECK_20261007', 'ORDER_20261007_02', 'EXIT_20261007', 'STATE_20261007_03', 'STATE_20261007_04'))
(r / 'admin/EXIT_20261007_01.json').write_bytes(json.dumps(dict(rc=-9, seconds=1., peak_mb=1, at='x', out='', err='')).encode())
show('2. the seed was killed (rc -9, EXIT there) while it waited at its second HOLD', r, set())

r = cut('plain', 'parent_of_prelabel_died', later + ('EXIT_prelabel', 'EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006'))
show('3. the parent of prelabel died, the three passes finished and left their receipts, 06 runs', r, argv(r, 'START_20261006_01.json'))
r = cut('plain', 'prelabel_just_ended', later + ('EXIT_prelabel_20261008',) + tuple('%s_20261006' % k for k in kinds))
show('3b. one pass of prelabel has ended, the parent has not looked yet (poll_seconds)', r, set())

r = cut('plain', 'no_run', ())
for title, p in (('4. the folder above the root', r.parent), ('4b. root/admin instead of root', r / 'admin'), ('4c. root/orders', r / 'orders')):
    show(title, p, set())

r = cut('C_again', 'full', later + ('HOLD_20261006', 'ORDER_20261006', 'EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006_02', 'STATE_20261006_03'))
show('5. F_product sealed, C broke off, disk full: HOLD and STATE could not be written', r, argv(r, 'START_20261006_01.json'), free=0)

r = cut('plain', 'cut_line', later + ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006'))
b = (r / 'admin/STORE_20261006.jsonl').read_bytes().split(b'\n')
(r / 'admin/STORE_20261006.jsonl').write_bytes(b[0] + b'\n' + b[1][:40] + b'\n'.join(b[2:]))
show('6. one line of STORE cut off by a full disk, the next event behind it', r, argv(r, 'START_20261006_01.json'))
