"""Replies 03 and supplement 04 on one sealed made-up seed: records without an FDE per window or per action are
accepted, the same with one put back are refused. Usage: run_records39.py <seed folder> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import made35 as d
import numpy as np
import check_records39 as K
from staged_r9 import wire

folder, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
passed = json.loads((folder / 'receipts.json').read_bytes())['passed']
good = K.verdict(folder)
d.check('good records', good[:4], (0, [], 'accepted' if passed else 'not due', []))
print('       held back:', len(good[4]), good[5])


def variant(name, arm, change):
    f = out / name.replace(':', '')
    shutil.copytree(folder, f)
    (f / arm).write_bytes(change((folder / arm).read_bytes()))
    code, bad, state, of_C, _, _ = K.verdict(f)
    # A change in a record of C must never touch the verdict on F, and one in F is named on the side of F.
    d.check('refused: ' + name, (code, bool(bad), state if arm[0] == 'C' else 'any'), (1, arm[0] == 'F', 'refused' if arm[0] == 'C' else 'any'))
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


for arm in ('F', 'C') if passed else ('F',):
    variant(arm + ' journal with an FDE column, header tells', arm, lambda b: column(b, True))
    variant(arm + ' journal with an FDE column, header silent', arm, lambda b: column(b, False))
    variant(arm + ' journal with a number more in a window row', arm, field)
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
d.check('the rows taken apart and put together again are the same bytes', rows(same)((folder / 'F').read_bytes()) == (folder / 'F').read_bytes(), True)
for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=[r['cv_mm'], 5.5])), ('CV loss is a text', lambda r: r.update(cv_mm='5.5')),
                     ('superset index holds the FDE', lambda r: r.update(ix=5.5)), ('an FDE added to the slots', lambda r: r['slots'].append(5.5)),
                     ('outside list holds the future', lambda r: r.update(outs=[[1., 2.]] * 30)), ('chosen input holds the FDE', lambda r: r.update(selected=5.5)),
                     ('fixed column holds the FDE', lambda r: r.update(fixed=[5.5] * 5)), ('one window name for all', lambda r: r.update(sid='same')),
                     ('one superset index for all', lambda r: r.update(ix=0))):
    variant('F rows: ' + name, 'F', rows(change))
for name, change in (('menu', ROWS), ('source', ROWS), ('order', ROWS), ('index', 'x'), ('unit', 'm'), ('dtype', '<f4'), ('formal', 'f' * 64)):
    variant('F header: another ' + name, 'F', rows(same, lambda h: h.update({name: change})))
if passed:
    for name, change in (('CV loss is a list with the FDE', lambda r: r.update(cv_mm=dict(FDE=5.5))), ('an FDE added to the outside list', lambda r: r['outs'].append(5.5)),
                         ('chosen input holds the FDE', lambda r: r.update(selected=5.5)), ('no fixed columns', lambda r: r.update(fixed=[None] * 5))):
        variant('C rows: ' + name, 'C', rows(change))
for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:
    variant('one array per window more in ' + arm, arm, array)
DOCS = ['F_projection', 'F_profile', 'F_endpoint'] + ['C_profile'] * passed
for arm in DOCS:
    variant('per-window FDE named in ' + arm, arm, document(lambda x: x.update(FDE_of_windows=ROWS)))
    variant('per-window list under a neutral name in ' + arm, arm, document(lambda x: x.update(end_error_mm=ROWS)))
    variant('per-window list under a known name in ' + arm, arm, document(lambda x: x.update(seed=ROWS)))
    variant('one number per window by window name in ' + arm, arm, document(lambda x: x.update(windows=dict(zip(d.ids, ROWS)))))
for arm in ['F_product', 'F_statistics'] + ['C_product'] * passed:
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
if passed:
    for k in ABSENTEES:
        variant('%s not computed, but its reason replaced by 0' % k, 'F_projection', document(lambda x: x['absent'].update({k: 0})))
        variant('%s no longer named as absent' % k, 'F_projection', document(lambda x: x['absent'].pop(k)))
    for k in ABSENTEES[2:]:
        variant('%s written as 0' % k, 'F_projection', document(lambda x: x['companion']['min6']['delete'].update({k: 0})))
    variant('fixed6 written as 0', 'F_projection', document(lambda x: x['companion'].update(fixed6=0)))
    variant('replacement group written as 0', 'F_projection', document(lambda x: x['companion']['top1'].update(replace=0)))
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
    f3 = out / 'no F_product'
    shutil.copytree(folder, f3, ignore=shutil.ignore_patterns('F_product'))
    d.check('F_product alone is gone: it alone is named, C stays accepted', K.verdict(f3)[:3], (1, ['F_product: absent'], 'accepted'))
    f4 = out / 'constant pooled correlation'
    shutil.copytree(folder, f4)
    (f4 / 'F_projection').write_bytes(document(lambda x: x['companion']['top1']['delete'].update(pooled=None))((folder / 'F_projection').read_bytes()))
    d.check('a pooled correlation of equal values is blank: accepted, named as held back', (K.verdict(f4)[0], 'F_projection: companion/top1/delete/pooled' in K.verdict(f4)[4]), (0, True))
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
    for arm in ['F_product', 'F_statistics', *DOCS] + ['C', 'C_product'] * passed:
        variant('%s taken from another seed' % arm, arm, lambda b: (other / arm).read_bytes())
later = out / 'later'
later.mkdir()
(later / 'F_endpoint_2').write_bytes((folder / 'F_endpoint').read_bytes().replace(b'"arm":"F_endpoint"', b'"arm":"F_endpoint_2"'))
d.check('a record written later in another folder counts, and is accepted', K.verdict(folder, later)[:2], (0, []))
(later / 'F_endpoint_2').write_bytes(b'half')
d.check('refused: the last one written is broken', K.verdict(folder, later)[0], 1)
sys.exit(d.done())
