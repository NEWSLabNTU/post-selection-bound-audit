"""Independent replay of the findings on the watch. Copies only; writes only below this folder. Process list and free space are stand-ins."""
import contextlib, importlib.util, io, json, os, shutil, sys, time
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parent
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
sys.path[:0] = [str(F / 'watch'), str(F / 'code')]
import look41, answer41
import common41 as c, parent41, seed41, staged_r11 as staged
from store41 import named
k = 1
while (HERE / ('t_%02d' % k)).exists():
    k += 1
OUT = HERE / ('t_%02d' % k); OUT.mkdir()
disk = shutil.disk_usage
A, B, C = '20261006', '20261007', '20261008'
KIND = ('START', 'EXIT', 'ACCESS', 'STORE', 'STATE', 'HOLD', 'CHECK', 'HANDED', 'ORDER')
S = lambda s: tuple('%s_%s' % (x, s) for x in KIND) + (s + '_',)
J = ('START_joint', 'EXIT_joint', 'JOINT', 'joint_')


def copy(case, name, drop=(), more=()):
    for x in ('admin', 'orders') + tuple(more):
        shutil.copytree(V / case / 'root' / x, OUT / name / x, ignore=lambda d, n: [i for i in n if drop and i.startswith(tuple(drop))])
    return OUT / name


def argv(r, n):
    return tuple(json.loads((r / 'admin' / ('START_%s.json' % n)).read_bytes())['argv'])


def look(mod, title, r, alive, *a, free=None, tail=3, find=()):
    mod.processes = lambda: alive
    mod.PARENT_S = 0.1
    mod.shutil.disk_usage = (lambda p: disk(p)._replace(free=free)) if free else disk
    t0, buf = time.time(), io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = mod.main(r, *a)
    except BaseException as e:
        rc = 'raises %s %s' % (type(e).__name__, e)
    mod.shutil.disk_usage = disk
    x = buf.getvalue().splitlines()
    print('\n== %s | %s -> exit %s after %.1f s' % (title, a, rc, time.time() - t0))
    for y in [y for y in x if any(w in y for w in find)] + x[-tail:]:
        print('   ' + y[:260])


def answer(title, r, *a, free=None):
    answer41.shutil.disk_usage = (lambda p: disk(p)._replace(free=free)) if free else disk
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            answer41.main(r, *a)
        s = 'TAKEN'
    except Exception as e:
        s = 'REFUSED %s' % e
    answer41.shutil.disk_usage = disk
    print('== %s | %s -> %s' % (title, a, s))


# F1: 07 failed its gate, 08 live
r = copy('archive_03', 'f1', ('EXIT_' + C, 'STATE_' + C, 'CHECK_' + C, 'HANDED_' + C) + J)
live = {argv(r, C + '_01')}
look(look41, 'F1 07 not passed, 08 live, 07 not named', r, live, '7', 'all', A, find=('STOP',))
look(look41, 'F1 the same with 07 named', r, live, '7', 'all', A, B, find=('RULED',))
h = dict(seed=int(C), state='records_open', allowed=['finish', 'end'], open=['F_product'], at='x')
(r / 'admin' / ('HOLD_%s_01.json' % C)).write_bytes(json.dumps(h).encode())
look(look41, 'F1 07 not named, 08 now asks: a zero look shows it first', r, live, '0', 'all', A, find=('HOLD',))

# F4
r = copy('plain_03', 'f4', S(A) + S(B) + S(C) + J)
look(look41, 'F4 nothing started after the pass', r, set(), '6')
look(look41, 'F4 the same with all', r, set(), '6', 'all')

# F5
r = copy('C_again_03', 'f5', S(B) + S(C) + J + ('HANDED_', 'EXIT_' + A, 'ORDER_%s_01' % A, 'STATE_%s_02' % A, 'STATE_%s_03' % A, 'CHECK_' + A))
one = argv(r, A + '_01')
look(look41, 'F5 parent gone, 06 asks', r, {one}, '0', find=('HOLD', 'the parent'))
x = json.loads((r / 'admin' / ('START_%s_01.json' % A)).read_bytes())
(r / 'admin' / ('START_%s_02.json' % A)).write_bytes(json.dumps(x).encode())
(r / 'admin' / ('EXIT_%s_02.json' % A)).write_bytes(json.dumps(dict(at=x['at'], rc=10, seconds=1, peak_mb=1)).encode())
(r / 'admin' / (A + '_02.out')).write_bytes(b'{"state":"refused, nothing spent","category":"seed_is_running"}\n')
look(look41, 'F5 line given a second time before ACCESS', r, {one}, '0', find=('HOLD', 'gone'))
# a changed copy of the look, in this folder: any start of the seed that is no closing, has no EXIT and is there
t = (F / 'watch/look41.py').read_text('utf-8')
old = """    p = max(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))
    argv = tuple(read(p)[0]['argv'])
    return not (a / p.name.replace('START', 'EXIT')).exists() and argv[-1] != 'close' and (alive is None or argv in alive)
"""
new = """    at_work = [tuple(read(p)[0]['argv']) for p in a.glob('START_%s_*.json' % s) if not (a / p.name.replace('START', 'EXIT')).exists()]
    return any(x[-1] != 'close' and (alive is None or x in alive) for x in at_work)
"""
assert t.count(old) == 1
t = t.replace(old, new)
old2 = "        gone = (a / starts[-1].name.replace('START', 'EXIT')).exists() or alive is not None and tuple(read(starts[-1])[0]['argv']) not in alive\n"
new2 = "        gone = all((a / p.name.replace('START', 'EXIT')).exists() or alive is not None and tuple(read(p)[0]['argv']) not in alive for p in starts)\n"
assert t.count(old2) == 1
t = t.replace(old2, new2)
(OUT / 'look41_try.py').write_text(t, 'utf-8')
spec = importlib.util.spec_from_file_location('look41_try', OUT / 'look41_try.py')
trial = importlib.util.module_from_spec(spec); spec.loader.exec_module(trial)
look(trial, 'F5 the same, changed copy of the look', r, {one}, '0', find=('HOLD', 'gone'))

# F7, F8
look(look41, 'F7 folder above root', OUT, set(), '0')
r = copy('lasting_03', 'f8', S(B) + S(C) + J + ('HANDED_', 'EXIT_' + A, 'ORDER_%s_02' % A))
look(look41, 'F8 4 GB free', r, {argv(r, A + '_01')}, '0', free=4e9, find=('LESS', 'check:'))
answer('F8 check, 4 GB free', r, 'HOLD_%s_02.json' % A, 'check', 'session', free=4e9)

# F6
r = copy('lasting_03', 'f6')
look(look41, 'F6 joint ended with 1', r, set(), '0', 'all', A, find=('joint',))
for p in sorted((r / 'admin').glob('JOINT_step_*.json')):
    d = json.loads(p.read_bytes()); print('  ', p.name, 'acceptance', d['acceptance'], 'status', d['status'], '|', d['out'][:600].replace('\n', ' / '))
print('   judged', [json.loads((r / 'admin' / ('HANDED_%s.json' % s)).read_bytes())['judged'][:8] for s in (A, B, C)])
print('   P 20261008 again: done() ->', parent41.done(NS(admin=r / 'admin', path=lambda k, s: r / 'admin' / ('%s_%s.json' % (k, s))), NS(sha=json.loads((r / 'admin' / ('HANDED_%s.json' % C)).read_bytes())['release']), C))


# F3
def closing(name, spare, hurt):
    root = OUT / name
    late = ('_' + B, '_' + C)
    for x in ('admin', 'orders', 'records_' + A):
        shutil.copytree(V / 'plain_03/root' / x, root / x, ignore=lambda d, n: [i for i in n if any(s in i for s in late) and 'PRELABEL' not in i or 'joint' in i.lower() or i.startswith(('HANDED', 'CHECK')) or hurt == 'gone' and i.startswith('F_product')])
    if hurt == 'gone':
        p = root / 'admin' / ('STORE_%s.jsonl' % A)
        p.write_bytes(b'\n'.join(x for x in p.read_bytes().split(b'\n') if b'"F_product"' not in x))
    if hurt == 'byte':
        p, = (root / ('records_' + A)).glob('*/F_product')
        b = bytearray(p.read_bytes()); b[-1] ^= 1; p.write_bytes(bytes(b))
    doc = json.loads((root / 'admin/RELEASE.json').read_bytes())
    doc = dict(doc, root=str(root), run='x', spare_root=str(root / 'sp') if spare else 'none')
    if spare == 'there':
        (root / 'sp/x' / ('records_' + A)).mkdir(parents=True)
    rel = NS(doc=doc, sha=json.loads((root / 'admin' / ('PRELABEL_%s.json' % A)).read_bytes())['release'], free=False, mode='made-up')
    q = c.Run(rel)
    if hurt == 'no state':
        pass
    need_ok = any(q.admin.glob('STATE_%s_*.json' % A)) or any(named(p.name) for b in ({False, bool(q.spare)}) for p in q.records(int(A), b).glob('*/F_product*'))
    try:
        got = seed41.close(rel, int(A))
    except Exception as e:
        got = 'refused: %s' % e
    print('== F3 %s | spare %s, F_product %s | parent need %s | close -> %s' % (name, spare, hurt, need_ok, got))


closing('f3a', None, 'gone')
closing('f3b', 'there', 'gone')
closing('f3c', 'away', 'gone')
closing('f3d', None, 'byte')

# F10: gate failed -> no C, no stop
r = V / 'archive_03/root/admin'
print('== F10 archive_03: holds', [p.name for p in r.glob('HOLD_*')], '| 06 receipts', sorted(json.loads((r / ('HANDED_%s.json' % A)).read_bytes())['handed']['receipts']), '| failure', json.loads((r / ('HANDED_%s.json' % A)).read_bytes())['handed']['failure'])
