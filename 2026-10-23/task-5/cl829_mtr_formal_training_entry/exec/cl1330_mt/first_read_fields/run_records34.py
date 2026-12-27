"""Replies 03 and supplement 04 on one sealed made-up seed: records without an FDE per window or per action are
accepted, the same with one put back are refused. Usage: run_records34.py <seed folder> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import made34 as d
import numpy as np
import check_records34 as K
from staged_r6 import wire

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
    h, v = K.record(blob)
    v = dict(v, last=np.arange(d.n, dtype=float))
    return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.tobytes() for x in v.values())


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
variant('per-window FDE named in F_endpoint', 'F_endpoint', document(lambda x: x.update(FDE_of_windows=[1.] * d.n)))
variant('one replicate row missing in F_endpoint', 'F_endpoint', document(lambda x: x['replicates'].pop()))
variant('two replicate columns exchanged in F_endpoint', 'F_endpoint', document(lambda x: [r.insert(0, r.pop(1)) for r in x['replicates']]))
variant('one aggregate missing in F_endpoint', 'F_endpoint', document(lambda x: x['cells'].pop('Hdel_FDE')))
if passed:
    variant('one replicate row missing in F_projection', 'F_projection', document(lambda x: x['replicates'].pop()))
    variant('E_FDE moved by 1e-6 mm', 'F_endpoint', document(lambda x: x['cells']['E_FDE'].update(point=x['cells']['E_FDE']['point'] + 1e-6)))
sys.exit(d.done())
