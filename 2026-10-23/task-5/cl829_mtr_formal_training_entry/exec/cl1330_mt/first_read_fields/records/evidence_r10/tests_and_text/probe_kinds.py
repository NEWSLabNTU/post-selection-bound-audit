"""Changes of sealed made-up records, each on a fresh copy in my folder, judged by check_records40.verdict. Usage: probe_records.py <new folder> <seed folder> <other seed folder>"""
import sys, json, shutil
from pathlib import Path
F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, F)
import made40 as d
import numpy as np
import check_records40 as K
from staged_r10 import wire
out, folder, cross = map(Path, sys.argv[1:4])
out.mkdir(parents=True)
flags = K.record((folder / 'F_acted').read_bytes())[1]
names = [k for k in flags if k != 'replaceable']
fold = np.array([K.features.scenario_fold(x) for x in d.ids])
def recount(h, v):
    can = v['replaceable'] == 1
    return dict(h, counts={k: dict(acted=int((v[k] == 1).sum()), abstained=int((can & ~(v[k] == 1)).sum()), not_replaceable=int((~can).sum())) for k in names})
pack = lambda h, v: wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
def acts(change, follow=True):
    def inner(b):
        h, v = K.record(b)
        v = {k: x.copy() for k, x in v.items()}
        change(v)
        return pack(recount(h, v) if follow else h, v)
    return inner
def arrays(change):
    def inner(b):
        h, v = K.record(b)
        v = {k: x.copy() for k, x in v.items()}
        change(v, h)
        return pack(h, v)
    return inner
def document(change):
    def inner(b):
        x = json.loads(b)
        change(x['document'])
        return wire(x)
    return inner
def head(change):
    def inner(b):
        line, _, rest = b.partition(b'\n')
        x = json.loads(line)
        change(x)
        return wire(x) + rest
    return inner
count = [0]
def probe(name, changes, drop=()):
    count[0] += 1
    f = out / ('%03d' % count[0])
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('later*', *drop))
    for arm, change in changes.items():
        b = (f / arm).read_bytes()
        n = change(b)
        assert n != b, name
        (f / arm).write_bytes(n)
    code, bad, state, of_C, *_ = K.verdict(f)
    print('%-9s %s | %s %s %s' % ('ACCEPTED' if code in (0, 3) and not bad and state != 'refused' else 'refused', name, code, bad[:3], of_C[:2] if state == 'refused' else ''))
from math import fsum
t = K.record((folder / 'F_statistics').read_bytes())[1]
w2 = fsum(K.record((folder / 'F_product').read_bytes())[1]['W2']) / d.n
def terms(v):
    m = lambda x: fsum(x) / d.n
    A, B = v['S|F0'] == 1, v['N6|F0'] == 1
    X, Y = t['S|F0'] - t['baseline'], t['N6|F0'] - t['baseline']
    U, I, Z = A & ~B, A & B, ~A & B
    b, D, O = m(U * X), m(I * (X - Y)), -m(Z * Y)
    return dict(only_S=int(U.sum()), both=int(I.sum()), only_N6=int(Z.sum()), none=int((~A & ~B).sum())), 'B_S %.3f D_I %.3f O %.3f G_U %.3f | W2 minus the sum %.1e' % (b, D, O, m(U * abs(X)), w2 - (b + D + O))
print('sealed :', *terms(flags))
x = {k: v.copy() for k, v in flags.items()}
for i in np.flatnonzero((x['S|F0'] == 1) & (x['N6|F0'] == 0)):
    y = {k: v.copy() for k, v in x.items()}
    y['N6|F0'][i] = y['M1'][i] = 1.
    f = out / ('w%d' % i)
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('later*'))
    h = K.record((folder / 'F_acted').read_bytes())[0]
    (f / 'F_acted').write_bytes(pack(recount(h, y), y))
    r = K.verdict(f)
    print('window %d, N6 and M1 told as acts: acceptance' % i, r[:4], *terms(y))
