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
for name, stage, category, which in (
        ('paths_stream', 'stream', 'unexpected_ValueError', S), ('paths_compute', 'compute', 'unexpected_ValueError', S),
        ('bias_stream', 'stream', 'unexpected_ValueError', X), ('bias_compute', 'compute', 'unexpected_ValueError', X),
        ('big_D', 'compute', 'unexpected_ArithmeticError', S), ('other_donor', 'compute', 'donor_sequence_mismatch', S),
        ('small_D', 'compute', 'unexpected_ArithmeticError', S), ('big_D_top1', 'compute', 'unexpected_ArithmeticError', S),
        ('drop_outside', 'compute', 'unexpected_ValueError', S), ('paths_call', 'call', 'unexpected_ValueError', S),
        ('donor_digest', 'call', 'unexpected_ValueError', S), ('bias_call', 'not run', 'unexpected_ValueError', X),
        ('cert_stream', 'stream', 'unexpected_ValueError', Z), ('cert_call', 'not run', 'unexpected_ValueError', Z),
        ('ends_stream', 'stream', 'unexpected_ValueError', W), ('ends_compute', 'compute', 'unexpected_ValueError', W),
        ('ends_call', 'call', 'unexpected_ValueError', W)):
    f = runs / ('s06_' + name)
    x = J(f / 'receipts.json')
    doc = json.loads((f / REC[which]).read_bytes().split(b'\n', 1)[0])['document']
    d.check('1 %s: this analysis alone failed and says where' % name, (doc['status'], doc['failure'], 'point' in doc or 'cells' in doc),
            ('failed', dict(stage=stage, category=category), False))
    also = ['C_profile'] * (name in ('bias_stream', 'bias_compute'))
    d.check('1 %s: what it was given stays in the process, and the parent is told which' % name, (x['held'], x['unfinished']), (True, [REC[which]] + also))
    same_too = [a for a in ALL if a not in ARMS + (REC[which],) and not (name.startswith('bias') and a == 'C_profile')]
    d.check('1 %s: every other record same bytes' % name, [a for a in same_too if (f / a).read_bytes() != (good[0] / a).read_bytes()], [])
    d.check('1 %s: F, C and their products same bytes, every stream read once' % name,
            ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['handed']['unrecorded']),
            ([True] * 5, reads_ok, {}))
    q, t, _ = joint([f] + good[1:])
    rc, root, e = write('1 ' + name, q, t)
    code, absent, held = accepted(root, [f] + good[1:])
    d.check('1 %s: tables, C status, statistics same bytes; no second read; acceptance refuses and names it' % name,
            (rc, four(root) == main, e['second_read_requested'], code, any(a.startswith(which) for a in absent)),
            (0, True, False, 1, True))
    print('       named:', absent)
    x = J(f / 'finished.json')
    late = sorted(p.name for p in (f / 'later').iterdir())
    q, t, _ = joint([f] + good[1:], state='finished.json')
    rc, root, e = write('1 finished ' + name, q, t)
    d.check('1 %s: finished later in the same process, on a fresh folder: nothing open, no source with truth opened again' % name,
            (x['left'], x['held'], late, x['reads']), ([], False, sorted(a + '_2' for a in [REC[which]] + also), dict(reads_ok)))
    d.check('1 %s: and then every member has the bytes of the good run and is accepted' % name,
            (rc, four(root) == main, [J(root / N[k]) == body[k] for k in body], accepted(root, [f] + good[1:], 'finished.json')[:2],
             check_records40.verdict(f, f / 'later')[:4]), (0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))
    if x['refused']:
        d.check('1 %s: a second pass that stops early or is out of order is refused and changes nothing' % name, x['refused'],
                [[k, 'refused', True] for k in ('stops early', 'out of order', 'F of another seed', 'C instead of F', 'one deletion moved', 'C with the S0 of F', 'one retained ID exchanged',
                 'another past track', 'other draws') + (('F instead of C', 'one retained ID exchanged in C') if name == 'cert_stream' else ())])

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

# 3. joint identities: the digest the parent stored, another seed's document, a window number
def again(change):
    docs, digests = {s: copy.deepcopy(parts[s].projection) for s in d.SEEDS}, {s: parts[s].item12 for s in d.SEEDS}
    change(docs, digests)
    return projection39.together(docs, digests, d.ids, d.SEEDS)


a, b, c = d.SEEDS
for name, change, want in (
        ('the digest of item 12a stored by the parent differs', lambda x, y: y.update({a: 'f' * 64}), 'donor_sequence_mismatch'),
        ('the document of another seed', lambda x, y: (x.update({a: x[b]}), y.update({a: y[b]})), 'projection_identity'),
        ('one window fewer in the count', lambda x, y: x[a]['point'].update(windows=d.n - 1), 'projection_identity'),
        ('site number of another model', lambda x, y: x[a].update(site_index=5), 'projection_identity'),
        ('no document', lambda x, y: x.update({a: None}), 'seed_record_absent')):
    x = again(change)
    d.check('3 %s: joint refused' % name, (x['status'], x['analysis_status'][str(a)]['category']), ('failed', want))


def accept(name, x):
    """The members as given, the tables as they were, and an exit record that names these bytes."""
    folder = out / ('3 ' + name.replace(':', '').replace('/', ' '))
    folder.mkdir()
    pins = {}
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
        pins[key] = d.H((folder / N[key]).read_bytes())
    for key in ('primary', 'supplement', 'certificate'):
        (folder / N[key]).write_bytes((out / 'ok' / N[key]).read_bytes())
    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))
    return accepted(folder, good)


body['statistics'] = J(out / 'ok' / N['statistics'])
d.check('3 the unchanged members are accepted', accept('unchanged', body)[:2], (2, []))
ROWS = [1.] * d.n
HEAD, FLAGS = check_records40.record((good[1] / 'F_acted').read_bytes())
COUNTS, FLAGS = HEAD['counts'], FLAGS['S|F0'].tolist()
R = {s: np.array(json.loads((f / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']['replicates']) for s, f in zip(d.SEEDS, good)}
Q = lambda x: np.quantile(x, [.025, .975]).tolist()
s6, s7 = str(a), str(b)
ends = lambda f: json.loads((f / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']
P = lambda x, s=s7: x['seeds'][s]
swap = lambda x: x['seeds'].update({s6: x['seeds'][s7], s7: x['seeds'][s6]})
for name, k, change in (
        ('interval L gone', 'projection', lambda x: P(x)['intervals'].pop('L')),
        ('no intervals', 'projection', lambda x: P(x).update(intervals={})),
        ('interval with one end', 'projection', lambda x: P(x)['intervals']['K'].update(interval=[.5])),
        ('interval reversed', 'projection', lambda x: P(x)['intervals']['K']['interval'].reverse()),
        ('variants gone', 'projection', lambda x: P(x)['point'].pop('variants')),
        ('B summary gone', 'projection', lambda x: P(x)['point'].pop('B_mm')),
        ('B summary blank', 'projection', lambda x: P(x)['point'].update(B_mm=None)),
        ('band of D blank', 'projection', lambda x: P(x)['point']['band_D_mm'].update(median=None)),
        ('companion gone', 'projection', lambda x: P(x).pop('companion')),
        ('companion correlation blank', 'projection', lambda x: P(x)['companion']['top1']['delete']['pearson'].update(mean=None)),
        ('donor signs blank', 'projection', lambda x: P(x)['point']['donor']['own'].update(gain_sign_counts=None)),
        ('zero counts blank', 'projection', lambda x: P(x)['point'].update(g_zero=None)),
        ('raw-ID actions blank', 'projection', lambda x: P(x)['raw_id']['switched'].update(actions=None)),
        ('joint mean blank', 'projection', lambda x: x['site'].update(mean=None)),
        ('joint intervals blank', 'projection', lambda x: x['site'].update(intervals=None)),
        ('joint companion blank', 'projection', lambda x: x['site'].update(companion_mean=None)),
        ('K range blank', 'projection', lambda x: x['site'].update(K_seed_range=None)),
        ('L changed in the last digit', 'projection', lambda x: P(x)['point']['primary'].update(L=P(x)['point']['primary']['L'] + 1e-12)),
        ('seeds swapped', 'projection', swap),
        ('one seed twice', 'projection', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('two donor digests', 'projection', lambda x: P(x)['donor_sequence'].update(item12_sha256='f' * 64)),
        ('bindings gone', 'projection', lambda x: x.pop('bindings')),
        ('another program', 'projection', lambda x: x['bindings'].update(mtr_adapter_sha256='f' * 64)),
        ('a passer called archived', 'projection', lambda x: x['seeds'].update({s7: {'status': 'archived, not interpreted'}})),
        ('a gate changed', 'projection', lambda x: x['gates'].update({s7: False})),
        ('disclosure cut to one letter', 'projection', lambda x: x.update(disclosure='W')),
        ('note cut to one letter', 'projection', lambda x: x.update(note='S')),
        ('another model in the sentence', 'projection', lambda x: x['site'].update(reading_text=x['site']['reading_text'].replace('MTR', 'NDPNet'))),
        ('another tier', 'projection', lambda x: x['site'].update(tier='L>=0.80')),
        ('12b seeds swapped', 'profile', swap),
        ('12b one seed twice', 'profile', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('12b empty band', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=[])),
        ('12b band with one end', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=[0.])),
        ('12b band reversed', 'profile', lambda x: P(x)['cells']['mean64_30_all']['A95'].reverse()),
        ('12b no constant velocity', 'profile', lambda x: [v.clear() or v.update(n=0) for q, v in P(x)['cells'].items() if q.startswith('CV')]),
        ('12b no subgroups', 'profile', lambda x: [v.clear() or v.update(n=0) for q, v in P(x)['cells'].items() if not q.endswith('all')]),
        ('12b gate mark gone', 'profile', lambda x: P(x).pop('gate')),
        ('12b of C gone', 'profile', lambda x: x['certificate'].update({s7: None})),
        ('12b of C is that of F', 'profile', lambda x: x['certificate'].update({s7: x['seeds'][s7]})),
        ('12b C minus F gone', 'profile', lambda x: x['certificate'][s7].pop('C_minus_F')),
        ('12b C minus F wrong', 'profile', lambda x: x['certificate'][s7]['C_minus_F']['top1_10_all'].update(mean_m=1.)),
        *[('endpoint %s of one seed gone' % f, 'endpoint', lambda x, f=f: P(x)['cells'].pop(f)) for f in endpoint40.NATIVE + endpoint40.PAIRS],
        *[('endpoint %s pooled gone' % f, 'endpoint', lambda x, f=f: x['pooled'].pop(f)) for f in endpoint40.NATIVE + endpoint40.PAIRS],
        ('endpoint pooled moved by 1e-9', 'endpoint', lambda x: x['pooled']['W2_FDE'].update(point=x['pooled']['W2_FDE']['point'] + 1e-9)),
        ('endpoint pooled is one seed', 'endpoint', lambda x: x['pooled']['H_FDE'].update(point=P(x)['cells']['H_FDE']['point'])),
        ('endpoint pooled absent', 'endpoint', lambda x: x.update(pooled=None)),
        ('endpoint band reversed', 'endpoint', lambda x: x['pooled']['E_FDE']['ci95'].reverse()),
        ('endpoint band absent', 'endpoint', lambda x: x['pooled']['E_FDE'].pop('ci95')),
        ('endpoint standard error absent', 'endpoint', lambda x: P(x)['cells']['W4_FDE'].pop('se_mm')),
        ('endpoint gain above the error', 'endpoint', lambda x: P(x)['cells']['H_FDE'].update(point=1e6)),
        ('endpoint seeds swapped', 'endpoint', swap),
        ('endpoint one seed twice', 'endpoint', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('endpoint one seed twice, renamed', 'endpoint', lambda x: x['seeds'].update({s6: dict(x['seeds'][s7], seed=a)})),
        ('endpoint E moved', 'endpoint', lambda x: P(x)['cells']['E_FDE'].update(point=P(x)['cells']['E_FDE']['point'] + 1e-6)),
        ('endpoint seed failed', 'endpoint', lambda x: x['seeds'].update({s7: endpoint40.not_run(b, 'made up')})),
        ('endpoint gate mark gone', 'endpoint', lambda x: P(x).pop('gate')),
        ('endpoint one window fewer', 'endpoint', lambda x: P(x).update(windows=d.n - 1)),
        ('endpoint note gone', 'endpoint', lambda x: x.update(note='')),
        ('endpoint another program', 'endpoint', lambda x: P(x).update(adapter_sha256='f' * 64)),
        ('a cell of item 12b gone', 'profile', lambda x: x['seeds'][str(b)]['cells'].pop('mean64_30_p2a2')),
        ('a value of item 12b not a number', 'profile', lambda x: x['seeds'][str(b)]['cells']['mean64_30_all'].update(mean_m=None)),
        ('a window missing from item 12b', 'profile', lambda x: x['seeds'][str(b)]['cells']['top1_10_all'].update(n=d.n - 1)),
        ('a value beside a small count', 'profile', lambda x: x['seeds'][str(b)]['cells'].update(top1_10_p0={'n': 1, 'mean_m': 0.})),
        ('a window missing from the projection', 'projection', lambda x: x['seeds'][str(b)]['point'].update(windows=d.n - 1)),
        ('one main value gone', 'projection', lambda x: x['seeds'][str(b)]['point']['primary'].update(L=None)),
        ('a raw-ID count gone', 'projection', lambda x: x['seeds'][str(b)]['raw_id']['entered'].update(windows=None)),
        ('empty wording', 'projection', lambda x: x['site'].update(reading_text='', reason=None)),
        ('empty disclosure', 'projection', lambda x: x.update(disclosure='')),
        # a list with one value per window, under a neutral name, a known one, and by window name
        *[('list per window, %s, %s' % (k, at), k, lambda x, c=c: c(x).update(last=ROWS)) for k, at, c in (
            ('projection', 'top', lambda x: x), ('projection', 'inside a seed', P), ('projection', 'inside raw_id', lambda x: P(x)['raw_id']),
            ('projection', 'inside records', lambda x: x['records']), ('projection', 'inside site', lambda x: x['site']),
            ('profile', 'top', lambda x: x), ('profile', 'inside a seed', P), ('profile', 'inside C', lambda x: x['certificate'][s7]),
            ('profile', 'inside records', lambda x: x['records']), ('endpoint', 'top', lambda x: x), ('endpoint', 'inside a seed', P),
            ('endpoint', 'inside a cell', lambda x: P(x)['cells']['E_FDE']), ('endpoint', 'inside the pooled part', lambda x: x['pooled']),
            ('endpoint', 'inside records', lambda x: x['records']), ('statistics', 'top', lambda x: x),
            ('statistics', 'beside the tables', lambda x: x['beside_the_tables']), ('statistics', 'inside a table', lambda x: x['gates'][s7]),
            ('statistics', 'inside native_top1', lambda x: x['beside_the_tables']['native_top1'][s7]))],
        *[('list per window under a known name, ' + k, k, lambda x: x.update(records=ROWS)) for k in ('projection', 'profile', 'endpoint')],
        ('one number per window by window name', 'endpoint', lambda x: P(x).update(windows=dict(zip(d.ids, ROWS)))),
        ('replicates left in the member', 'endpoint', lambda x: P(x).update(replicates=R[b].tolist())),
        ('endpoint band moved by 1 m', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=[v + 1000 for v in x['pooled']['E_FDE']['ci95']])),
        ('endpoint band of H given to E', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=x['pooled']['H_FDE']['ci95'])),
        ('endpoint band of one seed', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=Q(R[a][:, 0]))),
        ('endpoint band of two of the three', 'endpoint', lambda x: x['pooled']['H_FDE'].update(ci95=Q((R[a][:, 1] + R[b][:, 1]) / 2))),
        ('joint interval of the projection moved', 'projection', lambda x: x['site']['intervals']['L'].update(interval=[0., 1.])),
        ('support counts blank', 'projection', lambda x: P(x).update(support=None)),
        ('12b unit gone', 'profile', lambda x: P(x).pop('unit')),
        ('12b unit changed', 'profile', lambda x: P(x).update(unit='mm')),
        ('12b band of another cell', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=P(x)['cells']['CV_30_all']['A95'])),
        ('12b one seed twice, renamed, both arms', 'profile', lambda x: [x[q].update({s6: dict(x[q][s7], seed=a)}) for q in ('seeds', 'certificate')]),
        ('a table value moved', 'statistics', lambda x: x['gates'][s7]['E'].update(mean=x['gates'][s7]['E']['mean'] + 1e-9)),
        ('C against F of two seeds exchanged', 'statistics', lambda x: (lambda q: q.update({s6: q[s7], s7: q[s6]}))(x['beside_the_tables']['certificate_pairs'])),
        ('C against F, joint difference zero', 'statistics', lambda x: x['beside_the_tables']['certificate_pairs']['joint']['W2'].update(C_minus_F=[0., 0., 0.])),
        ('C against F of one seed gone', 'statistics', lambda x: x['beside_the_tables']['certificate_pairs'].pop(s7)),
        ('one ratio of item 12a left', 'statistics', lambda x: [x['beside_the_tables']['item_12a'].pop(q) for q in sorted(x['beside_the_tables']['item_12a'])[1:]]),
        ('mean of ratios changed', 'statistics', lambda x: x['beside_the_tables']['item_12a']['swap|sign'].update(mean_of_ratios=.5)),
        ('threshold changed', 'statistics', lambda x: x['beside_the_tables'].update(threshold=99)),
        ('seeds with C empty', 'statistics', lambda x: x['beside_the_tables'].update(certificate_received=[])),
        ('one passing seed only', 'statistics', lambda x: x['beside_the_tables'].update(passers=[a])),
        ('2,000 replicate means in the pooled part', 'endpoint', lambda x: x['pooled']['W4_FDE'].update(replicates=[r[3] for r in ends(good[0])['replicates']])),
        ('2,000 replicate means in the part of one seed', 'endpoint', lambda x: P(x).update(replicates=ends(good[1])['replicates'])),
        ('window list of one seed changed', 'endpoint', lambda x: P(x).update(order_sha256='f' * 64)),
        *[('flags of one arm, %s, %s' % (k, how), k, lambda x, k=k, t=t: x.update(last=t)) for k in ('statistics', 'projection', 'profile', 'endpoint')
          for how, t in (('as numbers', FLAGS), ('as words', [bool(v) for v in FLAGS]), ('as one text', ''.join(str(int(v)) for v in FLAGS)),
                         ('by neutral keys', {'w%d' % i: v for i, v in enumerate(FLAGS)}))],
        ('counts of the acts', 'statistics', lambda x: x['gates'][s7].update(counts=COUNTS)),
        *[('%s written as 0 instead of absent' % k, 'projection', lambda x, k=k: x['absent'].update({k: 0})) for k in projection39.ABSENT],
        *[('%s written as 0 in the means' % k, 'projection', lambda x, k=k: x['site']['companion_mean']['min6']['delete'].update({k: 0})) for k in ('magnitude_motion', 'sign_motion')],
        ('fixed6 written as 0 in the means', 'projection', lambda x: x['site']['companion_mean'].update(fixed6=0)),
        ('replacement group written as 0 in the means', 'projection', lambda x: x['site']['companion_mean']['min6'].update(replace=0)),
        ('what is absent is no longer named', 'projection', lambda x: x.pop('absent')),
        *[('one reason taken out, %s' % k, 'projection', lambda x, k=k: x['absent'].pop(k)) for k in projection39.ABSENT],
        ('digest of the window list changed', 'projection', lambda x: x.update(final_list_sha256='f' * 64)),
        ('records hold numbers as a text', 'projection', lambda x: x['records'][s7].update(F_projection=' '.join(map(str, ROWS)))),
        ('records hold five lists of five', 'endpoint', lambda x: x['records'][s7].update(F_endpoint=[ROWS[i:i + 5] for i in range(0, 25, 5)])),
        ('native totals of one seed gone', 'statistics', lambda x: x['beside_the_tables']['native_top1'].pop(s7))):
    x = copy.deepcopy(body)
    change(x[k])
    code, absent, held = accept(name, x)
    why = 'what is not computed is not named as absent' if name.startswith('one reason taken out') else ''
    d.check('3 acceptance, %s: refused, named' % name, (code, any(why in y for y in absent)), (1, True))
    print('       named:', len(absent), absent[:3])

# a file of its own with the flags, or any other one
for name in ('F_acted', 'MTR_F_ACTED_PRIVATE.json'):
    accept('file of the flags, ' + name, body)
    folder = out / ('3 file of the flags, ' + name)
    (folder / name).write_bytes((good[1] / 'F_acted').read_bytes())
    code, absent, held = accepted(folder, good)
    d.check('3 the flags as a file of its own among the joint members, %s: refused, named' % name, (code, absent), (1, [name + ': does not belong in this folder']))
exit_ok, right = dict(exit_ok, second_read_requested=True), exit_ok
code, absent, held = accept('second read', body)
d.check('3 an exit record that asks for a second read: refused', (code, 'exit record: a second read' in absent), (1, True))
exit_ok = right
state = lambda f: J(f / 'receipts.json')['handed']
d.check('3 the sealed records of two seeds exchanged: refused', check_extra40.verdict(out / 'ok', [(state(good[0]), [good[1]]), (state(good[1]), [good[0]]), (state(good[2]), [good[2]])])[0], 1)
d.check('3 no sealed records given: refused', check_extra40.verdict(out / 'ok', [(state(f), []) for f in good])[0], 1)
for key in ('primary', 'supplement', 'certificate'):
    folder = out / ('3 changed ' + key)
    folder.mkdir()
    for k in N.values():
        blob = (out / 'ok' / k).read_bytes()
        (folder / k).write_bytes(blob.replace(b'1', b'2', 1) if k == N[key] else blob)
    code, absent, held = accepted(folder, good)
    d.check('3 one digit changed in %s: refused, named' % N[key], (code, any(N[key] in x or 'exit' in x for x in absent)), (1, True))

# 3b. two seeds passed, the endpoint record of the third is absent: the pooled values stay, the document is not complete
docs = {a: ends(good[0]), b: ends(good[1]), c: ends(good[2])}
# supplement 06, 2: passing seeds whose ordered window lists differ give no pooled point and no pooled band
swapped = projection39.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]])
together = lambda docs, ids=d.ids, passers=(a, b, c): endpoint40.together(docs, ids, passers)
same = together(docs)
d.check('4c one window list: five pooled points and five bands', (same['status'], [same['pooled'][k]['ci95'] is not None for k in endpoint40.NATIVE + endpoint40.PAIRS], same['reason']),
        ('complete', [True] * 5, None))
WHY = ('failed', None, {'stage': 'joint', 'category': 'window_lists_differ'},
       'the passing seeds and the joint step do not have one ordered window list: no pooled point and no pooled band')
fewer = {**docs[b], 'windows': d.n - 1, 'cells': {k: dict(v, support=d.n - 1) for k, v in docs[b]['cells'].items()}}
for name, x in (('two windows exchanged in one passing seed, the same number of windows', together({**docs, b: {**docs[b], 'order_sha256': swapped}})),
                ('the three seeds agree on a list that is not that of the joint step', together({s: {**x, 'order_sha256': swapped} for s, x in docs.items()})),
                ('the joint step has two windows exchanged', together(docs, [d.ids[1], d.ids[0], *d.ids[2:]])),
                ('no seed states its list', together({s: {**x, 'order_sha256': None} for s, x in docs.items()})),
                ('one window fewer in one passing seed', together({**docs, b: fewer}))):
    d.check('4c %s: no pooled point, no pooled band, status and reason, the values of each seed stay' % name, (x['status'], x['pooled'], x['failure'], x['reason']), WHY)
    d.check('4c %s: no value of the pooled part is left anywhere' % name, [json.dumps(v['point']) for v in same['pooled'].values() if json.dumps(v['point']) in json.dumps(x)]
            + [k for v in x['seeds'].values() for k in v if k == 'replicates'], [])
refused_docs = {**docs, b: {**ends(runs / 's07_refused'), 'order_sha256': swapped}}
x = together(refused_docs, passers=(a, c))
d.check('4c the list of a seed that did not pass is not asked: two seeds pooled', (x['status'], x['pooled'] is not None), ('complete', True))
docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}
whole, less, none = (endpoint40.together({**docs, **x}, d.ids, [a, c]) for x in ({}, {b: None}, {a: None}))
d.check('3b record of the refused seed absent: pooled values unchanged, document failed, the seed named',
        (whole['status'], less['status'], less['pooled'] == whole['pooled'], less['failure']),
        ('complete', 'failed', True, dict(stage='joint', category='seed_record_absent', seeds=[s7])))
d.check('3b record of a passing seed absent: nothing pooled', (none['status'], none['pooled'], none['failure']['seeds']), ('failed', None, [s6]))

# 3e. the program itself is at fault, while the members are written and again while the acceptance repeats the step
def leaves_means(*args):
    x = right(*args)
    for s, v in x['seeds'].items():
        v['replicates'] = docs_all[int(s)]['replicates']
    return x


def leaves_pooled_means(*args):
    x = right(*args)
    for i, k in enumerate(endpoint40.NATIVE + endpoint40.PAIRS):
        x['pooled'][k]['means'] = [r[i] for r in docs_all[a]['replicates']]
    return x


docs_all = {s: ends(f) for s, f in zip(d.SEEDS, good)}
stop = lambda *a, **k: (_ for _ in ()).throw(ValueError('made-up fault'))
share = N['supplement']
for name, module, key, fault, want in (
        ('the means of each seed stay in the joint file', endpoint40, 'together', leaves_means, N['endpoint'] + ': a list of 2000 entries'),
        ('pooled means in the joint file', endpoint40, 'together', leaves_pooled_means, N['endpoint'] + ': a list of 2000 entries'),
        ('fixed6 and a motion column written as 0', projection39, 'ABSENT', {**projection39.ABSENT, 'fixed6': 0, 'magnitude_motion': 0}, N['projection'] + ': fixed6 has a value'),
        ('what is absent is not said at all', projection39, 'ABSENT', None, N['projection'] + ': what is not computed is not named as absent'),
        ('executed share, close()', executed29, 'close', stop, share + ': 20261006, 13 blank cells, absent:made-up fault'),
        ('executed share, layout()', executed29, 'layout', stop, share + ': mean, 13 blank cells, absent:made-up fault'),
        ('executed share, derive()', paper29, 'derive', stop, share + ': 20261007, 13 blank cells, absent:made-up fault'),
        ('item 12a not put back', staged, 'stored_ratios', lambda *a: None, N['statistics'] + ': item 12a, native|donor of 20261006')):
    right = getattr(module, key)
    setattr(module, key, fault)
    q, t, _ = joint(good)
    rc, root, e = write('3e ' + name.replace('()', ''), q, t)
    code, absent, held = check_extra40.verdict(root, [(J(f / 'receipts.json')['handed'], [f]) for f in good])
    setattr(module, key, right)
    d.check('3e %s, there and in the repeat alike: refused, named' % name, (code, any(x.startswith(want) for x in absent)), (1, True))
    print('       named:', absent[:4])
q, t, _ = joint(good)
rc, root, e = write('3e C without a receipt', q, t)
bare_state = J(good[0] / 'receipts.json')['handed']
bare_state['receipts'] = {k: v for k, v in bare_state['receipts'].items() if k[0] != 'C'}
code, absent, held = check_extra40.verdict(root, [(bare_state, [good[0]])] + [(J(f / 'receipts.json')['handed'], [f]) for f in good[1:]])
d.check('3e a C journal lies with the records, the state names no receipt and no failure: refused, named', (code, any('names neither its receipt' in x for x in absent)), (1, True))

# 3c. small cells, few neighbours, no C: good files that no earlier made-up seed ever showed. They must be accepted.
for name, first, seeds_there in (('top1', 's06_top1', good[1:]), ('flat', 's06_flat', good[1:]), ('six', 's06_six', good[1:]), ('menus', 's06_menus', good[1:]),
                                 ('still', 's06_still', good[1:]), ('no share', 's06_no_share', good[1:]),
                                 ('top1, one seed passes', 's06_top1', [runs / 's07_refused', runs / 's08_refused']), ('no C', 's06_no_C', good[1:])):
    folders = [runs / first] + seeds_there
    v = check_records40.verdict(folders[0])
    d.check('3c %s: the records of the seed are accepted' % name, v[:4], (3, [], 'not there', ['no journal: not offered']) if name == 'no C' else (0, [], 'accepted', []))
    q, t, _ = joint(folders)
    rc, root, e = write('3c ' + name.replace(',', ''), q, t)
    code, absent, held = accepted(root, folders)
    d.check('3c %s: the joint members are accepted' % name, (rc, code, absent), (0, 3 if name == 'no C' else 2, []))
    if name == 'no C':
        d.check('3c no C: named as not there', held[0], 'C of 20261006 is not there: not offered')
    if name == 'no share':
        d.check('3c no share: the reason of the seed is told beside its blank cells and those of the mean', [x for x in held if x.startswith(N['supplement'])],
                ['%s: %s, 13 blank cells, independent W1' % (N['supplement'], x) for x in (d.SEEDS[0], 'mean')])
    x = J(root / N['projection'])
    print('       held back in the records: %d, of them projection %d; joint, projection: %d' % (len(v[4]), sum(k.startswith('F_projection') for k in v[4]),
          sum(k.startswith('projection') for k in held)), x['site']['reading_text'], x['site']['reason'])

# 3d. finish() whose own writes fail: what is right in memory is not taken for what is sealed
for name, arm in (('paths_compute', 'F_projection'), ('bias_compute', 'F_profile'), ('ends_compute', 'F_endpoint'), ('cert_call', 'C_profile')):
    f = runs / ('s06_%s_unwritten' % name)
    x = J(f / 'finished.json')
    want = [arm] + ['C_profile'] * (name == 'bias_compute')
    d.check('3d %s: the first finish() computes but cannot write: still open and held; the second closes it' % name, (x['refused'], x['left'], x['held']),
            ([['writes of finish() fail', want, True]], [], False))
    q, t, _ = joint([f] + good[1:], state='finished.json')
    rc, root, e = write('3d ' + name, q, t)
    d.check('3d %s: then every member has the content of the good run and is accepted' % name, (rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in
            ('projection', 'profile', 'endpoint')], accepted(root, [f] + good[1:], 'finished.json')[:2], check_records40.verdict(f, f / 'later')[:4]),
            (0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))

# 4. gates: one seed passes, none passes
refused = [runs / x for x in ('s06_refused', 's07_refused', 's08_refused')]
for name, folders, k, reason in (('one passes', [good[0]] + refused[1:], 1, "only that seed's values are reported"),
                                 ('none passes', refused, 0, 'no seed passed')):
    q, t, z = joint(folders)
    rc, root, e = write('4 ' + name, q, t)
    x = J(root / N['projection'])
    code, absent, held = accepted(root, folders)
    d.check('4 %s: complete, no reading, the reason given, item 12b of all three there and marked' % name,
            (x['status'], x['n_passing'], x['site']['reading_text'], reason in x['site']['reason'], absent,
             [(v['status'], v['gate']) for v in J(root / N['profile'])['seeds'].values()]), ('complete', k, None, True, [],
             [('complete', 'passed' if j < k else 'failed: archived, not interpreted') for j in range(3)]))
    y = J(root / N['endpoint'])
    d.check('4 %s: three endpoint fields of every seed, W4 and W2 only of a passing one, nothing pooled, the reason given' % name,
            ([len(v['cells']) for v in y['seeds'].values()], y['pooled'], bool(y['reason'])), ([5 if j < k else 3 for j in range(3)], None, True))
    d.check('4 %s: nothing left in the process of a refused seed' % name, J(refused[1] / 'receipts.json')['unfinished'], [])

# 4b. an exit record that does not name these bytes, or notes that a member was not bound
for key in ('projection', 'profile', 'endpoint'):
    rc, root, e = write('4b %s not bound' % key, r, p, refuse=[N[key]])
    d.check('4b %s written but not bound: acceptance refuses' % key, accepted(root, good)[0], 1)

# 5. positions and raw IDs. One deletion returns its six in another order; every raw ID stays.
K = projection39.ready()
m, raw, y, cv, _ = d.window(d.SEEDS[0], 12, 6, True, 'six')
kinds = [t[0] for t in m.physical]
q, prob, keep = raw['traj'].astype(np.float64), raw['probs'], raw['kept_ids'].copy()
swap = keep.copy()
swap[5] = [3, 0, 5, 1, 2, 4]
by_id = lambda keep: projection39.window(K, m.sid, 2, kinds, q, keep, prob, y)
row = np.arange(len(q))[:, None]
by_place = lambda keep: projection39.window(K, m.sid, 2, kinds, q[row, keep], np.tile(np.arange(6), (len(q), 1)), prob[row, keep], y)
same = lambda u, v: all(np.array_equal(getattr(u.fields[k], a), getattr(v.fields[k], a)) for k in u.fields for a in ('d', 'delta', 'switched', 'error')) \
    and all(np.array_equal(getattr(u, a), getattr(v, a)) for a in ('entered', 'left', 'top_outside'))
d.check('5 ours: a new order of the six changes nothing', same(by_id(keep), by_id(swap)), True)
d.check('5 the wrong way, comparing places: agrees while the order is fixed, then changes "switched"',
        (same(by_place(keep), by_id(keep)), same(by_place(swap), by_id(swap))), (True, False))

# 6. the tie rule. Window 2: two equal best paths, the higher ID is the most probable.
m, raw, y, cv, _ = d.window(d.SEEDS[0], 2, 6, True, 'raw')
q, keep, prob = raw['traj'].astype(np.float64), raw['kept_ids'], raw['probs']
ade = K.ref.C.ade_mm(q[0], y)
tied = sorted(int(k) for k in keep[0] if ade[k] == ade[keep[0]].min())
place = {int(k): j for j, k in enumerate(keep[0])}
old = keep[0][K.ref.best_mode(ade[keep[0]][None], np.array([place[int(prob[0].argmax())]]))[0]]
w = projection39.window(K, m.sid, 2, [t[0] for t in m.physical], q, keep, prob, y)
have = [{int(k) for k in keep[j]} for j in range(1, 32)]
first = [min((k for k in h if K.ref.C.ade_mm(q[j + 1, k], y) == min(K.ref.C.ade_mm(q[j + 1, i], y) for i in h))) for j, h in enumerate(have)]
d.check('6 two equal best paths: the older rule keeps the winner, the higher ID', (len(tied), int(old)), (2, tied[1]))
d.check('6 ours takes the lowest ID: "switched" is counted from it', w.fields['min6'].switched.tolist(), [k != tied[0] for k in first])
d.check('6 and the two rules differ on this window', [k != tied[0] for k in first] != [k != tied[1] for k in first], True)
sys.exit(d.done())
