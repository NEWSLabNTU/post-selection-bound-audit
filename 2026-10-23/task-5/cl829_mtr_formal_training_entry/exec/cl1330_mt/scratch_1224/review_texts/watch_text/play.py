"""Plays cases of the watch instruction with look41.py and answer41.py on copies of made-up runs. Usage: play.py <new folder below this one>"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

W = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/watch')
V = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2')
OUT = Path(__file__).resolve().parent / sys.argv[1]
OUT.mkdir()
sys.path.insert(0, str(W))
sys.dont_write_bytecode = True
import look41

J = lambda p: json.loads(Path(p).read_bytes())


def cut(run, name, drop=()):
    new = OUT / name
    for k in ('admin', 'orders'):
        shutil.copytree(V / run / 'root' / k, new / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))] if drop else [])
    return new


def tool(name, *a):
    t = time.time()
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(W / name), *map(str, a)], capture_output=True, text=True, encoding='utf-8')
    return r.returncode, round(time.time() - t, 1), r.stdout, r.stderr


def look(r, alive, free=None):
    look41.processes = lambda: alive
    disk = look41.shutil.disk_usage
    if free is not None:
        look41.shutil.disk_usage = lambda p: disk(p)._replace(free=free)
    try:
        lines, code, reached = look41.look(r)
    finally:
        look41.shutil.disk_usage = disk
    return code, lines, reached


def argv(r, n):
    return tuple(J(r / ('admin/START_%s.json' % n))['argv'])


KINDS = ('START', 'EXIT', 'ACCESS', 'STORE', 'STATE', 'HOLD', 'CHECK', 'HANDED')
S8 = tuple('%s_20261008' % k for k in KINDS) + ('START_joint', 'EXIT_joint', 'JOINT')
S7 = tuple('%s_20261007' % k for k in KINDS)


def show(title, code, lines, words=()):
    print('##', title, '| exit', code)
    for x in lines:
        if not words or any(w in x for w in words):
            print('     ', x[:420])


# A  06 was let go on by the owner (C given up, or no EXIT); 07 is open and F_product is not sealed
r = cut('plain_03', 'A', S8 + ('EXIT_20261007', 'HANDED_20261007', 'CHECK_20261007', 'STATE_20261007'))
p = r / 'admin/HANDED_20261006.json'
p.write_bytes(json.dumps(dict(J(p), judged='a' * 64, open=['C'], acceptance=3)).encode())
q = r / 'admin/STORE_20261007.jsonl'
q.write_bytes(q.read_bytes().split(b'\n')[0] + b'\n')
rc, s, out, err = tool('look41.py', r, 25)
show('A1 look41.py with 25 s to stay: came back after %s s' % s, rc, out.splitlines(), ('seed', 'EVENT', 'nothing'))
code, lines, _ = look(r, {argv(r, '20261007_01')})
print('   A1 07 alive ->', code)
code, lines, _ = look(r, set())
show('A2 07 is dead without EXIT', code, lines, ('20261007',))
(r / 'admin/EXIT_20261007_01.json').write_bytes(json.dumps(dict(at='now', rc=-9, seconds=1, peak_mb=1)).encode())
code, lines, _ = look(r, set())
show('A3 07 ended with -9', code, lines, ('20261007_01',))

# A4  07's gate failed under all: the program has already started 08
r = cut('plain_03', 'A4', ('EXIT_20261008', 'HANDED_20261008', 'CHECK_20261008', 'STATE_20261008', 'START_joint', 'EXIT_joint', 'JOINT'))
p = r / 'admin/CHECK_20261007_01.json'
p.write_bytes(json.dumps(dict(J(p), out=J(p)['out'].replace('gate passed', 'gate failed').replace('C accepted', 'C accepted or not due (gate failed)'))).encode())
q = r / 'admin/STORE_20261008.jsonl'
q.write_bytes(q.read_bytes().split(b'\n')[0] + b'\n')
rc, s, out, err = tool('look41.py', r, 25)
show('A4 08 open, 07 gate failed, 25 s to stay: came back after %s s' % s, rc, out.splitlines(), ('seed', 'EVENT', 'nothing'))

# B  does the look come back when the labels of a seed are opened
r = cut('plain_03', 'B', S7 + S8 + ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006', 'STORE_20261006', 'ACCESS_20261006'))
t = time.time()
z = subprocess.Popen([sys.executable, '-B', '-s', '-X', 'utf8', str(W / 'look41.py'), str(r), '30'], stdout=subprocess.PIPE, text=True, encoding='utf-8')
time.sleep(7)
shutil.copy(V / 'plain_03/root/admin/ACCESS_20261006.jsonl', r / 'admin/ACCESS_20261006.jsonl')
opened = time.time() - t
out, _ = z.communicate()
show('B labels opened after %.0f s, the look came back after %.0f s of 30' % (opened, time.time() - t), z.returncode, out.splitlines(), ('seed', 'nothing', 'EVENT'))

# C  the owner's words
for name, words in (('c1', 'accept'), ('c2', '06 accept'), ('c3', '06：接受'), ('c4', '20261006 accept')):
    r = cut('C_again_03', name, S7 + S8 + ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006_02', 'STATE_20261006_03', 'ORDER_'))
    (OUT / (name + '.txt')).write_text(words, 'utf-8')
    rc, s, out, err = tool('answer41.py', r, 'HOLD_20261006_01.json', 'accept', 'owner', OUT / (name + '.txt'))
    print('## C words %r -> exit' % words, rc, (out or err).splitlines()[-1][-160:])

# D  a death while the program waits (differs_02): the state before the closing, then the one the closing writes
r = cut('differs_02', 'D', S7 + S8 + ('START_20261006_02', 'START_20261006_03', 'EXIT_20261006', 'HANDED', 'CHECK', 'ORDER_20261006_close', 'STATE_20261006_02'))
print('## D states before the line is given again', sorted(x.name for x in (r / 'admin').glob('STATE_20261006*')))
rc, s, out, err = tool('answer41.py', r, 'STATE_20261006_01.json', 'accept', 'owner', OUT / 'c4.txt')
print('   accept on it ->', rc, (out or err).splitlines()[-1][-200:])
shutil.copy(V / 'differs_02/root/admin/STATE_20261006_02.json', r / 'admin/STATE_20261006_02.json')
rc, s, out, err = tool('answer41.py', r, 'STATE_20261006_02.json', 'accept', 'owner', OUT / 'c4.txt')
print('   after the closing has written STATE_02, accept on it ->', rc, (out or err).splitlines()[-1][-200:])
r = cut('c_pass_02', 'D2', S7 + S8 + ('START_20261006_02', 'START_20261006_03', 'EXIT_20261006_02', 'EXIT_20261006_03', 'HANDED', 'CHECK', 'ORDER_20261006_close', 'STATE_20261006_01'))
print('## D2 died while C was read: states', sorted(x.name for x in (r / 'admin').glob('STATE_20261006*')))
code, lines, _ = look(r, set())
show('D2 what the look says', code, lines, ('20261006',))
rc, s, out, err = tool('answer41.py', r, 'STATE_20261006_01.json', 'accept', 'owner', OUT / 'c4.txt')
print('   accept on STATE_01 ->', rc, (out or err).splitlines()[-1][-160:])
for n in ('02', '03'):
    print('   what the program said at start', n, [json.loads(x).get('state') for x in (V / 'c_pass_02/root/admin' / ('20261006_%s.out' % n)).read_text().splitlines()])

# E  the parent refused or died between two steps of all
r = cut('plain_03', 'E', S8)
rc, s, out, err = tool('look41.py', r)
show('E 07 over, 08 never started, no parent', rc, out.splitlines(), ('20261007', 'nothing', 'EVENT'))

# F  a full disk and a question at once; what the look prints of windows
r = cut('spent_03', 'F', ('ORDER', 'EXIT_20261006'))
p = r / 'admin/HOLD_20261006_01.json'
p.write_bytes(json.dumps(dict(J(p), windows={'file_unreadable, line 267': 1}, fault=dict(kind='Refused', category='file_unreadable', where=[['labels41.py', 262, 'scan'], ['store41.py', 38, 'need']]))).encode())
code, lines, _ = look(r, None, 5e8)
show('F question and 0.5 GB free', code, lines, ('HOLD', 'why', 'stage', 'end', 'free', 'windows'))

# G  the second question about C where the stage given again was not whole
code, lines, _ = look(cut('not_whole_02', 'G', S7 + S8 + ('START_20261006_02', 'START_20261006_03', 'EXIT_20261006', 'HANDED', 'CHECK', 'ORDER_20261006_close', 'STATE_20261006_02')), None)
show('G C_failed twice, second question', code, lines, ('HOLD', 'why', 'stage', 'accept'))

# I  two questions, one text of the owner
r = cut('lasting_03', 'I', S7 + S8 + ('EXIT_20261006', 'HANDED', 'CHECK', 'ORDER'))
for h in ('HOLD_20261006_01.json', 'HOLD_20261006_02.json'):
    rc, s, out, err = tool('answer41.py', r, h, 'accept', 'owner', OUT / 'c4.txt')
    print('## I', h, J(r / 'admin' / h)['state'], '->', rc, (out or err).splitlines()[-1][-150:])

# K  F_product sealed on the spare disk alone
r = cut('review_03', 'K', ('EXIT_20261008', 'HANDED_20261008', 'CHECK_20261008', 'START_joint', 'EXIT_joint', 'JOINT'))
code, lines, _ = look(r, None)
show('K 08 of review_03', code, lines, ('seed 20261008',))
