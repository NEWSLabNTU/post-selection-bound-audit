"""Reply 03, supplements 04 and 06 on one sealed made-up seed: records without an FDE per window or per action are accepted, the
same with one put back are refused; so are flags that are not the decisions of the scoring. When a journal is changed the
other records name the changed bytes, as they would if the seed had written them so, and the reason must be the one meant. Usage: run_records40.py <seed folder> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import made40 as d
import numpy as np
import check_records40 as K
from staged_r10 import wire

folder, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
passed = json.loads((folder / 'receipts.json').read_bytes())['passed']
good = K.verdict(folder)
d.check('good records', good[:4], (0, [], 'accepted' if passed else 'not due', []))
print('       held back:', len(good[4]), good[5])


def follow(f):
    """source and formal of every other record name the journals as they are now."""
    pin = d.H((f / 'F').read_bytes())
    if (f / 'C').exists():
        (f / 'C').write_bytes(head(lambda h: h.update(formal=pin))((f / 'C').read_bytes()))
    for p in f.iterdir():
        if p.name in K.ALL:
            p.write_bytes(head(lambda x: x.update(source=pin if p.name[0] == 'F' else d.H((f / 'C').read_bytes()), **(dict(formal=pin) if 'formal' in x else {})))(p.read_bytes()))


def variant(name, arm, change, reason='', base=None):
    if not any(w in name + reason for w in ('its own row', 'told as an act', 'missing', 'Top-1 version', 'five hits', 'one act of', 'moved by one window')): return
    """reason: words that the refusal must hold."""
    f = out / name.replace(':', '').replace('|', ' ')
    shutil.copytree(base or folder, f, ignore=shutil.ignore_patterns('later*'))
    for a in (arm,) if isinstance(arm, str) else arm:
        (f / a).write_bytes(change((f / a).read_bytes()))
    if arm in ('F', 'C'):
        follow(f)
    arm = arm if isinstance(arm, str) else arm[0]
    code, bad, state, of_C, _, _ = K.verdict(f)
    # A change in a record of C must never touch the verdict on F, and one in F is named on the side of F.
    d.check('refused: ' + name, (code, bool(bad), state if arm[0] == 'C' else 'any', any(reason in x for x in (bad if arm[0] == 'F' else of_C))),
            (1, arm[0] == 'F', 'refused' if arm[0] == 'C' else 'any', True))
    print('       named:', bad, of_C)


def column(blob, tell):
    """One more column per action; tell: also in the header."""
    line, _, rest = blob.partition(b'\n')
    h = json.loads(line)
    out = [wire(dict(h, columns=h['columns'] + ['FDE'])) if tell else line + b'\n']
    while rest:
        line, _, rest = rest.partition(b'\n')
        r = json.loads(line)
        a, b = 48 * r['rows'], 16 * r['order_rows']
        x = np.frombuffer(rest[:a], '<f8').reshape(-1, 6)
        out += [line + b'\n', np.column_stack((x, x[:, 0])).tobytes(), rest[a:a + b]]
        rest = rest[a + b:]
    return b''.join(out)


def field(blob):
    """An FDE beside the losses in the first window's row descriptor."""
    head, _, rest = blob.partition(b'\n')
    line, _, rest = rest.partition(b'\n')
    return head + b'\n' + wire(dict(json.loads(line), last=1.)) + rest


def array(blob):
    h, v = K.record(blob)
    v = dict(v, last=np.arange(d.n, dtype=float))
    return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.tobytes() for x in v.values())


def head(change):
    def inner(blob):
        line, _, rest = blob.partition(b'\n')
        x = json.loads(line)
        change(x)
        return wire(x) + rest
    return inner


def document(change):
    def inner(blob):
        x = json.loads(blob)
        change(x['document'])
        return wire(x)
    return inner


def rows(change, first=None):
    """Every row descriptor of a journal changed, and its header by first."""
    def inner(blob):
        line, _, rest = blob.partition(b'\n')
        h = json.loads(line)
        if first:
            first(h)
        out = [wire(h)]
        while rest:
            line, _, rest = rest.partition(b'\n')
            r = json.loads(line)
            size = 48 * r['rows'] + 16 * r['order_rows']
            change(r)
            out += [wire(r), rest[:size]]
            rest = rest[size:]
        return b''.join(out)
    return inner


same, ROWS = lambda r: None, [1.] * d.n
FDE = lambda r: '%.31f' % (1234.5 + r['ix'])
d.check('the rows taken apart and put together again are the same bytes', rows(same)((folder / 'F').read_bytes()) == (folder / 'F').read_bytes(), True)
for arm in ('F', 'C') if passed else ('F',):
    variant(arm + ' journal with an FDE column, header tells', arm, lambda b: column(b, True), 'columns')
    f = out / (arm + ' journal with an FDE column, header silent')
    shutil.copytree(folder, f)
    (f / arm).write_bytes(column((folder / arm).read_bytes(), False))
    v = K.verdict(f)
    d.check('refused: %s journal with an FDE column, header silent' % arm, (v[0], arm == 'C' or bool(v[1]), arm == 'F' or v[2]), (1, True, arm == 'F' or 'refused'))
    variant(arm + ' journal with a number more in a window row', arm, field, 'layout')
for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[r['cv_mm'], 5.5])), ('CV loss is a text', lambda r: r.update(cv_mm='5.5')),
                     ('superset index holds the FDE', lambda r: r.update(ix=5.5)), ('an FDE added to the slots', lambda r: r['slots'].append(5.5)),
                     ('outside list holds the future', lambda r: r.update(outs=[[1., 2.]] * 30)), ('chosen input holds the FDE', lambda r: r.update(selected=5.5)),
                     ('fixed column holds the FDE', lambda r: r.update(fixed=[5.5] * 5)), ('one window name for all', lambda r: r.update(sid='same')),
                     ('one superset index for all', lambda r: r.update(ix=0)), ('slots is one text of 32 digits', lambda r: r.update(slots=FDE(r)[:32])),
                     ('outside list is one text', lambda r: r.update(outs=FDE(r)[:len(r['outs'])] if r['outs'] else ''))):
    variant('F rows: ' + name, 'F', rows(change), 'a window twice' if ' for all' in name else 'layout' if name[:5] == 'fixed' else 'entries of the row')
for name, change in (('menu', ROWS), ('source', ROWS), ('order', ROWS), ('index', 'x'), ('unit', 'm'), ('dtype', '<f4'), ('formal', 'f' * 64)):
    variant('F header: another ' + name, 'F', rows(same, lambda h: h.update({name: change})), 'columns')
if passed:
    for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=dict(FDE=5.5))), ('an FDE added to the outside list', lambda r: r['outs'].append(5.5)),
                         ('chosen input holds the FDE', lambda r: r.update(selected=5.5)), ('no fixed columns', lambda r: r.update(fixed=[None] * 5))):
        variant('C rows: ' + name, 'C', rows(change), 'entries of the row')
    for name, change in (('CV loss is another number', lambda r: r.update(cv_mm=1234.5 + r['ix'])), ('another numbering', lambda r: r.update(ix=1000 - r['ix'])),
                         ('names of the neighbours are numbers as text', lambda r: r.update(slots=[r['slots'][0]] + ['%.6f' % (1234.5 + r['ix'] + j) for j in range(1, 32)]))):
        variant('C rows: ' + name, 'C', rows(change), 'windows with their agents')
for arm in ['F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:
    variant('one array per window more in ' + arm, arm, array)
DOCS = ['F_projection', 'F_profile', 'F_endpoint'] + ['C_profile'] * passed
for arm in DOCS:
    variant('per-window FDE named in ' + arm, arm, document(lambda x: x.update(FDE_of_windows=ROWS)))
    variant('per-window list under a neutral name in ' + arm, arm, document(lambda x: x.update(end_error_mm=ROWS)))
    variant('per-window list under a known name in ' + arm, arm, document(lambda x: x.update(seed=ROWS)))
    variant('one number per window by window name in ' + arm, arm, document(lambda x: x.update(windows=dict(zip(d.ids, ROWS)))))
for arm in ['F_product', 'F_statistics', 'F_acted'] + ['C_product'] * passed:
    variant('per-window list under a neutral name in the head of ' + arm, arm, head(lambda x: x.update(last=ROWS)))
    variant('per-window list under a known name in the head of ' + arm, arm, head(lambda x: x.update(index=ROWS)))
variant('E_FDE as a list of windows in F_profile', 'F_profile', document(lambda x: x.update(E_FDE=ROWS)))
variant('a second list of rows in F_endpoint', 'F_endpoint', document(lambda x: x.update(columns=[ROWS] * 3)))
variant('replicates of F_endpoint blank', 'F_endpoint', document(lambda x: x.update(replicates=[[None] * len(r) for r in x['replicates']])))
variant('cells of F_profile empty', 'F_profile', document(lambda x: x.update(cells={})))
variant('table of F_statistics blank', 'F_statistics', head(lambda x: x.update(table=None)))
variant('one name of the table of F_statistics gone', 'F_statistics', head(lambda x: x['table'].pop(sorted(x['table'])[0])))
variant('another program made F_endpoint', 'F_endpoint', document(lambda x: x.update(adapter_sha256='f' * 64)))
variant('unit of item 12b changed', 'F_profile', document(lambda x: x.update(unit='mm')))
variant('F_endpoint of another seed number', 'F_endpoint', head(lambda x: x.update(seed=x['seed'] % 3 + 20261006)))
variant('F_profile of another F journal', 'F_profile', head(lambda x: x.update(source='f' * 64)))
variant('F_statistics of another index', 'F_statistics', head(lambda x: x.update(index='f' * 64)))
variant('one replicate row missing in F_endpoint', 'F_endpoint', document(lambda x: x['replicates'].pop()))
variant('two replicate columns exchanged in F_endpoint', 'F_endpoint', document(lambda x: [r.insert(0, r.pop(1)) for r in x['replicates']]))
variant('one aggregate missing in F_endpoint', 'F_endpoint', document(lambda x: x['cells'].pop('Hdel_FDE')))
if passed:
    variant('S0 FDE of each window inside native27', 'F_product', head(lambda x: x['native27'].update(E_FDE=ROWS)))
    variant('native totals gone', 'F_product', head(lambda x: x.pop('native27')))
    variant('item 12a gone', 'F_product', head(lambda x: x.update(item_12a={})))
    variant('choices of F_statistics gone', 'F_statistics', head(lambda x: x.pop('choices')))
    variant('one fold of the choices gone', 'F_statistics', head(lambda x: x['choices']['S|F0'].pop()))
    variant('point of F_projection blank', 'F_projection', document(lambda x: x.update(point=None)))
    variant('intervals of F_projection blank', 'F_projection', document(lambda x: x.update(intervals=None)))
    variant('replicates of F_projection blank', 'F_projection', document(lambda x: x.update(replicates=[[None] * 5] * 1000)))
    variant('C minus F of C_profile gone', 'C_profile', document(lambda x: x.pop('C_minus_F')))
    variant('W1 of F_product not a number', 'F_product', lambda b: (lambda h, v: wire(h) + b''.join((x * np.nan if k == 'W1' else x).tobytes()
            for k, x in v.items()))(*K.record(b)))
    variant('errors of F_product moved by one bit', 'F_product', lambda b: (lambda h, v: wire(h) + b''.join((np.nextafter(x, np.inf) if k == 'errors' else x).tobytes()
            for k, x in v.items()))(*K.record(b)))
    variant('one replicate row missing in F_projection', 'F_projection', document(lambda x: x['replicates'].pop()))
    variant('E_FDE moved by 1e-6 mm', 'F_endpoint', document(lambda x: x['cells']['E_FDE'].update(point=x['cells']['E_FDE']['point'] + 1e-6)))
KNOWN = ['mean_m', 'median_m', 'n', 'seed', 'unit', 'windows', 'cells', 'status', 'A95', 'arm']
FIVES = [ROWS[i:i + 5] for i in range(0, d.n, 5)]
values = lambda f: lambda b: (lambda h, v: (lambda w: wire(dict(h, arrays=[[k, list(x.shape)] for k, x in w.items()])) + b''.join(
    np.asarray(x, dtype='<f8').tobytes() for x in w.values()))({**v, **f(v)}))(*K.record(b))
for arm in DOCS:
    variant('failure holds numbers under known names in ' + arm, arm, document(lambda x: x.update(failure=dict(zip(KNOWN, ROWS)))))
    variant('failure holds five lists of five in ' + arm, arm, document(lambda x: x.update(failure=FIVES)))
    variant('failure holds a text with digits in ' + arm, arm, document(lambda x: x.update(failure=' '.join(map(str, ROWS)))))
variant('a marker per window, intervals/, in F_projection', 'F_projection', document(lambda x: x.setdefault('suppressed', {}).update({'intervals/' + w: 1 for w in d.ids})))
variant('a marker per window, point/, in F_projection', 'F_projection', document(lambda x: x.setdefault('suppressed', {}).update({'point/' + w: 1 for w in d.ids})))
variant('a registered marker with a value in F_projection', 'F_projection', document(lambda x: x.setdefault('suppressed', {}).update({'intervals/L': 812.5})))
variant('E of the table moved by 100 mm', 'F_statistics', head(lambda x: x['table']['E'].update(mean=x['table']['E']['mean'] + 100)))
for k in ('H', 'Hdel', 'Hdelall', 'W', 'CV', 'model_minus_CV'):
    variant('%s of the table moved by 1e-6 mm' % k, 'F_statistics', head(lambda x: x['table'][k].update(mean=x['table'][k]['mean'] + 1e-6)))
variant('gate of F_statistics turned round', 'F_statistics', head(lambda x: x['gate'].update({'pass': not passed})))
ABSENTEES = ('fixed6', 'replace', 'magnitude_motion', 'sign_motion')
variant('two windows exchanged in the window list of F_endpoint', 'F_endpoint', document(lambda x: x.update(order_sha256=K.P3.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]]))))
variant('window list of F_endpoint gone', 'F_endpoint', document(lambda x: x.pop('order_sha256')))
variant('gate of F_acted turned round', 'F_acted', head(lambda x: x['gate'].update({'pass': not passed})), 'another gate')
trio = ('F_statistics', 'F_product', 'F_acted')
variant('upper limit of the gate moved in all three records', trio, head(lambda x: x['gate'].update(high=-.5)), 'its own row model_minus_CV')
variant('point of the gate moved in all three records', trio, head(lambda x: x['gate'].update(point=x['gate']['point'] - 100)), 'its own row model_minus_CV')
variant('windows of the gate changed in all three records', trio, head(lambda x: x['gate'].update(n=x['gate']['n'] - 1)), 'its own row model_minus_CV')
if passed:
    for k in ABSENTEES:
        variant('%s not computed, but its reason replaced by 0' % k, 'F_projection', document(lambda x: x['absent'].update({k: 0})))
        variant('%s no longer named as absent' % k, 'F_projection', document(lambda x: x['absent'].pop(k)))
    for k in ABSENTEES[2:]:
        variant('%s written as 0' % k, 'F_projection', document(lambda x: x['companion']['min6']['delete'].update({k: 0})))
    variant('fixed6 written as 0', 'F_projection', document(lambda x: x['companion'].update(fixed6=0)))
    variant('replacement group written as 0', 'F_projection', document(lambda x: x['companion']['top1'].update(replace=0)))
    other_list = K.P3.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]])
    variant('two windows exchanged in the window list of F_projection', 'F_projection', document(lambda x: x.update(order_sha256=other_list)), 'window list')
    variant('window list of F_projection gone', 'F_projection', document(lambda x: x.pop('order_sha256')))
    cross = folder.parent / ('s07' if folder.name[:3] == 's06' else 's06')
    theirs = lambda arm: K.record((cross / arm).read_bytes())[1]
    def exchange(x):
        for r in x['replicates']:
            r[0], r[1] = r[1], r[0]
    variant('replicate columns L and K of F_projection exchanged', 'F_projection', document(exchange))
    variant('replicates of F_projection hold one value per window', 'F_projection', document(lambda x: x.update(replicates=[(ROWS * 200)[i:i + 5] for i in range(0, 5000, 5)])))
    variant('replicates of F_projection of another seed', 'F_projection', document(lambda x: x.update(replicates=json.loads((cross / 'F_projection').read_bytes())['document']['replicates'])))
    for at in (('point', 'primary'), ('point', 'variants', 'top1')):
        for k in ('losses', 'actions'):
            def one_more(x):
                for a in at:
                    x = x[a]
                x[k] += 1
            variant('one more of the %s of %s' % (k, at[-1]), 'F_projection', document(one_more))
    variant('one deletion more in F_projection', 'F_projection', document(lambda x: x['raw_id'].update(deletions=x['raw_id']['deletions'] + 1)))
    variant('W2 larger by 50 mm in every window', 'F_product', values(lambda v: dict(W2=v['W2'] + 50)))
    variant('W1 and W4 exchanged', 'F_product', values(lambda v: dict(W1=v['W4'], W4=v['W1'])))
    variant('W1 to W4 moved by one window', 'F_product', values(lambda v: {k: np.roll(v[k], 1) for k in ('W1', 'W2', 'W3', 'W4')}))
    variant('all but the errors of F_product of another seed', 'F_product', values(lambda v: {k: x for k, x in theirs('F_product').items() if k != 'errors'}))
    variant('S and N6 of F_statistics exchanged', 'F_statistics', values(lambda v: {'S|F0': v['N6|F0'], 'N6|F0': v['S|F0']}))
    variant('five of the six ratios of item 12a gone', 'F_product', head(lambda x: x.update(item_12a=dict([sorted(x['item_12a'].items())[0]]))))
    variant('N6 and S of C_product exchanged', 'C_product', values(lambda v: dict(locked=v['locked'][:, [0, 2, 1, 3, 4]])))
    variant('values of C_product of another seed', 'C_product', values(lambda v: theirs('C_product')))
    variant('C_product all zero', 'C_product', values(lambda v: {k: 0 * x for k, x in v.items()}))
    variant('transfer of C_product of another seed', 'C_product', values(lambda v: dict(transfer=theirs('C_product')['transfer'])))
    # Supplement 06: the acts. c(h, v): the counts of the head follow the changed flags, as they would if the seed had written them so.
    flags = K.record((folder / 'F_acted').read_bytes())[1]
    names = [k for k in flags if k != 'replaceable']
    def recount(h, v):
        can = v['replaceable'] == 1
        return dict(h, counts={k: dict(acted=int((v[k] == 1).sum()), abstained=int((can & (v[k] == 0)).sum()), not_replaceable=int((~can).sum())) for k in names})
    def flag(change, follow=False):
        def inner(b):
            h, v = K.record(b)
            v = {k: x.copy() for k, x in v.items()}
            v.update(change(v) or {})
            h = recount(h, v) if follow else h
            return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
        return inner
    d.check('the flags taken apart and put together again are the same bytes', flag(lambda v: None, True)((folder / 'F_acted').read_bytes()) == (folder / 'F_acted').read_bytes(), True)
    def turn(k, was):
        def change(v):
            v[k][next(i for i in range(d.n) if v['replaceable'][i] == 1 and v[k][i] == was)] = 1 - was
        return change
    acting = [k for k in names if flags[k].any()]
    d.check('arms that act somewhere, and both kinds of not acting occur', (len(acting) >= 8, bool(((flags['replaceable'] == 1) & (flags['S|F0'] == 0)).any()),
            bool((flags['replaceable'] == 0).any())), (True, True, True))
    print('       counts:', json.loads((folder / 'F_acted').read_bytes().partition(b'\n')[0])['counts'])
    for k in names:
        for was in (0, 1):
            if any(flags['replaceable'][i] == 1 and flags[k][i] == was for i in range(d.n)):
                variant('flag of one window of %s turned from %d to %d' % (k, was, 1 - was), 'F_acted', flag(turn(k, was)), 'its counts are not those of its flags')
        if k in acting:
            variant('one act of %s told as an abstention, the counts too' % k, 'F_acted', flag(turn(k, 1), True), 'C(F0) must act' if k == 'C|F0' else k + ' has a gain of its own')
    for k, reason in (('S|F0', 'not the same decisions'), ('N6|F0', 'M1 where N6 does'), ('M1', 'M1 where N6 does')):
        variant('one abstention of %s told as an act, the counts too' % k, 'F_acted', flag(turn(k, 0), True), reason)
        variant('flags of %s moved by one window' % k, 'F_acted', flag(lambda v: {k: np.roll(v[k], 1)}))
    # An abstention told as an act, for the arms whose choice is stored nowhere else. It may be a true act that changed nothing: accepted, but told.
    tau = {k: [K.fields31.back(r['chosen'])['tau'] for r in x] for k, x in json.loads((folder / 'F_statistics').read_bytes().partition(b'\n')[0])['choices'].items() if k != 'C|F0'}
    fold = [K.features.scenario_fold(x) for x in d.ids]
    def free(k, i):                                      # a window where no other rule forbids the act: finite threshold, and for N6 one below that of N6-1se
        return flags['replaceable'][i] == 1 and flags[k][i] == 0 and (k not in tau or tau[k][fold[i]] < np.inf) and (k[:2] != 'N6' or tau['N6-1se'][fold[i]] > tau[k][fold[i]])
    d.check('no act of the good seed has the gain of C-eval bit for bit', [x for x in K.verdict(folder)[4] if 'is said to have acted' in x], [])
    for k in ('CG|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'M2', 'N6|F0 and M1'):
        arms = k.split(' and ')
        i = next((i for i in range(d.n) if free(arms[0], i)), None)
        if i is None:
            print('       no such window for', k)
            continue
        f = out / ('told as an act ' + k.replace('|', ' '))
        shutil.copytree(folder, f, ignore=shutil.ignore_patterns('later*'))
        (f / 'F_acted').write_bytes(flag(lambda v: [v[q].__setitem__(i, 1.) for q in arms] and None, True)((folder / 'F_acted').read_bytes()))
        v = K.verdict(f)
        d.check('one abstention of %s told as an act, the counts too: accepted, and told' % k, (v[:4], sorted(x for x in v[4] if 'is said to have acted' in x)),
                ((0, [], 'accepted', []), sorted('F_acted: %s is said to have acted in 1 windows where its gain is that of C-eval bit for bit: acts that changed nothing, or abstentions told as acts' % x for x in arms)))
    variant('a flag in a window without an input to replace', 'F_acted', flag(lambda v: v['CG|F0'].__setitem__(int(np.flatnonzero(v['replaceable'] == 0)[0]), 1.), True), 'without an input to replace')
    variant('one window said to have no input to replace', 'F_acted', flag(lambda v: v['replaceable'].__setitem__(int(np.flatnonzero(v['S|F0'] == 0)[0]), 0.), True), 'windows with an input to replace')
    variant('a flag of one half', 'F_acted', flag(lambda v: v['N1|F0'].__setitem__(0, .5)), 'neither 0 nor 1')
    variant('a flag that is missing', 'F_acted', flag(lambda v: v['N6|F0'].__setitem__(int(np.flatnonzero(v['N6|F0'] == 0)[0]), np.nan)), 'arrays')
    variant('abstained and not replaceable as one number', 'F_acted', head(lambda x: [c.update(abstained=c['abstained'] + c['not_replaceable'], not_replaceable=0) for c in x['counts'].values()]),
            'its counts are not those of its flags')
    variant('abstained and not replaceable as one entry', 'F_acted', head(lambda x: x.update(counts={k: dict(acted=c['acted'], not_acted=c['abstained'] + c['not_replaceable']) for k, c in x['counts'].items()})))
    variant('flags of one arm gone', 'F_acted', flag(lambda v: v.pop('N6-1se') is None and None), 'arrays')
    variant('replaceable gone', 'F_acted', flag(lambda v: v.pop('replaceable') is None and None), 'arrays')
    variant('F_acted: flags of another seed', 'F_acted', values(lambda v: theirs('F_acted')))
    variant('F_acted: flags and counts of another seed', 'F_acted', flag(lambda v: theirs('F_acted'), True))
    variant('window list of F_acted: two exchanged', 'F_acted', head(lambda x: x.update(order_sha256=other_list)), 'window list')
    variant('switch and stay exchanged for a copy of the Top-1 version', 'F_projection', document(lambda x: x['point']['variants'].update(switch=x['point']['variants']['top1'])), 'do not add up to the primary version')
    variant('five hits more than losses', 'F_projection', document(lambda x: (lambda c: c.update(loss_hits=c['losses'] + 5, L=(c['losses'] + 5) / c['losses']))(x['point']['variants']['switch'])), 'more hits than losses')
    f = out / 'no F_acted'
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('F_acted'))
    d.check('F_acted alone is gone: it alone is named, C stays accepted', K.verdict(f)[:3], (1, ['F_acted: absent'], 'accepted'))
    # What the small-cell rules hold back must follow from the journal, and nothing may be lost under their name.
    def held_L(x):
        c = x['point']['primary']
        c.update(L=None, loss_hits=None, losses=None)
        x['suppressed'].update({'point/primary/L': 3, 'intervals/L': 3})
        x['intervals']['L'] = dict(valid=None, na=None, interval=None, suppressed_small_cell=True)
        for r in x['replicates']:
            r[0] = None
    variant('the main value L held back as small, with %d windows behind it' % d.n, 'F_projection', document(held_L), 'not what the small-cell rule holds back')
    variant('the same, and the number of windows told as 3', 'F_projection', document(lambda x: (held_L(x), x['support'].update(primary_L=3))), 'windows behind the losses')
    variant('K moved by 0.1, its counts as they were', 'F_projection', document(lambda x: x['point']['primary'].update(K=x['point']['primary']['K'] + .1)), 'K of primary')
    variant('digest of the order of the draws changed', 'F_projection', document(lambda x: x.update(bootstrap_order_sha256='f' * 64)), 'order of the draws')
    variant('replicates and intervals of the refused gate: L moved by five spreads', 'F_projection', document(lambda x: (lambda r: (
        x.update(replicates=r.tolist()), x['intervals'].update(json.loads(json.dumps(K.P3.PS.load_core().intervals(r))))))(
            np.array(x['replicates'], dtype=float) + np.array([5, 0, 0, 0, 0]) * np.array(x['replicates'], dtype=float).std(0))), 'L and its replicates do not belong together')
    variant('all four pooled correlations lost, windows with one of their own there', 'F_projection', document(lambda x: [x['companion'][m][g].update(pooled=None)
            for m in ('top1', 'min6') for g in ('delete', 'legal_delete')]), 'pooled')
    # C is not there: F has its own verdict, and damage in F is still named one by one
    f = out / 'no C'
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('C', 'C_*'))
    d.check('C not offered: F accepted, C not there', K.verdict(f)[:4], (3, [], 'not there', ['no journal: not offered']))
    f = out / 'half C'
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('C', 'C_*'))
    (f / 'C').write_bytes((folder / 'C').read_bytes()[:-9999])
    d.check('the C stream broke: F accepted, C not there', K.verdict(f)[:3], (3, [], 'not there'))
    f2 = out / 'C ended, nothing beside it'
    shutil.copytree(folder, f2, ignore=shutil.ignore_patterns('C_*'))
    code, bad, state, of_C, _, _ = K.verdict(f2)
    d.check('C complete, nothing beside it: F accepted, and the reason says where to look', (code, bad, state, len(of_C), 'receipts and unfinished()' in of_C[0]), (1, [], 'refused', 1, True))
    for name, change, reason in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[5.5]), 'entries of the row'), ('one window name for all', lambda r: r.update(sid='same'), 'a window twice')):
        f = out / ('C ended, nothing beside it, ' + name)
        shutil.copytree(folder, f, ignore=shutil.ignore_patterns('C_*'))
        (f / 'C').write_bytes(rows(change)((folder / 'C').read_bytes()))
        v = K.verdict(f)
        d.check('C complete and wrong, nothing beside it, %s: F accepted, C refused with its reason' % name, (v[0], v[1], v[2], any(reason in x for x in v[3])), (1, [], 'refused', True))
    f = out / 'half C'
    for name, gone, cut, named, gate, state in (
            ('F_product and F_statistics gone', ('F_product', 'F_statistics'), '', ['F_product: absent', 'F_statistics: absent'], 'gate passed', 'accepted'),
            ('head of F_product cut', (), 'F_product', ['F_product: not readable'], 'gate passed', 'accepted'),
            ('no record that states the gate', ('F_product', 'F_statistics', 'F_acted'), '', ['gate not known', 'F_product: absent', 'F_statistics: absent', 'F_acted: absent'],
             'gate not known', 'not judged')):
        g = out / name
        shutil.copytree(folder, g, ignore=shutil.ignore_patterns(*gone))
        if cut:
            (g / cut).write_bytes((folder / cut).read_bytes()[:200])
        v = K.verdict(g)
        d.check(name + ': what is said about the seed is so', (v[0], [x[:len(y)] for x, y in zip(v[1], named)], len(v[1]), v[5].split(', ')[-1], v[2]),
                (1, named, len(named), gate, state))
    f3 = out / 'no F_product'
    shutil.copytree(folder, f3, ignore=shutil.ignore_patterns('F_product'))
    d.check('F_product alone is gone: it alone is named, C stays accepted', K.verdict(f3)[:3], (1, ['F_product: absent'], 'accepted'))
    if folder.name == 's06':                             # good and rare, then the small cells shown although the rule holds them back
        v = K.verdict(folder.parent / 's06_still')
        d.check('every deletion leaves S0 as it is, so no pooled correlation: accepted, named as held back', (v[0], v[1], 'F_projection: companion/top1/delete/pooled' in v[4]), (0, [], True))
        def shown(x):
            c = x['point']['primary']
            k = K.counted(K.journal((folder.parent / 's06_flat/F').read_bytes(), [], 'F')[1])
            c.update(losses=k[0], loss_hits=k[0], L=1.)
            x['suppressed'].pop('point/primary/L')
        variant('counts of three windows shown, their marker gone', 'F_projection', document(shown), 'not what the small-cell rule holds back', folder.parent / 's06_flat')
        variant('a value beside its marker', 'F_projection', document(lambda x: x['point']['primary'].update(losses=17)), 'has a value beside its marker', folder.parent / 's06_flat')
    for arm, change in (('F_statistics', head(lambda x: x.update(table=None))), ('F_product', values(lambda v: dict(errors=v['errors'] + 1000))),
                        ('F_endpoint', document(lambda x: x.update(cells={}, unit='km'))), ('F_profile', document(lambda x: x.update(cells={})))):
        (f / arm).write_bytes(change((folder / arm).read_bytes()))
    code, bad, state, of_C, _, _ = K.verdict(f)
    d.check('and four damaged F records beside it: refused, each of the four named', (code, state, sorted({x.split(':')[0] for x in bad})),
            (1, 'not there', ['F_endpoint', 'F_product', 'F_profile', 'F_statistics']))
    print('       named:', bad)
seeds = ['s06', 's07', 's08']
other = folder.parent / (seeds[(seeds.index(folder.name[:3]) + 1) % 3] + folder.name[3:])
if other.exists():
    for arm in ['F_product', 'F_statistics', 'F_acted', *DOCS] + ['C', 'C_product'] * passed:
        variant('%s taken from another seed' % arm, arm, lambda b: (other / arm).read_bytes())
later = out / 'later'
later.mkdir()
(later / 'F_endpoint_2').write_bytes((folder / 'F_endpoint').read_bytes().replace(b'"arm":"F_endpoint"', b'"arm":"F_endpoint_2"'))
d.check('a record written later in another folder counts, and is accepted', K.verdict(folder, later)[:2], (0, []))
(later / 'F_endpoint_2').write_bytes(b'half')
d.check('refused: the last one written is broken', K.verdict(folder, later)[0], 1)
sys.exit(d.done())
