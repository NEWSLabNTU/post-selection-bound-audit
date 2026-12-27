"""Joint step of the finished made-up run plain_06 once more, with faults in the supplement. Writes only below this folder."""
import json
import os
import sys
import time
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
CODE = BASE / 'first_read_two_kept/code'
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path.insert(0, str(CODE))
import numpy as np
import check_extra42 as X
import mtr_parent29
import mtr_sink40 as sink
import paper29
import staged_r11 as staged
from fit29 import dual, executed29, gain20
from store41 import Aggregate

SEEDS = (20261006, 20261007, 20261008)
J = lambda p: json.loads(Path(p).read_bytes())
out = HERE / sys.argv[1]
out.mkdir()
states = {s: J(RUN / ('admin/HANDED_%d.json' % s)) for s in SEEDS}
first = J(RUN / 'admin/JOINT_step_01.json')
there = Path(first['folder'])
seeds = [(states[s]['handed'], states[s]['folders']) for s in SEEDS]


def reader(folders):
    def read(arm):
        p, = [Path(f) / arm for f in folders if (Path(f) / arm).exists()]
        return p.read_bytes()
    return read


def raises(e):
    def act(*a, **k):
        raise e
    return act


right = staged.fitted24.after_joint, staged.three.attach_executed


def step(name, after=None, attach=None, only_writer=False):
    folder = out / name
    folder.mkdir()
    staged.fitted24.after_joint = after or right[0]
    staged.three.attach_executed = attach or right[1]
    index = states[SEEDS[0]]['handed']['index']
    parts = {s: staged.restore(states[s]['handed'], reader(states[s]['folders']), index) for s in SEEDS}
    ids = tuple(r['sid'] for r, _ in X.R.journal(reader(states[SEEDS[0]]['folders'])('F'), [], 'F')[1])
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, len(ids), (20000, len(ids))).astype(np.int16)
    try:
        result = staged.combined(parts, ids, draws, index)
    except BaseException as e:
        print(name, '| combined() raised', type(e).__name__)
        return
    staged.beside(result, parts, ids)
    tables = staged.paired(result, parts, draws)
    a = Aggregate(folder)
    rc, note, pins = sink.finish(result, dual.COLUMNS, paper29, mtr_parent29, a, a, time.time_ns, offered=SEEDS, paired=tables)
    if only_writer:
        staged.fitted24.after_joint, staged.three.attach_executed = right
    code, bad, held = X.verdict(folder, seeds)
    differ = []
    for p in sorted(there.iterdir()):
        x, z = p.read_bytes(), (folder / p.name).read_bytes()
        if p.name == 'MTR_F_EXIT.json':
            x, z = json.loads(x), json.loads(z)
            x.pop('at_ns'), z.pop('at_ns')
        if x != z:
            differ.append(p.name)
    text = b''.join(p.read_bytes() for p in sorted(folder.iterdir()))
    print('\n%s\n  gain24_failure in memory: %s; that word or "gain24" in any member written: %s' % (
        name, result.internal.get('gain24_failure'), [w for w in ('gain24', str(result.internal.get('gain24_failure'))) if w.encode() in text]))
    print('  exit status %d, note %r' % (rc, note))
    print('  members other than in the run without a fault:', differ)
    print('  acceptance', code, '\n    ' + '\n    '.join(x[:200] for x in bad))
    t = (folder / 'MTR_F_SUPPLEMENT_PRIVATE.tsv').read_text().split('\n')
    head = t[0].split('\t')
    for r in t[1:-1]:
        v = r.split('\t')
        print('   ', v[2], 'filled', [h for h, x in zip(head[3:], v[3:]) if x != ''])
    (HERE / 'members.txt').open('a').write(name + '\n')


step('none')
step('after_ValueError', after=raises(ValueError('made-up')))
step('after_Conflict', after=raises(gain20.Conflict('original identity, support or score conflict')))
step('after_MemoryError', after=raises(MemoryError('made-up')))
step('attach_only', attach=raises(ZeroDivisionError('made-up')))
step('after_once_in_the_writer', after=raises(MemoryError('made-up')), only_writer=True)
step('after_KeyboardInterrupt', after=raises(KeyboardInterrupt()))
