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
        ('digest of the window list changed', 'projection', lambda x: x.update(final_list_sha256='f' * 64)),
        ('records hold numbers as a text', 'projection', lambda x: x['records'][s7].update(F_projection=' '.join(map(str, ROWS)))),
        ('records hold five lists of five', 'endpoint', lambda x: x['records'][s7].update(F_endpoint=[ROWS[i:i + 5] for i in range(0, 25, 5)])),
        ('native totals of one seed gone', 'statistics', lambda x: x['beside_the_tables']['native_top1'].pop(s7))):
    x = copy.deepcopy(body)
    change(x[k])
    code, absent, held = accept(name, x)
    d.check('3 acceptance, %s: refused, named' % name, (code, len(absent) > 0), (1, True))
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
sys.exit(d.done())
