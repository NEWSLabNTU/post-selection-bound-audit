"""(b) 2,000 replicate means put at every dict and list node of every JSON member of the joint folder, into the tables, and as a
file of their own. (c) joint document: each of the four written as 0, at every place where its value or reason could stand."""
import copy, json, shutil, sys, contextlib, io
from pathlib import Path
import made35 as d
import check_extra39 as X, mtr_sink39 as sink, projection39 as P
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
R, OUT = W / 'ff9_t4', W / 'ff9_rev1/joint_try'
OUT.mkdir(exist_ok=True)
J = lambda p: json.loads(Path(p).read_bytes())
seeds = [(J(R / s / 'receipts.json')['handed'], [R / s]) for s in ('s06', 's07', 's08')]
src = R / 'jointA/aggregate'
N = sink.NAMES
files = X.rebuild(seeds, [int(s) for s in J(src / N['certificate'])['seeds']])
means = json.loads((R / 's06/F_endpoint').read_bytes().partition(b'\n')[0])['document']['replicates']
W4 = [r[3] for r in means]
base = {k: (src / v).read_bytes() for k, v in N.items()}
print('unchanged:', X.verdict(src, seeds, files)[:2])
n = [0]
def ask(changed):
    """changed: member -> new bytes; the exit record names the new bytes, as a wrong program would leave it."""
    n[0] += 1
    f = OUT / ('t%05d' % (n[0] % 3))                       # three folders used again and again, my own
    f.mkdir(exist_ok=True)
    e = json.loads(base['exit'])
    for k, v in N.items():
        blob = changed.get(k, base[k])
        if k in changed: e[k] = d.H(blob)
        (f / v).write_bytes(blob if k != 'exit' else sink.wire(e))
    return X.verdict(f, seeds, files)
def nodes(x, at=()):
    if isinstance(x, (dict, list)):
        yield at
        for k in (x if isinstance(x, dict) else range(len(x))):
            yield from nodes(x[k], at + (k,))
def put(doc, at, value, key='x'):
    doc = copy.deepcopy(doc); y = doc
    for k in at: y = y[k]
    if isinstance(y, dict): y[key] = value
    else: y.append(value)
    return doc
taken = []
for k in ('endpoint', 'projection', 'profile', 'statistics', 'certificate', 'exit'):
    x = json.loads(base[k]); places = list(nodes(x)); step = max(1, len(places) // 60); tried = 0
    for at in places[::step]:
        tried += 1
        if k == 'exit':
            f = OUT / 'e'; f.mkdir(exist_ok=True)
            for q, v in N.items(): (f / v).write_bytes(base[q] if q != 'exit' else sink.wire(put(x, at, W4)))
            v = X.verdict(f, seeds, files)
        else:
            v = ask({k: sink.wire(put(x, at, W4))})
        if v[0] != 1: taken.append((k, at, v[0]))
    print('%-12s %d places of %d tried, taken: %d' % (k, tried, len(places), sum(t[0] == k for t in taken)))
for k in ('primary', 'supplement'):
    print(k, 'means appended to the table:', ask({k: base[k] + ('\n'.join(map(str, W4)) + '\n').encode()})[0])
# a file of its own in the joint folder
f = OUT / 'own'; f.mkdir(exist_ok=True)
for q, v in N.items(): (f / v).write_bytes(base[q])
(f / 'MTR_F_ENDPOINT_REPLICATES.json').write_bytes(sink.wire(dict(replicates=means)))
v = X.verdict(f, seeds, files); print('means in a file of their own beside the eight members:', v[0], v[1])
# (c)
x = json.loads(base['projection']); bad = []
def zero(name, change):
    y = copy.deepcopy(x); change(y); v = ask({'projection': sink.wire(y)}); print('  %-66s -> %d %s' % (name, v[0], v[1][:1]))
    if v[0] != 1: bad.append(name)
for k in P.ABSENT:
    zero('top absent.%s = 0' % k, lambda y: y['absent'].update({k: 0}))
    for s in ('20261006', '20261008'):
        zero('seed %s absent.%s = 0' % (s, k), lambda y: y['seeds'][s]['absent'].update({k: 0}))
for where in (lambda y: y['site']['companion_mean'], lambda y: y['seeds']['20261007']['companion']):
    zero('fixed6 = 0 in a companion', lambda y: where(y).update(fixed6=0))
    for m in ('top1', 'min6'):
        zero(m + ' replace = 0', lambda y: where(y)[m].update(replace=0))
        for g in ('delete', 'legal_delete'):
            for q in ('magnitude_motion', 'sign_motion'):
                zero('%s %s %s = 0' % (m, g, q), lambda y: where(y)[m][g].update({q: 0}))
                zero('%s %s %s = 0.0' % (m, g, q), lambda y: where(y)[m][g].update({q: 0.0}))
print('TAKEN', taken, bad)
