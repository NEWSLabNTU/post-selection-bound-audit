"""Own check of the reported faults of the watch text, on copies of made-up runs. Usage: try1.py <new folder name>"""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS

sys.dont_write_bytecode = True
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
W, OUT = Q / 'watch', Path(__file__).resolve().parent / sys.argv[1]
OUT.mkdir()
sys.path[:0] = [str(W), str(Q / 'code')]
import look41
J = lambda p: json.loads(Path(p).read_bytes())
KINDS = ('START', 'EXIT', 'ACCESS', 'STORE', 'STATE', 'HOLD', 'CHECK', 'HANDED')
gone = lambda s, *kinds: tuple('%s_%s' % (k, s) for k in (kinds or KINDS))
JOINT = ('START_joint', 'EXIT_joint', 'JOINT')


def cut(run, name, drop=(), folders=('admin', 'orders')):
    new = OUT / name
    for k in folders:
        shutil.copytree(V / run / 'root' / k, new / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))] if drop else [])
    return new


def tool(name, *a):
    t = time.time()
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(W / name), *map(str, a)], capture_output=True, text=True, encoding='utf-8')
    return r.returncode, round(time.time() - t, 1), r.stdout, r.stderr


def unsealed(r, s, n=1):
    q = r / ('admin/STORE_%s.jsonl' % s)
    q.write_bytes(b'\n'.join(q.read_bytes().split(b'\n')[:n]) + b'\n')


def look(r, alive, free=None):
    look41.processes = lambda: alive
    disk = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: disk(p)._replace(free=free)
    try:
        return look41.look(r)
    finally:
        look41.shutil.disk_usage = disk


def show(title, *lines):
    print('##', title)
    for x in lines:
        print('     ', str(x)[:460])


argv = lambda r, n: tuple(J(r / ('admin/START_%s.json' % n))['argv'])

# 1 and 10: a run whose gates all failed (archive), as the final tests leave it; 08 cut back to open
arch = sorted(p.name for p in V.glob('archive_*') if (p / 'root/admin/HANDED_20261008.json').exists())[-1]
r = cut(arch, 'one', gone('20261008', 'EXIT', 'HANDED', 'CHECK', 'STATE') + JOINT)
unsealed(r, '20261008')
rc, s, out, err = tool('look41.py', r, 20)
show('1/10 %s: gates failed, 08 was started by the program itself; asked to stay 20 s, back after %s s, exit %s' % (arch, s, rc), *[x for x in out.splitlines() if 'STOP' in x or '20261008' in x or 'EVENT' in x])
show('   START of 08 against EXIT of 07', J(r / 'admin/EXIT_20261007_01.json')['at'], J(r / 'admin/EXIT_20261007_01.json')['rc'], J(r / 'admin/START_20261008_01.json')['at'])
# 1: only the case the text foresees: 06 without EXIT, all else well, the owner said yes; 07 is open
r = cut('plain_03', 'one_b', ('EXIT_20261006',) + gone('20261007', 'EXIT', 'HANDED', 'CHECK', 'STATE') + gone('20261008') + JOINT)
unsealed(r, '20261007')
os.utime(r / 'admin/HANDED_20261006.json', (1, 1))
look41.processes = lambda: {argv(r, '20261007_01')}
t = time.time()
code = look41.main(str(r), 20)
print('   1b exit', code, 'after %.1f s of 20' % (time.time() - t))
for name, alive in (('07 alive', {argv(r, '20261007_01')}), ('07 dead', set())):
    print('   1b', name, look(r, alive)[1])

# 6: does the look come back when the labels are opened
r = cut('plain_03', 'six', gone('20261006', 'EXIT', 'ACCESS', 'STORE', 'STATE', 'HOLD', 'CHECK', 'HANDED') + gone('20261007') + gone('20261008') + JOINT)
t = time.time()
threading.Timer(4, lambda: shutil.copy(V / 'plain_03/root/admin/ACCESS_20261006.jsonl', r / 'admin/ACCESS_20261006.jsonl')).start()
rc, s, out, err = tool('look41.py', r, 17)
show('6 labels opened after 4 s; the look asked to stay 17 s came back after %s s, exit %s' % (s, rc), *out.splitlines()[-4:])

# 4: words
for i, words in enumerate(('accept', '06 accept', '20261006 accept')):
    r = cut('C_again_03', 'four%d' % i, gone('20261006', 'EXIT', 'HANDED', 'CHECK') + gone('20261007') + gone('20261008') + JOINT + ('STATE_20261006_02', 'STATE_20261006_03', 'ORDER_'))
    w = OUT / ('words%d.txt' % i)
    w.write_text(words, 'utf-8')
    rc, s, out, err = tool('answer41.py', r, 'HOLD_20261006_01.json', 'accept', 'owner', w)
    print('## 4 the owner says %r: exit %s %s' % (words, rc, (out or err).splitlines()[-1][-90:]))

# 11: 07 over, 08 never started
r = cut('plain_03', 'eleven', gone('20261008') + JOINT)
for alive in (None, set()):
    lines, code, _ = look(r, alive)
    print('## 11 07 over, 08 not started, processes', alive, '-> exit', code)
print('   ', tool('look41.py', r)[2].splitlines()[-1])

# 5: a question and a full disk; finish by the session over and over
last = 'lasting_03'
r = cut(last, 'five', gone('20261006', 'EXIT', 'HANDED', 'CHECK') + gone('20261007') + gone('20261008') + JOINT + ('ORDER_', 'HOLD_20261006_02'))
lines, code, _ = look(r, None, 5e8)
show('5 records_open and 0.5 GB free: exit %s' % code, *[x for x in lines if 'why' in x or 'free' in x or 'finish' in x])
h = J(r / 'admin/HOLD_20261006_01.json')
for k in (1, 2, 3, 4):
    if k > 1:
        (r / ('admin/HOLD_20261006_%02d.json' % k)).write_bytes(json.dumps(dict(h, at='later %d' % k)).encode())
    rc, s, out, err = tool('answer41.py', r, 'HOLD_20261006_%02d.json' % k, 'finish', 'session')
    print('   5 finish number', k, 'by the session at the same place: exit', rc)
for k, word in ((5, 'stage'), (6, 'stage')):
    (r / ('admin/HOLD_20261006_%02d.json' % k)).write_bytes(json.dumps(dict(h, at='later %d' % k, state='stage_failed', allowed=['stage', 'end'], fault=dict(kind='OSError', category='none', where=[]))).encode())
    rc, s, out, err = tool('answer41.py', r, 'HOLD_20261006_%02d.json' % k, 'stage', 'session')
    print('   5 stage number', k - 4, 'by the session: exit', rc, (err or '').splitlines()[-1:] )

# 8: two questions, one text
r = cut(last, 'eight', gone('20261006', 'EXIT', 'HANDED', 'CHECK') + gone('20261007') + gone('20261008') + JOINT + ('ORDER_',))
for k in (1, 2):
    n = 'HOLD_20261006_%02d.json' % k
    rc, s, out, err = tool('answer41.py', r, n, 'accept', 'owner', OUT / 'words2.txt')
    print('## 8', n, J(r / 'admin' / n)['state'], J(r / 'admin' / n)['at'], '-> exit', rc)

# 17: the fields at the second question about C
for run in sorted(p.name for k in ('not_whole', 'C_moved', 'no_C', 'C_again') for p in V.glob(k + '_[0-9]*')):
    for p in sorted((V / run / 'root/admin').glob('HOLD_*_02.json')):
        x = J(p)
        if x['state'] == 'C_failed':
            print('## 17', run, p.name, {k: v for k, v in x['fault'].items() if k != 'where'})

# 19: the folder orders
r = cut('C_again_03', 'nineteen', gone('20261006', 'EXIT', 'HANDED', 'CHECK') + gone('20261007') + gone('20261008') + JOINT + ('STATE_20261006_02', 'STATE_20261006_03'))
a = look(r, None)[1]
(r / 'orders').rename(r / 'orders_away')
print('## 19 exit with orders/ there', a, 'and with orders/ away', look(r, None)[1])

# 20: sealed on the spare disk alone
rev = sorted(p.name for p in V.glob('review_*') if (p / 'root/admin/HANDED_20261008.json').exists())[-1]
r = cut(rev, 'twenty', ('EXIT_20261008', 'HANDED_20261008', 'CHECK_20261008') + JOINT)
lines, code, reached = look(r, None, 3e9)
show('20 %s, 3 GB free: exit %s, reached %s' % (rev, code, reached), *[x for x in lines if '20261008' in x])
print('   on the spare disk:', [json.loads(x)['arm'] for x in next((V / rev / 'spare').glob('*/STORE_20261008.jsonl')).read_text().splitlines()])

# 9: what the head of F_decision holds
p = next((V / 'plain_03/root/records_20261006').glob('stage_01/F_decision'))
with p.open('rb') as f:
    head = json.loads(f.readline())
print('## 9 head of F_decision:', sorted(head), '| chosen N6, first fold, names only:', sorted(head['chosen']['N6'][0]), '| source there:', 'source' in head)

# 21: one more file in the program folder
import release41
shutil.copytree(Q / 'code', OUT / 'code')
same = release41.tree(OUT / 'code') == set(release41.manifest(OUT / 'code')), len(release41.manifest(OUT / 'code'))
pins = release41.manifest(OUT / 'code')
shutil.copy(W / 'look41.py', OUT / 'code/look41.py')
print('## 21 before', same, '| with look41.py put there tree == manifest of the release:', release41.tree(OUT / 'code') == set(pins))

# 7: three deaths, what the look says
for name, run, drop, n in (('no ACCESS', 'plain_03', gone('20261006', 'ACCESS', 'STORE', 'STATE', 'CHECK', 'HANDED'), None), ('F_product sealed', 'plain_03', gone('20261006', 'STATE', 'CHECK', 'HANDED'), 5), ('F_product not sealed', 'plain_03', gone('20261006', 'STATE', 'CHECK', 'HANDED'), 1)):
    r = cut(run, 'seven_' + name.replace(' ', '_'), drop + gone('20261007') + gone('20261008') + JOINT)
    e = r / 'admin/EXIT_20261006_01.json'
    e.write_bytes(json.dumps(dict(J(e), rc=10 if n is None else -9)).encode())
    if n:
        unsealed(r, '20261006', n)
    lines, code, _ = look(r, set())
    show('7 %s: exit %s' % (name, code), *[x for x in lines if '20261006' in x and 'prelabel' not in x])
