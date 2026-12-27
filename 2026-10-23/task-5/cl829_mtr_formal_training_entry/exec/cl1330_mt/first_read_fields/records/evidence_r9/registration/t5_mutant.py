"""Are the three properties of supplement 05 asked for by check_extra39 on their own, or only through the repeat of the same program?
The joint program is changed in this process: (b) together() leaves the replicate means in, (c) ABSENT holds 0. Then the joint step, the
writer and check_extra39 are run as run_joint39.py does."""
import json, inspect, sys
from pathlib import Path
import made38 as d
import check_extra39 as X, mtr_sink39 as sink, projection39 as P, endpoint39 as E, staged_r9 as staged
import mtr_parent29, paper29, run_sink_r1 as base
from fit29 import dual
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
OUT = W / 'ff9_rev1' / ('mutant_%d' % len(list((W / 'ff9_rev1').glob('mutant_*'))))
J = lambda p: json.loads(Path(p).read_bytes()); OUT.mkdir()
folders = [W / 'ff9_t4' / s for s in ('s06', 's07', 's08')]
seeds = [(J(f / 'receipts.json')['handed'], [f]) for f in folders]
def lists(x):
    if isinstance(x, dict):
        for v in x.values(): yield from lists(v)
    elif isinstance(x, list):
        yield len(x)
        for v in x: yield from lists(v)
def whole(name):
    parts = {h['seed']: staged.restore(h, lambda arm, f=f: (f / arm).read_bytes(), d.index) for (h, _), f in zip(seeds, folders)}
    r = staged.combined(parts, d.ids, d.draws, d.index); staged.beside(r, parts, d.ids); p = staged.paired(r, parts, d.draws)
    ticks = iter(range(1000, 2000)); o = base.Origin(OUT / name)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(ticks), offered=d.SEEDS, paired=p)[0]
    v = X.verdict(o.root, seeds)
    size = {k: max(lists(J(o.root / sink.NAMES[k])), default=0) for k in ('statistics', 'projection', 'profile', 'endpoint', 'certificate')}
    print('%-46s writer %s, check_extra39 -> %d %s | longest list per member %s' % (name, rc, v[0], v[1][:2], size))
    return o.root
whole('program as delivered')
src = inspect.getsource(E.together)
old = "{k: v for k, v in d.items() if k != 'replicates'}"
assert old in src
right = E.together
exec(compile(src.replace(old, 'dict(d)'), 'mutant', 'exec'), E.__dict__)
root = whole('b together() keeps the means')
print('   seed 06 in the joint file holds', len(J(root / sink.NAMES['endpoint'])['seeds']['20261006']['replicates']), 'replicate rows')
E.together = right
keep = dict(P.ABSENT)
P.ABSENT.update(fixed6=0, magnitude_motion=0)
root = whole('c ABSENT holds 0 in the joint step')
print('   absent at the top of the joint file:', J(root / sink.NAMES['projection'])['absent'])
P.ABSENT.clear(); P.ABSENT.update(keep)
