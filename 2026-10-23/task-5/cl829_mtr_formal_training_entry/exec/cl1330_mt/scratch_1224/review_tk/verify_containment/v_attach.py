"""Finding 2: what can leave executed29.attach when one seed's cell of the executed share is damaged in any way. Reads plain_06 only, writes nothing."""
import json
import os
import sys
from collections import Counter
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path.insert(0, str(BASE / 'first_read_two_kept/code'))
import check_extra42 as X
import common41 as c
import paper29
import mtr_parent29
import staged_r11 as staged

J = lambda p: json.loads(Path(p).read_bytes())
states = {s: J(RUN / ('admin/HANDED_%d.json' % s)) for s in c.SEEDS}


def reader(folders):
    def read(arm):
        p, = [Path(f) / arm for f in folders if (Path(f) / arm).exists()]
        return p.read_bytes()
    return read


index = states[c.SEEDS[0]]['handed']['index']
parts = {s: staged.restore(x['handed'], reader(x['folders']), index) for s, x in states.items()}
ids = tuple(r['sid'] for r, _ in X.R.journal(reader(states[c.SEEDS[0]]['folders'])('F'), [], 'F')[1])
result = staged.combined(parts, ids, c.registered(len(ids)), index)
side, products = result.internal['gain24'], {s: parts[s].product for s in c.SEEDS}
report = dict(result.internal, gain24={k: v for k, v in side.items() if not k.startswith('executed')})
good, one = {s: parts[s].executed for s in c.SEEDS}, c.SEEDS[1]


def tried(x):
    cells = dict(good)
    cells[one] = x
    return staged.three.attach_executed(report, products, cells)


assert tried(good[one])['executed_mm'] == side['executed_mm'] and side['executed_status'] == 'same_read'
odd = [None, 'x', 3, [], {}, {'absent': 'why'}]
for k in good[one]:
    odd += [dict(good[one], **{k: v}) for v in (None, 'x', float('nan'), float('inf'), 1e308, -1e308, 0, [], True, 10 ** 400)]
said, out, blank = Counter(), Counter(), 0
for x in odd:
    try:
        r = tried(x)
        said[r['executed_status']] += 1
        text = mtr_parent29.supplement(dict(report, gain24=r), paper29).split('\n')
        head = text[0].split('\t')
        blank += r['executed_status'] != 'same_read' and all(v.split('\t')[head.index('R_mm') if 'R_mm' in head else 8] != '' for v in text[1:-1])
    except Exception as e:
        v = [k for k in good[one] if isinstance(x, dict) and x.get(k) != good[one][k]]
        out[type(e).__name__, str(v), 'huge integer' if any(type(x[k]) is int and x[k] > 1e300 for k in v) else 'other'] += 1
print('tried', len(odd), '| status', dict(said))
print('got out of attach', dict(out))
print('attach told a reason and the gain columns of every row stayed filled:', blank)
print('head', head[:14])
