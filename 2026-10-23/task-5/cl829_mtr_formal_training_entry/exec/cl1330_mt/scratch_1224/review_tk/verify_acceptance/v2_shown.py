"""Finding 2: what the operator is shown for a seed whose F_gain is wrong, and which way of printing first would break look41. Finding 7: with_without49 on small folders.
Usage: v2_shown.py <new folder>"""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
BASE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
NEW = BASE / 'first_read_two_kept'
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path[:0] = [str(NEW / 'code'), str(NEW / 'watch')]
import check_records42 as K
import staged_r11 as S
import look41
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
seed = 20261006
src = RUN / ('records_%d' % seed) / 'stage_01'
f = OUT / 'records'; f.mkdir()
for p in src.iterdir():
    shutil.copy(p, f / p.name)
(h, v), (hs, vs) = (K.record((src / a).read_bytes()) for a in ('F_gain', 'F_statistics'))
v = dict(v, gain=np.zeros(len(v['gain'])))
(f / 'F_gain').write_bytes(S.wire(h) + b''.join(a.astype('<f8').tobytes() for a in v.values()))
(f / 'F_pick').rename(OUT / 'F_pick_taken_out')
p = subprocess.run([sys.executable, '-B', '-s', str(NEW / 'code/check_records42.py'), str(f)], capture_output=True)
out = p.stdout.decode('utf-8', 'replace').replace('\r\n', '\n')
lines = out.splitlines()
print('acceptance: exit', p.returncode, '| lines', len(lines), '| first', lines[0], '| last', lines[-1])
print('lines about the two:', [(k, x) for k, x in enumerate(lines) if 'F_gain' in x or 'F_pick' in x])
kinds = {}
for x in lines[1:-1]:
    a = ' '.join(x.split()[:2]).rstrip(':,')
    kinds[a] = kinds.get(a, 0) + 1
print('what the held lines are about:', kinds)
root = OUT / 'root'; root.mkdir(); (root / 'orders').mkdir()
shutil.copytree(RUN / 'admin', root / 'admin')
c = root / 'admin' / ('CHECK_%d_01.json' % seed)


def shown(what, text):
    x = json.loads(c.read_bytes())
    c.write_bytes(S.wire(dict(x, rc=p.returncode, out=text)))
    said, codes, _ = look41.look(root, True)
    print('---', what, '| codes', codes)
    print('\n'.join('   ' + x[:330] for x in said if 'seed %d' % seed in x))
    print('   does any line name the two as wrong or absent:', any('NOT TO BE USED' in x or 'absent, it was not kept' in x for x in said))


shown('as the program prints it', out)
about = [x for x in lines[1:-1] if 'F_gain' in x or 'F_pick' in x]
rest = [x for x in lines[1:-1] if x not in about]
shown('the lines about the two in front of the line of the gate', '\n'.join(about + [lines[0]] + rest + [lines[-1]]) + '\n')
shown('the lines about the two directly behind the line of the gate', '\n'.join([lines[0]] + about + rest + [lines[-1]]) + '\n')

print('=== finding 7')


def made(name, leave, joint=True):
    r = OUT / 'pairs' / name / 'x' / 'root'; (r / 'admin').mkdir(parents=True)
    for s in (1, 2, 3):
        d = r / ('records_%d' % s); d.mkdir()
        for k in ('F', 'F_product', 'F_decision', 'F_gain', 'F_pick'):
            if (s, k) not in leave:
                (d / k).write_bytes(k.encode())
        (r / 'admin' / ('HANDED_%d0000000.json' % s)).write_text(json.dumps(dict(folders=[str(d)])))
    if joint:
        (r / 'j').mkdir()
        (r / 'j' / 'MTR_F_EXIT.json').write_text(json.dumps(dict(at_ns=5, a=1))); (r / 'j' / 'T.tsv').write_text('1')
        (r / 'admin' / 'JOINT_step_01.json').write_text(json.dumps(dict(folder=str(r / 'j'))))
    return OUT / 'pairs' / name


every = [(s, k) for s in (1, 2, 3) for k in ('F_gain', 'F_pick')]
old = made('old', every)
for name, leave in (('both everywhere', []), ('F_pick nowhere', [(s, 'F_pick') for s in (1, 2, 3)]), ('F_gain nowhere', [(s, 'F_gain') for s in (1, 2, 3)]),
                    ('one record of one seed', every[1:]), ('seed 3 without both', [(3, 'F_gain'), (3, 'F_pick')]), ('neither', every)):
    a = made(name.replace(' ', '_'), leave)
    q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(NEW / 'rehearsal/with_without49.py'), str(a), str(old), 'x'], capture_output=True, text=True)
    print('%-26s exit %d | %s' % (name, q.returncode, q.stdout.split('\n')[0][:200]))
a, b = made('nj_new', [], False), made('nj_old', every, False)
q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(NEW / 'rehearsal/with_without49.py'), str(a), str(b), 'x'], capture_output=True, text=True)
print('%-26s exit %d | %s' % ('no joint step', q.returncode, q.stdout.split('\n')[0][:200]))
