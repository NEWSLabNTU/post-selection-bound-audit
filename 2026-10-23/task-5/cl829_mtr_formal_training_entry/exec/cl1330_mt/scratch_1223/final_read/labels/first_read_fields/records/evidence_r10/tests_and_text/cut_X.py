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
# 2. the write of the records
f = runs / 's06_C_breaks'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('1 C breaks', q, t)
code, absent, held = accepted(root, [f] + good[1:])
d.check('1 the C stream breaks: F side and the three F analyses same bytes; joint acceptance: right for F, C of this seed named as not there',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ('F', 'F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint')],
         x['handed']['failure'], code, absent, held[0]), ([True] * 6, 'ValueError', 3, [], 'C of 20261006 is not there: its stream failed, ValueError'))
d.check('1 the C stream breaks: its records are accepted for F, C is named as not there', check_records40.verdict(f)[:3], (3, [], 'not there'))
d.check('1 the C stream breaks: nothing of F is open, C is not offered again', (x['unfinished'], x['held']), ([], False))
f = runs / 's06_write_once'
x = J(f / 'receipts.json')['handed']
d.check('2 first write of each record failed, second held', (sorted(x['unrecorded']), [k for k in x['receipts'] if k.endswith('_2')]),
        (['C_profile', 'F_acted', 'F_endpoint', 'F_profile', 'F_projection', 'F_statistics'],
         ['C_profile_2', 'F_acted_2', 'F_endpoint_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2']))
q, t, _ = joint([f] + good[1:])
rc, root, e = write('2 once', q, t)
d.check('2 and then every member has the same content, and the first fault is named', ([rc] + four(root), [bare(J(root / N[k])) == bare(body[k]) for k in body],
        J(root / N['projection'])['records']['20261006']), ([0] + main, [True] * 3, {'F_projection': 'OSError'}))
f = runs / 's06_write_twice'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('2 twice', q, t)
code, absent, held = accepted(root, [f] + good[1:])
d.check('2 both writes of both records failed: the rest untouched, both named, streams read once',
        (rc, four(root) == main, code, [any(a.startswith(w) for a in absent) for w in (S, X, Z, W)], x['reads']['F'],
         x['unfinished']), (0, True, 1, [True] * 4, d.n, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']))
print('       named:', absent)
# finished later: these four, then a seed of which nothing but the two journals was stored
for g, arms in ((f, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']), (runs / 's06_write_none', [a for a in ALL if a not in ('F', 'C')])):
    x, y = J(g / 'receipts.json'), J(g / 'finished.json')
    d.check('2 %s: these exist only in the process, and the parent is told' % g.name, (sorted(x['unfinished']), x['held'],
            sorted(a for a in x['handed']['receipts'] if a in arms or a[:-2] in arms)), (sorted(arms), True, []))
    q, t, _ = joint([g] + good[1:], state='finished.json')
    rc, root, e = write('2 finished ' + g.name, q, t)
    d.check('2 %s: written later on a fresh folder: the seven tables and members as in the good run, accepted' % g.name,
            (y['left'], sorted(p.name for p in (g / 'later').iterdir()), rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in body],
             accepted(root, [g] + good[1:], 'finished.json')[:2], check_records40.verdict(g, g / 'later')[:4]),
            ([], sorted(a + '_3' for a in arms), 0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))
    d.check('2 %s: each array and document has the bytes of the good record' % g.name, [a for a in arms if (g / 'later' / (a + '_3')).read_bytes().replace(
            (a + '_3').encode(), a.encode(), 1) != (good[0] / a).read_bytes()], [])
f = runs / 's06_no_status'
x, y = J(f / 'receipts.json'), J(f / 'finished.json')
q, t, _ = joint([f] + good[1:], state='finished.json')
rc, root, e = write('2 finished no_status', q, t)
d.check('2 all four analyses return something that is not a document: the seed goes on, C is read, all four named, finished later',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['unfinished'], y['left'], rc, four(root) == main,
         [J(root / N[k]) == body[k] for k in body]),
        ([True] * 5, reads_ok, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile'], [], 0, True, [True] * 3))
for k in ('projection', 'profile', 'endpoint'):
    for name, kw, want in (('put raises', dict(fail=[N[k]]), 'record raised OSError'), ('not bound', dict(refuse=[N[k]]), 'not bound')):
        rc, root, e = write('2 %s %s' % (k, name), r, p, **kw)
        d.check('2 writer, %s %s: tables kept, noted, no second read' % (k, name),
                (rc, four(root) == main, e[k], e[k + '_note'], e['second_read_requested']), (0, True, None, want, False))
rc, root, e = write('2 interrupt', r, p, interrupt=[N['projection']])
d.check('2 interrupt while binding the projection: the later members and the exit record are written, interrupt passed on',
        (rc, four(root) == main, e['projection_note'], e['profile_note'], e['endpoint_note']),
        ('interrupt passed on', True, 'record raised KeyboardInterrupt', 'recorded', 'recorded'))
less = copy.copy(r)
del less.projection, less.profile, less.endpoint
rc, root, e = write('2 beside() not called', less, p)
d.check('2 beside() forgotten: tables kept, acceptance refuses', (rc, four(root) == main, accepted(root, good)[0]), (0, True, 1))


def flip(arm):
    def change(folder, name, b):
        return b[:-3] + bytes([b[-3] ^ 1]) + b[-2:] if folder == good[0] and name == arm else b
    return change


for arm, which in (('F_projection', S), ('F_profile', X), ('C_profile', Z), ('F_endpoint', W)):
    q, t, z = joint(good, flip(arm))
    rc, root, e = write('2 changed ' + arm, q, t)
    d.check('2 one changed byte in %s: refused and named, tables kept' % arm, (z[d.SEEDS[0]].unrecorded, four(root) == main,
            any(q.startswith(which) for q in accepted(root, good)[1])), ({arm: 'not restored, ValueError'}, True, True))

q, t, z = joint(good, flip('C_product'))
rc, root, e = write('2 changed C_product', q, t)
d.check('2 one changed byte in C_product: main table and supplement kept, C named as failed',
        (rc, four(root)[:2] == main[:2], z[d.SEEDS[0]].failure, J(root / N['certificate'])['seeds']['20261006']['state']),
        (0, True, 'C_product not restored, ValueError', 'failed'))
d.check('2 one changed byte in C_product: joint acceptance refuses, C named', [x for x in accepted(root, good)[1] if x.startswith('C of')],
        ['C of 20261006: its journal is sealed, but it was not received: C_product not restored, ValueError'])
rc, root, e = write('2 offered forgotten', r, p, offered=())
d.check('2 the parent forgets to name C to the writer: tables kept, acceptance refuses and names the three seeds', (rc,
        [d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement')] == main[:2], [x[:13] for x in accepted(root, good)[1] if x.startswith('C of')]),
        (0, True, ['C of 20261006', 'C of 20261007', 'C of 20261008']))
# 2b. a fault that comes back when the joint step is repeated is missing from both; what is due is asked for all the same
for module, name, want in ((mtr_parent29, 'main_table', 'exit status 6'), (paper29, 'mtr_f', 'exit status 5'), (sink.fields31, 'record', N['statistics'] + ': record raised'),
                           (sink, 'certificate_state', 'C of 20261006: its journal is sealed'), (staged, 'compare', 'C of 20261006: its journal is sealed')):
    right = getattr(module, name)
    setattr(module, name, lambda *a, **k: 1 / 0)
    q, t, _ = joint(good)
    rc, root, e = write('2b ' + name, q, t)
    code, absent, held = check_extra40.verdict(root, [(J(f / 'receipts.json')['handed'], [f]) for f in good])
    setattr(module, name, right)
    d.check('2b %s fails in the joint step and in its repeat alike: refused, named' % name, (code, any(x.startswith(want) for x in absent)), (1, True))
    print('       named:', absent)
fault, endpoint40.together = endpoint40.together, lambda *a: 1 / 0
q, t, z = joint(good)
endpoint40.together = fault
rc, root, e = write('2 endpoint beside raises', q, t)
d.check('2 the joint step of the endpoint aggregates raises: tables, projection and item 12b kept, acceptance refuses',
        (rc, four(root) == main, [J(root / N[k]) == body[k] for k in ('projection', 'profile')], accepted(root, good)[0]),
        (0, True, [True, True], 1))
fault, projection39.together = projection39.together, lambda *a: 1 / 0
q, t, z = joint(good)
projection39.together = fault
rc, root, e = write('2 beside raises', q, t)
d.check('2 the joint step of the projection raises: tables and item 12b kept, acceptance refuses', (rc, four(root) == main,
        J(root / N['profile']) == body['profile'], accepted(root, good)[0]), (0, True, True, 1))
sys.exit(d.done())
