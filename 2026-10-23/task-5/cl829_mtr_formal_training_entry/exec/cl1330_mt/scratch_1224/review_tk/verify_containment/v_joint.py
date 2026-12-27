"""Own check of findings 1, 2 and 5: the joint step of plain_06 with a fault in the supplement that comes back (also in the acceptance) or that passes. Writes only below argv[1]."""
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
import check_extra42 as X
import common41 as c
import mtr_parent29
import mtr_sink40 as sink
import paper29
import staged_r11 as staged
from fit29 import dual, executed29, gain20
from store41 import Aggregate

SEEDS = c.SEEDS
J = lambda p: json.loads(Path(p).read_bytes())
OUT = HERE / sys.argv[1]
OUT.mkdir()
states = {s: J(RUN / ('admin/HANDED_%d.json' % s)) for s in SEEDS}
there = Path(J(RUN / 'admin/JOINT_step_01.json')['folder'])
right = staged.fitted24.after_joint, staged.three.attach_executed


def reader(folders):
    def read(arm):
        p, = [Path(f) / arm for f in folders if (Path(f) / arm).exists()]
        return p.read_bytes()
    return read


def raises(e):
    def act(*a, **k):
        raise e
    return act


def step(name, after=None, attach=None, passes=False):
    folder = OUT / name
    folder.mkdir()
    index = states[SEEDS[0]]['handed']['index']
    parts = {s: staged.restore(states[s]['handed'], reader(states[s]['folders']), index) for s in SEEDS}
    ids = tuple(r['sid'] for r, _ in X.R.journal(reader(states[SEEDS[0]]['folders'])('F'), [], 'F')[1])
    draws = c.registered(len(ids))
    staged.fitted24.after_joint, staged.three.attach_executed = after or right[0], attach or right[1]
    result = staged.combined(parts, ids, draws, index)
    staged.beside(result, parts, ids)
    a = Aggregate(folder)
    rc, note, pins = sink.finish(result, dual.COLUMNS, paper29, mtr_parent29, a, a, time.time_ns, offered=SEEDS, paired=staged.paired(result, parts, draws))
    if passes:
        staged.fitted24.after_joint, staged.three.attach_executed = right
    code, bad, held = X.verdict(folder, [(states[s]['handed'], states[s]['folders']) for s in SEEDS])
    staged.fitted24.after_joint, staged.three.attach_executed = right
    kind = result.internal.get('gain24_failure')
    everything = b''.join(p.read_bytes() for p in folder.iterdir()) + json.dumps([rc, note, pins, code, bad, held]).encode()
    print('== %s: kept in memory %s; stands in a member, the receipt or the acceptance: %s; status %s, note %r' % (name, kind, bool(kind) and kind.encode() in everything, rc, note))
    print('   acceptance', code, '| exit of the joint step', 0 if code in (0, 2, 3) else 1)
    for x in bad:
        print('     ABSENT', x[:170])
    print('   main table as without a fault:', (folder / 'MTR_F_MAIN_PRIVATE.tsv').read_bytes() == (there / 'MTR_F_MAIN_PRIVATE.tsv').read_bytes(),
          '| supplement as without a fault:', (folder / 'MTR_F_SUPPLEMENT_PRIVATE.tsv').read_bytes() == (there / 'MTR_F_SUPPLEMENT_PRIVATE.tsv').read_bytes())


step('no_fault')
step('conflict_comes_back', after=raises(gain20.Conflict('original identity, support or score conflict')))
step('memory_comes_back', after=raises(MemoryError('x')))
step('memory_passes', after=raises(MemoryError('x')), passes=True)
step('attach_comes_back', attach=raises(MemoryError('x')))
step('attach_passes', attach=raises(MemoryError('x')), passes=True)
step('given_again_behind_it')

print('== what leaves executed29.attach for damaged seeds')
index = states[SEEDS[0]]['handed']['index']
parts = {s: staged.restore(states[s]['handed'], reader(states[s]['folders']), index) for s in SEEDS}
ids = tuple(r['sid'] for r, _ in X.R.journal(reader(states[SEEDS[0]]['folders'])('F'), [], 'F')[1])
result = staged.combined(parts, ids, c.registered(len(ids)), index)
side, products = result.internal['gain24'], {s: parts[s].product for s in SEEDS}
report = dict(result.internal, gain24={k: v for k, v in side.items() if not k.startswith('executed')})
good = {s: parts[s].executed for s in SEEDS}
odd = [None, 'x', 3, [], {}, {'absent': 'why'}] + [dict(good[SEEDS[1]], **{k: v}) for k in good[SEEDS[1]] for v in (None, 'x', float('nan'), float('inf'), 1e308, -1e308, 0, [], True)]
said, out = {}, []
for x in odd:
    try:
        r = staged.three.attach_executed(report, products, dict(good, **{SEEDS[1]: x}))
        said[r['executed_status']] = said.get(r['executed_status'], 0) + 1
    except Exception as e:
        out.append((type(e).__name__, str(x)[:80]))
print('   tried', len(odd), '| status', said, '| exceptions that got out', out)
