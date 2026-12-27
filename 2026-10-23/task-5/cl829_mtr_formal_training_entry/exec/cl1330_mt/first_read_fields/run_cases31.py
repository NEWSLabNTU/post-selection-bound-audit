"""What must be refused or survived. Starts from the sealed records of three made-up seeds, so nothing is read again.
Usage: run_cases31.py <new folder> <06> <07> <08 folders, all passing> <06 folder whose F_statistics write failed>
       <07 folder with the gate refused> <reference folder> <reference folder with the C stream of 06 broken>
       <06 folders: C stream broken, C_product write failed, first F_product write failed, both failed>"""
import copy
import json
import math
import sys
from pathlib import Path

import made31 as d
import check_statistics31
import fields31
import staged_r3 as staged
import mtr_sink31 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual

out, good, lost, refused, ref = Path(sys.argv[1]), [Path(x) for x in sys.argv[2:5]], *map(Path, sys.argv[5:8])
refC, broke, noseries, second, neither = map(Path, sys.argv[8:13])
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES


def part(folder):
    return staged.restore(J(folder / 'receipts.json')['handed'], lambda arm: (folder / arm).read_bytes(), d.index)


def joint(folders):
    parts = {p.seed: p for p in map(part, folders)}
    r = staged.combined(parts, d.ids, d.draws, d.index)
    return r, staged.paired(r, parts, d.draws)


def write(name, r, p, refuse=(), interrupt=(), fail=()):
    origin = base.Origin(out / name, refuse=refuse, interrupt=interrupt)
    ticks = iter(range(1000, 2000))
    try:
        rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(fail), lambda: next(ticks),
                         offered=d.SEEDS, paired=p)[0]
    except KeyboardInterrupt:
        rc = 'interrupt passed on'
    return rc, origin.root, J(origin.root / N['exit'])


def tables(root):
    return tuple(d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement'))


r, p = joint(good)
main = tuple(d.H((ref / 'aggregate' / N[k]).read_bytes()) for k in ('primary', 'supplement'))
verdict = lambda root: check_statistics31.verdict(root / N['statistics'])[0]

# 0. must pass
rc, root, e = write('ok', r, p)
d.check('0 good: status, tables, acceptance', (rc, tables(root) == main, verdict(root)), (0, True, 0))

# 1. a seed or one field absent: the acceptance check must refuse, the tables stay
body = J(root / N['statistics'])
for name, change in (('one seed', lambda b: b['gates'].pop('20261007')),
                     ('one field', lambda b: b['gates']['20261008'].pop('holdout_R2')),
                     ('one quantity', lambda b: b['gates']['20261006']['alignment_raw_U32'].pop('q75')),
                     ('one band end', lambda b: b['gates']['20261006']['W'].update(ci95=[1.0, None])),
                     ('one value not finite', lambda b: b['gates']['20261006']['W'].update(mean={'nonfinite': 'nan'})),
                     ('one name outside the 19', lambda b: b['gates']['20261007'].pop('Hcomb')),
                     ('results beside the tables', lambda b: b['beside_the_tables'].update(
                         {'absent': 'KeyError'}) or b['beside_the_tables'].pop('passers')),
                     ('item 12a', lambda b: b['beside_the_tables'].pop('item_12a')),
                     ('the F-C pairs', lambda b: b['beside_the_tables'].update(certificate_pairs=None)),
                     ('a cell of three with values, outside the 19', lambda b: b['gates']['20261006']['Hdel'].update(n=3)),
                     ('one seed, another in its place', lambda b: b['gates'].update(
                         {'20261007': b['gates']['20261006']}))):
    b = copy.deepcopy(body)
    change(b)
    f = out / ('absent %s.json' % name)
    f.write_bytes(sink.wire(b))
    code, absent, held = check_statistics31.verdict(f)
    d.check('1 absent %s: refused, one entry named' % name, (code, len(absent)), (1, 1))
d.check('1 no file at all: refused', check_statistics31.verdict(out / 'nothing.json')[0], 1)

# 2. the write of the table fails, in the writer and in a seed's process
for name, kw, want in (('put raises', dict(fail=[N['statistics']]), 'record raised OSError'),
                       ('not bound', dict(refuse=[N['statistics']]), 'not bound')):
    rc, root, e = write('2 ' + name, r, p, **kw)
    d.check('2 %s: status 0, both tables received, C status kept, no second read, failure noted' % name,
            (rc, tables(root) == main, e['certificate_note'], e['second_read_requested'], e['statistics'],
             e['statistics_note']), (0, True, 'recorded', False, None, want))
bad = copy.copy(r)
del bad.gates
rc, root, e = write('2 no gates field', bad, p)
d.check('2 result without the table: status 0, both tables received, acceptance refuses',
        (rc, tables(root) == main, e['statistics_note'], verdict(root)), (0, True, 'record raised AttributeError', 1))
rc, root, e = write('2 interrupt', r, p, interrupt=[N['statistics']])
d.check('2 interrupt while binding it: exit record written first, tables received, interrupt passed on',
        (rc, tables(root) == main, e['status'], e['statistics_note']),
        ('interrupt passed on', True, 0, 'record raised KeyboardInterrupt'))
x = J(lost / 'receipts.json')
d.check('2 a seed process whose table write failed: F and C sealed, failure noted, streams read once',
        (sorted(x['handed']['receipts']), x['handed']['unrecorded'], x['handed']['failure'], x['reads']),
        (['C', 'C_product', 'F', 'F_product'], {'F_statistics': 'OSError'}, None,
         {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}))
q, t = joint([lost] + good[1:])
rc, root, e = write('2 seed table lost', q, t)
d.check('2 and then: status 0, main table and supplement the same bytes, acceptance refuses that seed',
        (rc, tables(root) == main, e['second_read_requested'], verdict(root),
         check_statistics31.verdict(root / N['statistics'])[1]),
        (0, True, False, 1, [(d.SEEDS[0], 'whole table')]))

# 3. the state of C and of the joint inputs after a fault inside a seed's process
q, t = joint([broke] + good[1:])
rc, root, e = write('3 C stream broken', q, t)
own = lambda folder, k: (folder / 'aggregate' / N[k]).read_bytes()
d.check('3 C stream broken after ten windows: tables, C status and statistics the same bytes as the in-memory route',
        [rc] + [(root / N[k]).read_bytes() == own(refC, k) for k in ('primary', 'supplement', 'certificate')]
        + [(root / N['statistics']).read_bytes() == (refC / 'in_memory.json').read_bytes(), verdict(root)],
        [0, True, True, True, True, 0])
d.check('3 and its C status says failed', J(root / N['certificate'])['seeds']['20261006'],
        dict(state='failed', error='ValueError'))
q, t = joint([noseries] + good[1:])
rc, root, e = write('3 C series not written', q, t)
c = J(root / N['certificate'])['seeds']
d.check('3 C read and sealed, its series for the joint step not written: tables kept, status names it, no joint pair',
        (rc, tables(root) == main, c['20261006'], c['20261007']['state'], sorted(map(str, t)), verdict(root)),
        (0, True, dict(state='failed', error='C_product OSError'), 'received', ['20261007', '20261008'], 0))
q, t = joint([second] + good[1:])
rc, root, e = write('3 second write held', q, t)
x = J(second / 'receipts.json')['handed']
d.check('3 first write of the joint inputs failed, second held: same tables, C status and statistics',
        [x['unrecorded'], rc] + [(root / N[k]).read_bytes() == own(ref, k) for k in ('primary', 'supplement', 'certificate')]
        + [(root / N['statistics']).read_bytes() == (ref / 'in_memory.json').read_bytes()],
        [{'F_product': 'OSError'}, 0, True, True, True, True])
x = J(neither / 'receipts.json')
try:
    part(neither)
    got = 'accepted'
except ValueError:
    got = 'refused'
d.check('3 both writes failed: the seed names both, F and C are sealed, the joint step refuses it',
        (sorted(x['handed']['unrecorded']), sorted(x['handed']['receipts']), got),
        (['F_product', 'F_product_2'], ['C', 'C_product', 'F', 'F_statistics'], 'refused'))
x = J(broke / 'receipts.json')['handed']
x['receipts']['C_product'] = 'f' * 64
try:
    staged.restore(x, lambda arm: (broke / arm).read_bytes(), d.index)
    got = 'accepted'
except ValueError:
    got = 'refused'
d.check('3 a state that says C failed and names a C series: refused', got, 'refused')

# 4. a seed that does not pass its gate
q, t = joint([good[0], refused, good[2]])
rc, root, e = write('4 one refused', q, t)
g = J(root / N['statistics'])['gates']['20261007']
d.check('4 one seed refused by the gate: two in the tables, three whole tables stored',
        (rc, e['passers'], len(g) == len(body['gates']['20261007']), g['model_minus_CV']['ci95'][1] > 0, verdict(root)),
        (0, [d.SEEDS[0], d.SEEDS[2]], True, True, 0))
none = copy.copy(q)
none.internal = dict(q.internal, passers=())
rc, root, e = write('4 none passed', none, None)
d.check('4 archive only (no seed passed): no main table, the statistics are still stored',
        (rc, (root / N['primary']).exists(), e['statistics_note'], verdict(root)), (3, False, 'recorded', 0))

# extra: a number that is not finite must not stop the write
odd = copy.copy(r)
odd.gates = copy.deepcopy(r.gates)
odd.gates[d.SEEDS[0]]['H']['mean'] = math.inf
odd.gates[d.SEEDS[0]]['H']['ci95'] = [math.nan, -math.inf]
rc, root, e = write('5 not finite', odd, p)
h = J(root / N['statistics'])['gates']['20261006']['H']
d.check('5 not finite numbers: written by name, everything else unchanged',
        (rc, e['statistics_note'], h['mean'], h['ci95'], tables(root) == main),
        (0, 'recorded', {'nonfinite': 'inf'}, [{'nonfinite': 'nan'}, {'nonfinite': '-inf'}], True))

# extra: a ratio held back for size cannot be worked out from the mean
few = copy.copy(r)
few.internal = copy.deepcopy(r.internal)
few.internal['ratio']['swap', 'donor']['per'][d.SEEDS[1]].update(used=3, empty=d.n - 3)
rc, root, e = write('7 three usable windows', few, p)
h = J(root / N['statistics'])['beside_the_tables']['item_12a']
d.check('7 item 12a with three usable windows: counts only, and no mean of the ratios',
        (h['swap|donor']['per']['20261007'], h['swap|donor']['mean_of_ratios'], h['swap|sign']['mean_of_ratios'] is None),
        (dict(n=d.n, used=3, empty=d.n - 3), None, False))

# extra: a changed byte in a sealed record is refused
raw = bytearray((good[0] / 'F_product').read_bytes())
raw[-1] ^= 1
x = J(good[0] / 'receipts.json')['handed']
try:
    staged.restore(x, lambda arm: bytes(raw) if arm == 'F_product' else
                   (good[0] / arm).read_bytes(), d.index)
    got = 'accepted'
except ValueError:
    got = 'refused'
d.check('6 one changed byte in a seed record', got, 'refused')
sys.exit(d.done())
