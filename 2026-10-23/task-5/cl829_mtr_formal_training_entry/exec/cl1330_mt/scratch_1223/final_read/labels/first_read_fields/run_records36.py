"""Replies 03 and supplement 04 on one sealed made-up seed: records without an FDE per window or per action are
accepted, the same with one put back are refused. Usage: run_records36.py <seed folder> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import made35 as d
import numpy as np
import check_records36 as K
from staged_r7 import wire

folder, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
passed = json.loads((folder / 'receipts.json').read_bytes())['passed']
d.check('good records', K.verdict(folder), (0, []))


def variant(name, arm, change):
    f = out / name
    shutil.copytree(folder, f)
    (f / arm).write_bytes(change((folder / arm).read_bytes()))
    code, bad = K.verdict(f)
    d.check('refused: ' + name, code, 1)
    print('       named:', bad)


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
    h, v = K.X.record(blob)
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
for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:
    variant('one array per window more in ' + arm, arm, array)
ROWS = [1.] * d.n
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
            for k, x in v.items()))(*K.X.record(b)))
    variant('errors of F_product moved by one bit', 'F_product', lambda b: (lambda h, v: wire(h) + b''.join((np.nextafter(x, np.inf) if k == 'errors' else x).tobytes()
            for k, x in v.items()))(*K.X.record(b)))
    variant('one replicate row missing in F_projection', 'F_projection', document(lambda x: x['replicates'].pop()))
    variant('E_FDE moved by 1e-6 mm', 'F_endpoint', document(lambda x: x['cells']['E_FDE'].update(point=x['cells']['E_FDE']['point'] + 1e-6)))
seeds = ['s06', 's07', 's08']
other = folder.parent / (seeds[(seeds.index(folder.name[:3]) + 1) % 3] + folder.name[3:])
if other.exists():
    for arm in ['F_product', 'F_statistics', *DOCS] + ['C', 'C_product'] * passed:
        variant('%s taken from another seed' % arm, arm, lambda b: (other / arm).read_bytes())
later = out / 'later'
later.mkdir()
(later / 'F_endpoint_2').write_bytes((folder / 'F_endpoint').read_bytes().replace(b'"arm":"F_endpoint"', b'"arm":"F_endpoint_2"'))
d.check('a record written later in another folder counts, and is accepted', K.verdict(folder, later), (0, []))
(later / 'F_endpoint_2').write_bytes(b'half')
d.check('refused: the last one written is broken', K.verdict(folder, later)[0], 1)
sys.exit(d.done())
