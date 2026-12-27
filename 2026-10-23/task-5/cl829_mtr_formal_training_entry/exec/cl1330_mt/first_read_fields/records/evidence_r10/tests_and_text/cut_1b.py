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

bare = lambda z: {k: v for k, v in z.items() if k != 'records'}
reads_ok = {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}
# 1. a fault inside either analysis, in the stream or in the computation, or a wrong number in it
S, X, Z, W = 'projection 20261006', 'item 12b, arm F, 20261006', 'item 12b, arm C, 20261006', 'endpoint 20261006'
REC = {S: 'F_projection', X: 'F_profile', Z: 'C_profile', W: 'F_endpoint'}
# 1b. supplement 06, item 5: the record of the acts fails, when it is formed and when it is written
late = 'F_acted_3'                              # the first two names were used up by the two tries, whichever way they failed
for name, why, says in (('acted_call', 'ValueError', 'absent'), ('acted_write', 'OSError', 'not readable, JSONDecodeError')):   # a write that fails leaves half a file
    f = runs / ('s06_' + name)
    x, y = J(f / 'receipts.json'), J(f / 'finished.json')
    d.check('1b %s: every other record same bytes, every stream read once, F_acted alone named and still in the process' % name,
            ([a for a in ALL if a != 'F_acted' and (f / a).read_bytes() != (good[0] / a).read_bytes()], x['reads'], x['unfinished'], x['held'],
             x['handed']['unrecorded']['F_acted']), ([], reads_ok, ['F_acted'], True, why))
    q, t, _ = joint([f] + good[1:])
    rc, root, e = write('1b ' + name, q, t)
    d.check('1b %s: main table and all others same bytes, no second read, the joint acceptance does not need the flags' % name,
            (rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in body], e['second_read_requested'], accepted(root, [f] + good[1:])[:2]),
            (0, True, [True] * 3, False, (2, [])))
    d.check('1b %s: the acceptance of the seed refuses and names it' % name, check_records40.verdict(f)[:3], (1, ['F_acted: ' + says], 'accepted'))
    d.check('1b %s: written later from memory, same bytes but for its name, and accepted' % name, (y['left'], y['reads'], [p.name for p in (f / 'later').iterdir()],
            (f / 'later' / late).read_bytes().replace(late.encode(), b'F_acted', 1) == (good[0] / 'F_acted').read_bytes(), check_records40.verdict(f, f / 'later')[:4]),
            ([], reads_ok, [late], True, (0, [], 'accepted', [])))
sys.exit(d.done())
