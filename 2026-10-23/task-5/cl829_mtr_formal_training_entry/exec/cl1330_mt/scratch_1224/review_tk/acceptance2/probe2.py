"""look41.py on copies of admin/ and orders/ of made-up runs: what it prints of the lines of the acceptance. The CHECK texts come from the present acceptance."""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

MT = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path[:0] = [str(MT / 'first_read_two_kept/code'), str(MT / 'first_read_two_kept/watch')]
import check_records42 as K
import look41

OUT = Path(sys.argv[1])
OUT.mkdir()
RUNS = MT / 'scratch_1224/tk/next_runs2'
canon = lambda x: json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode() + b'\n'


def cut(case, name, drop=()):
    for k in ('admin', 'orders'):
        shutil.copytree(RUNS / case / 'root' / k, OUT / name / k, ignore=lambda d, names: [n for n in names if n.startswith(tuple(drop))] if drop else [])
    return OUT / name


def words(code, f, state, c, held, line):
    return '\n'.join([line] + ['REFUSED ' + x for x in f] + ['C: ' + x for x in c] + ['HELD ' + x for x in held] + ['F %s, C %s' % ('REFUSED' if f else 'ACCEPTED', state)]) + '\n'


def look(r, label, every=False):
    look41.processes = lambda: set()
    lines, codes, _ = look41.look(r, every)
    print('==', label, '| codes', codes)
    for w in lines:
        if '20261006:' in w and ('CHECK' in w or 'F_' in w and 'sealed' not in w or '->' in w) or 'it said' in w or 'joint' in w:
            print('   ', w[:700])


src = RUNS / 'plain_01/root/records_20261006/stage_01'
JOINT = ('START_joint', 'EXIT_joint', 'JOINT', 'joint_')


def check_with(name, text, rc, **handed):
    r = cut('plain_01', name, JOINT)
    k = r / 'admin/CHECK_20261006_01.json'
    k.write_bytes(json.dumps(dict(json.loads(k.read_bytes()), out=text, rc=rc)).encode())
    if handed:
        p = r / 'admin/HANDED_20261006.json'
        p.write_bytes(json.dumps(dict(json.loads(p.read_bytes()), **handed)).encode())
    return r


# S that acted nowhere: every record that says so is changed alike is too much for a probe; the line is made by every_gain itself on such a statistics record
s = K.Seed([src])
s.formal()
bad, held = [], []
K.every_gain(*s.got['F_gain'], dict(s.got, F_statistics=(s.got['F_statistics'][0], dict(s.got['F_statistics'][1], S_choice=np.full(s.n, -1.)))), s.ids, s.rows, bad, held)
v = K.verdict(str(src))
look(check_with('nowhere', words(*v[:4], v[4] + held, v[5]), 0), 'S acted in no window of 06, an accepted seed')

# W1 not met
x = OUT / 'w1'
shutil.copytree(src, x)
h, a = K.record((x / 'F_gain').read_bytes())
a = {k: np.array(q) for k, q in a.items()}
size, j = a['replacements'].astype(int), K.record((x / 'F_statistics').read_bytes())[1]['S_choice']
first, at = np.cumsum(size) - size, np.flatnonzero(j >= 0)
a['gain'][first[at[0]] + int(j[at[0]])] += .01
(x / 'F_gain').write_bytes(canon(h) + b''.join(q.astype('<f8').tobytes() for q in a.values()))
v = K.verdict(str(x))
look(check_with('w1_run', words(*v), v[0]), 'one gain of 06 wrong; acceptance exit %d' % v[0])

# F_decision there and wrong
x = OUT / 'dec'
shutil.copytree(src, x)
h, a = K.record((x / 'F_decision').read_bytes())
a = {k: np.array(q) for k, q in a.items()}
a['projection'][np.flatnonzero(a['projection'])[0]] *= 1000
(x / 'F_decision').write_bytes(canon(h) + b''.join(q.astype('<f8').tobytes() for q in a.values()))
v = K.verdict(str(x))
print('acceptance on it:', v[0], v[1])
look(check_with('dec_run', words(*v), v[0], acceptance=1, judged='a' * 64), 'F_decision of 06 there and wrong; acceptance exit %d' % v[0])

# the joint step with the supplement that failed
look(cut('beside_C_01', 'joint_C'), 'beside_C, joint step over', True)
look(cut('beside_01', 'joint_b'), 'beside, joint step over', True)
