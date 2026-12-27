"""What must be refused, and what a fault must not touch. Starts from sealed made-up seeds; nothing is read again.
Usage: run_refuse40.py <new folder> <folder that holds the seed folders>"""
import copy
import json
import sys
from pathlib import Path

import made40 as d
import numpy as np
import check_extra40
import check_records40
import check_statistics31
import fields31
import projection39
import profile39
import endpoint40
import staged_r10 as staged
import mtr_sink40 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual, executed29

out, runs = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES
good = [runs / x for x in ('s06', 's07', 's08')]
ARMS = ('F', 'F_product', 'F_statistics', 'C', 'C_product')
ALL = ARMS + ('F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')


def joint(folders, change=lambda f, arm, b: b, state='receipts.json'):
    """state='finished.json': a seed that the parent finished later; its new records stand in <folder>/later."""
    parts = {}
    for f in folders:
        done = state if (f / state).exists() else 'receipts.json'
        place = lambda arm: f / arm if (f / arm).exists() or done == 'receipts.json' else f / 'later' / arm
        x = staged.restore(J(f / done)['handed'], lambda arm: change(f, arm, place(arm).read_bytes()), d.index)
        parts[x.seed] = x
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, d.ids)
    return r, staged.paired(r, parts, d.draws), parts


def write(name, r, p, refuse=(), interrupt=(), fail=(), offered=d.SEEDS):
    origin = base.Origin(out / name, refuse=refuse, interrupt=interrupt)
    ticks = iter(range(1000, 2000))
    try:
        rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(fail), lambda: next(ticks),
                         offered=offered, paired=p)[0]
    except KeyboardInterrupt:
        rc = 'interrupt passed on'
    return rc, origin.root, J(origin.root / N['exit'])


HAVE = {}


def accepted(root, folders, state='receipts.json'):
    """check_extra40 on one folder. The repeated joint step of the same three seeds is kept."""
    seeds = []
    for f in folders:
        done = state if (f / state).exists() else 'receipts.json'
        seeds.append((J(f / done)['handed'], [f] + [f / 'later'] * (done == 'finished.json')))
    offered = json.loads((root / N['certificate']).read_bytes())['seeds'] if (root / N['certificate']).exists() else {}
    key = str((sorted(offered), seeds))
    if key not in HAVE:
        try:
            HAVE[key] = check_extra40.rebuild(seeds, [int(x) for x in offered])
        except Exception:
            HAVE[key] = None
    return check_extra40.verdict(root, seeds, HAVE[key])


four = lambda root: [d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement', 'certificate', 'statistics')]
r, p, parts = joint(good)
rc, root, e = write('ok', r, p)
main = four(root)
d.check('0 good: status, acceptance', (rc, accepted(root, good)[:2]), (0, (2, [])))
body = {k: J(root / N[k]) for k in ('projection', 'profile', 'endpoint')}
exit_ok = e
print('contents:', accepted(root, good)[1][:4]); print('last' in body['projection'], str(body['projection'].get('last'))[:120]); sys.exit(d.done())
