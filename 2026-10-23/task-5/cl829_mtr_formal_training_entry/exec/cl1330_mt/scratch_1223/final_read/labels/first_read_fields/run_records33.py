"""Reply 03, items 3 and 4, on one sealed made-up seed: the per-window FDE number against the generator's own truth,
check_records33 on good records, and records it must refuse. Usage: run_records33.py <seed folder> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import made33 as d
import numpy as np
import check_records33 as K
from staged_r5 import wire

folder, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
seed, large, good, kind = json.loads((folder / 'receipts.json').read_bytes())['args']
d.check('good records', K.verdict(folder), (0, []))
h, v = K.record((folder / 'F_statistics').read_bytes())
want = []
for i, c in enumerate(v['S_choice'].astype(int)):
    m, raw, y, _, _ = d.window(seed, i, large, good == 'good', kind)
    swaps = [j for j, t in enumerate(m.physical) if t[0] == 2]
    last = [1000 * float(np.hypot(*(raw['traj'][j, raw['top1'][j], 29].astype(float) - y[29]))) for j in ([0, swaps[c]] if c >= 0 else [0, 0])]
    want.append(last[0] - last[1])
d.check('one number per window, against the generator\'s truth', np.abs(v['S_native_FDE_gain'] - want).max() <= 1e-9, True)
acted = int((v['S_choice'] >= 0).sum())
d.check('some windows acted and some did not', 0 < acted < d.n, True)
print('       windows where S acted: %d of %d' % (acted, d.n))
d.check('the header says what the number is', h['S_native_FDE_gain'].startswith('FDE of S0 minus'), True)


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


def series(name, change):
    def inner(blob):
        h, v = K.record(blob)
        v = {k: x.copy() for k, x in v.items()}
        change(v)
        h['arrays'] = [[k, list(x.shape)] for k, x in v.items()]
        return wire(h) + b''.join(x.tobytes() for x in v.values())
    return inner


for arm in ('F', 'C'):
    variant(arm + ' journal with an FDE column, header tells', arm, lambda b: column(b, True))
    variant(arm + ' journal with an FDE column, header silent', arm, lambda b: column(b, False))
variant('FDE number shifted by one window', 'F_statistics', series('', lambda v: v.update(S_native_FDE_gain=np.roll(v['S_native_FDE_gain'], 1))))
variant('S_choice and FDE number shifted together', 'F_statistics', series('', lambda v: v.update(
    S_native_FDE_gain=np.roll(v['S_native_FDE_gain'], 1), S_choice=np.roll(v['S_choice'], 1))))
variant('one FDE number changed by 1e-6 mm', 'F_statistics', series('', lambda v: v['S_native_FDE_gain'].__setitem__(int(np.argmax(v['S_choice'])), v['S_native_FDE_gain'][int(np.argmax(v['S_choice']))] + 1e-6)))
variant('FDE number absent', 'F_statistics', series('', lambda v: v.pop('S_native_FDE_gain')))
variant('one replicate row missing', 'F_projection', lambda b: wire((lambda x: (x['document']['replicates'].pop(), x)[1])(json.loads(b))))
sys.exit(d.done())
