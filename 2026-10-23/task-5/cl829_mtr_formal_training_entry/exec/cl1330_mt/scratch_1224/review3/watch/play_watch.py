"""Plays the watch instruction on copies of made-up runs. Reads originals, writes only below this folder. Linux process list and free space are stand-ins."""
import io, json, shutil, sys, time, contextlib
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parent
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
sys.path[:0] = [str(F / 'watch'), str(F / 'code')]
import look41, answer41
k = 1
while (HERE / ('out_%02d' % k)).exists():
    k += 1
OUT = HERE / ('out_%02d' % k)
OUT.mkdir()
real_disk = shutil.disk_usage

def copy(case, name, drop=(), more=()):
    for x in ('admin', 'orders') + tuple(more):
        shutil.copytree(V / case / 'root' / x, OUT / name / x, ignore=lambda d, n: [i for i in n if drop and i.startswith(tuple(drop))])
    return OUT / name

def argv(r, n):
    return tuple(json.loads((r / 'admin' / ('START_%s.json' % n)).read_bytes())['argv'])

def look(title, r, alive, *a, free=None, show=True):
    look41.processes = lambda: alive
    look41.shutil.disk_usage = (lambda p: real_disk(p)._replace(free=free)) if free else real_disk
    t0, buf = time.time(), io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = look41.main(r, *a)
    except Exception as e:
        rc = 'raises ' + type(e).__name__
    look41.shutil.disk_usage = real_disk
    print('\n== %s | look41 %s -> exit %s after %.1f s' % (title, a, rc, time.time() - t0))
    if show:
        print('\n'.join('   ' + x[:330] for x in buf.getvalue().splitlines()))

def answer(title, r, *a, free=None):
    answer41.shutil.disk_usage = (lambda p: real_disk(p)._replace(free=free)) if free else real_disk
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            answer41.main(r, *a)
        s = 'TAKEN ' + buf.getvalue().strip()[-140:]
    except Exception as e:
        s = 'REFUSED %s' % e
    answer41.shutil.disk_usage = real_disk
    print('== %s | answer41 %s -> %s' % (title, a, s))

look41.PARENT_S = 0.1
S = lambda s: tuple('%s_%s' % (k, s) for k in ('START', 'EXIT', 'ACCESS', 'STORE', 'STATE', 'HOLD', 'CHECK', 'HANDED', 'ORDER')) + (s + '_',)
J = ('START_joint', 'EXIT_joint', 'JOINT', 'joint_')
six, sev, eig = '20261006', '20261007', '20261008'
print('runs:', sorted(p.name for p in (V / 'archive_03/root/admin').iterdir())[:80])
print('orders of lasting_03:', sorted(p.name for p in (V / 'lasting_03/root/orders').iterdir()))

# 1  07 under all, gate failed, 08 at work with its labels open; the owner sleeps
r = copy('archive_03', 'a07', ('EXIT_' + eig, 'STATE_' + eig, 'CHECK_' + eig, 'HANDED_' + eig) + J)
p = r / 'admin' / ('STORE_%s.jsonl' % eig); p.write_bytes(p.read_bytes().split(b'\n')[0] + b'\n')
look('07 did not pass, 08 open and not sealed, the owner has not spoken on 07', r, {argv(r, eig + '_01')}, '540', 'all', six)
# 2  a question that waits for the owner
r = copy('lasting_03', 'wait', S(sev) + S(eig) + J + ('HANDED_', 'EXIT_' + six, 'ORDER_%s_02' % six))
look('06 waits for the owner', r, {argv(r, six + '_01')}, '540')
answer('check with 4 GB free', r, 'HOLD_%s_02.json' % six, 'check', 'session', free=4e9)
# 3  07 closed by its own line, all four points hold, 08 never started
r = copy('plain_03', 'closed07', S(eig) + J)
look('07 was closed, 08 never started, no parent', r, set(), '540', 'all')
# 4  the line of 06 was refused before START
r = copy('plain_03', 'refused', S(six) + S(sev) + S(eig) + J)
look('P 20261006 refused by the parent before START', r, set(), '1')
# 5  the joint step refused by its acceptance
r = copy('lasting_03', 'joint')
look('joint rc of lasting', r, set(), '0', 'all', six)
# 6  the wrong folder
look('the folder above root', OUT, set(), '0')
# 7  parent died before the labels were opened, the line was given again, the first process asks later
r = copy('C_again_03', 'twice', S(sev) + S(eig) + J + ('HANDED_', 'EXIT_' + six, 'ORDER_%s_01' % six, 'STATE_%s_02' % six, 'STATE_%s_03' % six, 'CHECK_' + six))
one = argv(r, six + '_01')
look('parent dead, 06 waits, its line not given again', r, {one}, '0')
x = json.loads((r / 'admin' / ('START_%s_01.json' % six)).read_bytes())
(r / 'admin' / ('START_%s_02.json' % six)).write_bytes(json.dumps(x).encode())
(r / 'admin' / ('EXIT_%s_02.json' % six)).write_bytes(json.dumps(dict(at=x['at'], rc=10, seconds=1, peak_mb=1)).encode())
(r / 'admin' / (six + '_02.out')).write_bytes(b'{"state":"refused, nothing spent","category":"seed_is_running"}\n')
look('the same after its line was given a second time before ACCESS was there', r, {one}, '0')
