"""Review only. staged_r11.combined() on the sealed made-up records, with each half of the supplement failing in the joint step AND in its repetition.
Usage: joint_walk.py <new empty folder> <run root>"""
import gc
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept')
sys.path.insert(0, str(Q / 'code'))
import numpy as np
import common41 as c
import check_extra42 as X
import staged_r11 as staged
from store41 import read_json, wire
OUT, RUN = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
H = lambda b: hashlib.sha256(b).hexdigest()[:12]
seeds = []
for s in X.SEEDS:
    h = J(RUN / 'admin' / ('HANDED_%s.json' % s))
    seeds.append((h['handed'], h['folders']))
offered = [int(s) for s in X.SEEDS]
right = staged.fitted24.after_joint, staged.three.attach_executed, staged.combined
faults = []


def watched(*a, **k):
    r = right[2](*a, **k)
    faults.append(r)
    return r


staged.combined = watched


def raises(kind, text):
    def act(*a, **k):
        raise kind(text)
    return act


stored = RUN / 'joint/a01'
print('stored', {p.name: H(p.read_bytes()) for p in sorted(stored.iterdir())})
for name, after, attach in (('plain', None, None), ('after_joint raises', raises(OverflowError, 'reading 12.345'), None), ('attach raises', None, raises(ZeroDivisionError, 'reading 12.345')),
                            ('attach raises MemoryError', None, raises(MemoryError, 'x'))):
    staged.fitted24.after_joint, staged.three.attach_executed = after or right[0], attach or right[1]
    files = X.rebuild(seeds, offered)
    r = faults[-1]
    lost = {} if r.supplement_fault is None else dict(supplement=c.fault(r.supplement_fault))
    where = OUT / name.replace(' ', '_')
    where.mkdir()
    for k, b in files.items():
        if k:
            (where / k).write_bytes(b)
    e = json.loads(files['MTR_F_EXIT.json'])
    print('==', name, '| exit status', e['status'], e['note'], '| line', lost)
    print('   members', {k: H(b) for k, b in files.items() if k})
    print('   acceptance of what a joint step with the same fault leaves:', X.verdict(where, seeds, files)[:2])
    p = where / 'receipt.json'
    p.write_bytes(wire(dict(lost, acceptance=1, folder='x')))
    print('   read back by parent41.done:', sorted(read_json(p)))
    print('   first supplement rows', files['MTR_F_SUPPLEMENT_PRIVATE.tsv'].decode().splitlines()[1][:260])

# no seed passed, and one: the same call with the gates turned
staged.fitted24.after_joint, staged.three.attach_executed = right[:2]
n = None
for passing in ((), (20261007,), (20261006, 20261008)):
    parts = {}
    for state, folders in seeds:
        def read(arm):
            p, = [Path(f) / arm for f in folders if (Path(f) / arm).exists()]
            return p.read_bytes()
        x = staged.restore(state, read, state['index'])
        if x.seed not in passing:
            x.product = NS(gate=dict(x.product.gate, **{'pass': False}))
            x.native27 = x.executed = x.item_12a = None
        parts[x.seed] = x
        n = len(x.errors)
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n))
    ids = tuple('w%05d' % i for i in range(n))
    r = right[2](parts, ids, draws, seeds[0][0]['index'])
    m = X.Memory()
    staged.beside(r, parts, ids)
    paired = staged.paired(r, parts, draws)
    status = X.sink.finish(r, X.dual.COLUMNS, X.paper29, X.mtr_parent29, m, m, lambda: 0, offered=offered, paired=paired)
    print('passing', passing, '| fault', r.supplement_fault, '| gain24', None if r.internal['gain24'] is None else sorted(r.internal['gain24']), '| status', status[:2], '| members', len(m.files))
print('windows', n)
