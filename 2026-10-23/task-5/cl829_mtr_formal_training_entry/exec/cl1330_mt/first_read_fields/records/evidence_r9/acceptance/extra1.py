"""Review 2. check_extra39 on every combination of gate, C and offered. Usage: extra1.py <seeds folder> <new folder>"""
import copy
import itertools
import json
import sys
from pathlib import Path
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import made35 as d
import check_extra39 as X
import staged_r9 as staged
import mtr_sink39 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual

W, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir()
N = sink.NAMES
name = dict(zip(d.SEEDS, ('s06', 's07', 's08')))


def state(seed, kind):
    """kind: C (passes, C there), no (passes, C not offered), broke (passes, its C stream failed), x (gate failed)."""
    f = W / (name[seed] + '_refused' * (kind == 'x'))
    h = json.loads((f / 'receipts.json').read_bytes())['handed']
    if kind in ('no', 'broke'):
        h = copy.deepcopy(h)
        for k in ('C', 'C_product', 'C_profile'):
            h['receipts'].pop(k)
        if kind == 'broke':
            h['failure'] = 'ValueError'
    return h, [f]


def joint(seeds):
    parts = {}
    for h, (f,) in seeds:
        parts[h['seed']] = staged.restore(h, lambda arm: (f / arm).read_bytes(), d.index)
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, d.ids)
    return r, staged.paired(r, parts, d.draws)


def write(where, r, p, offered):
    origin = base.Origin(out / where)
    ticks = iter(range(1000, 2000))
    sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=offered, paired=p)
    return origin.root


if __name__ == '__main__':
    wrong = 0
    for i, kinds in enumerate(itertools.combinations_with_replacement(('C', 'no', 'broke', 'x'), 3)):
        seeds = [state(s, k) for s, k in zip(d.SEEDS, kinds)]
        r, p = joint(seeds)
        passers = [s for s, k in zip(d.SEEDS, kinds) if k != 'x']
        have = [s for s, k in zip(d.SEEDS, kinds) if k == 'C']
        for j, (what, offered) in enumerate((('all', d.SEEDS), ('passers', passers), ('with C', have))):
            root = write('%d_%d' % (i, j), r, p, offered)
            code, bad, held = X.verdict(root, seeds)
            want = 3 if len(have) < len(passers) else 2
            ok = code == want and not bad and sum(x.startswith('C of') for x in held) == len(passers) - len(have)
            wrong += not ok
            print('ok  ' if ok else 'LOOK', kinds, 'offered', what, '| code', code, 'expected', want, '|', bad[:4], [x for x in held if x.startswith('C of') or 'reading' in x or 'endpoint' in x])
    print('not as documented:', wrong)
