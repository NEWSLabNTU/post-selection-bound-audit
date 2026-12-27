"""Second pass of toy16d where the first one was stopped by a neighbour of the change: the digests and headers beside the change follow it.
And the repair of finding 12: one array more in F_statistics, with one, two and three of the three places changed (in memory only)."""
import json
import math
import shutil
import sys
from hashlib import sha256
from pathlib import Path

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
import check_records42 as K

here = Path(__file__).resolve().parent
src, cases = here / 'out60/20261006', here / 'cases_e'
cases.mkdir()
wire = lambda x: (json.dumps(x, allow_nan=False, sort_keys=True, separators=(',', ':')) + '\n').encode()


def case(name, change):
    files = {p.name: p.read_bytes() for p in src.iterdir()}
    change(files)
    to = cases / ('%02d' % (len(list(cases.iterdir())) + 1))
    to.mkdir()
    for k, b in files.items():
        (to / k).write_bytes(b)
    code, f, state, c, held, line = K.verdict(to)
    print('%-70s exit %d | F %-8s %s | C %s %s' % (name, code, 'REFUSED' if f else 'ACCEPTED', [x[:120] for x in f][:3], state, [x[:120] for x in c][:3]))


def edit(files, arm, act):
    h, v = K.record(files[arm])
    v = {k: x.copy() for k, x in v.items()}
    act(h, v)
    h['arrays'] = [[k, list(x.shape)] for k, x in v.items()]
    files[arm] = wire(h) + b''.join(x.astype('<f8').tobytes() for x in v.values())


def follow(files):
    """C_product and C_profile name the changed C."""
    token = sha256(files['C']).hexdigest()
    for arm in ('C_product', 'C_profile'):
        edit(files, arm, lambda h, v: h.update(source=token))


def rows(b):
    at = b.index(b'\n') + 1
    while at < len(b):
        end = b.index(b'\n', at) + 1
        r = json.loads(b[at:end])
        size = 48 * r['rows'] + 16 * r['order_rows']
        yield at, end, r, b[end:end + size]
        at = end + size


def other_input(files):
    b = files['C']
    for at, end, r, _ in rows(b):
        if r['selected']:
            r['selected'] += -1 if r['selected'] > 1 + r['order_rows'] else 1
            files['C'] = b[:at] + wire(r) + b[end:]
            return follow(files)


def other_order(files):
    b = files['C']
    x = list(rows(b))
    two = [wire(r) + d for _, _, r, d in x[:2]]
    files['C'] = b[:x[0][0]] + two[1] + two[0] + b[x[2][0]:]
    follow(files)


def other_agent(files):
    b = files['C']
    at, end, r, _ = next(x for x in rows(b) if len(x[2]['outs']) > 1)
    r['outs'][0], r['outs'][1] = r['outs'][1], r['outs'][0]
    files['C'] = b[:at] + wire(r) + b[end:]
    follow(files)


def other_loss(files):
    b = files['C']
    at, end, r, _ = next(x for x in rows(b) if x[2]['selected'])
    r['fixed'][2] += 1.
    files['C'] = b[:at] + wire(r) + b[end:]
    follow(files)


def limits(files):
    for arm in ('F_product', 'F_statistics', 'F_acted', 'F_decision'):
        def act(h, v):
            h['gate']['high'] *= .5
            if 'table' in h:
                h['table']['model_minus_CV']['ci95'][1] *= .5
        edit(files, arm, act)


case('C: another input of S in one window, digests follow', other_input)
case('C: two windows change places, digests follow', other_order)
case('C: two candidates of one window change places, digests follow', other_agent)
case('C: loss of S on C 1 mm more in the journal alone, digests follow', other_loss)
case('gate: upper limit halved in all four headers and in the table', limits)

# the limits once more, from the sealed F journal and the registered draws alone
b = (src / 'F').read_bytes()
d = np.array([np.nan if r['cv_mm'] is None else np.frombuffer(x, '<f8', 1)[0] - r['cv_mm'] for _, _, r, x in rows(b)])
M = np.random.Generator(np.random.PCG64(20261115)).integers(0, len(d), size=(2000, len(d)))
means = [d[m][np.isfinite(d[m])].mean() for m in M]
g = K.record((src / 'F_product').read_bytes())[0]['gate']
print('limits from the F journal alone: %s | sealed %s' % (np.quantile(means, [.025, .975]).tolist(), [g['low'], g['high']]))


# finding 12: one array more
def donor(files):
    edit(files, 'F_statistics', lambda h, v: v.update(S_donor_choice=np.where(np.arange(len(v['S_choice'])) % 3, -1., 2.)))


case('one array more in F_statistics, acceptance as it is', donor)
K.ARRAYS['F_statistics'].append('S_donor_choice')
case('the same, its name known to check_records42', donor)
K.SHAPES.add('\t'.join(('F_statistics', 'arrays', 'list of 16')))
case('the same, and its length known to SHAPES42', donor)
