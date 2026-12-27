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
D = lambda f, arm: json.loads((f / arm).read_bytes().split(b'\n', 1)[0])
E = D(cross, 'F_endpoint')['document']
def ends(keys):
    def change(x):
        for k in keys:
            j = x['columns'].index(k)
            x['cells'][k] = E['cells'][k]
            for r, q in zip(x['replicates'], E['replicates']):
                r[j] = q[j]
    return change
for keys in (['E_FDE'], ['H_FDE'], ['Hdel_FDE'], ['W4_FDE'], ['W2_FDE'], ['H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE']):
    probe('F_endpoint: %s, cell and replicates of the other seed' % ' '.join(keys), {'F_endpoint': document(ends(keys))})
T = D(cross, 'F_statistics')['table']
SEVEN = ('E', 'H', 'Hdel', 'Hdelall', 'W', 'CV', 'model_minus_CV')
rest = [k for k in T if k not in SEVEN]
print('   rows of the table', len(T), 'outside the seven', len(rest), rest)
own = D(folder, 'F_statistics')['table']
one = [k for k in rest if own[k] != T[k]]
probe('F_statistics: every row but the seven of the other seed (%d rows differ)' % len(one), {'F_statistics': head(lambda x: x['table'].update({k: T[k] for k in rest}))})
probe('F_statistics: the seven of the other seed', {'F_statistics': head(lambda x: x['table'].update({k: T[k] for k in SEVEN}))})
O = K.record((cross / 'F_statistics').read_bytes())[1]
probe('F_product: W3 of the other seed, main follows', {'F_product': arrays(lambda v, h: (lambda w: (v.update(W3=w), v['main'].__setitem__((slice(None), 1), w), v['main'].__setitem__((slice(None), 7), v['main'][:, 0] - w), v['second'].__setitem__(slice(None), v['main'])))(K.record((cross / 'F_product').read_bytes())[1]['W3']))})
P = D(cross, 'F_product')
probe('F_product: native S FDE of the other seed', {'F_product': head(lambda x: x['native27'].update({k: v for k, v in P['native27'].items() if 'S_native_FDE' in k}))})
probe('F_product: native S ADE of the other seed', {'F_product': head(lambda x: x['native27'].update({k: v for k, v in P['native27'].items() if 'S_native_ADE' in k}))})
print('   native27', sorted(P['native27']))
J = D(cross, 'F_projection')['document']
probe('F_projection: B_mm, band_D_mm, zero counts of the other seed', {'F_projection': document(lambda x: x['point'].update({k: J['point'][k] for k in ('B_mm', 'band_D_mm', 'g_zero', 'zero_error_time_pairs')}))})
probe('F_projection: gain_side of the other seed', {'F_projection': document(lambda x: x['point'].update(gain_side=J['point']['gain_side']))})
def hits(x):
    for c in (x['point']['primary'], x['point']['variants']['top1']):
        c['loss_hits'] += 5; c['L'] = c['loss_hits'] / c['losses']; c['certified'] -= 5; c['K'] = c['certified'] / c['actions']
probe('F_projection: five more loss hits, five fewer certified, ratios follow', {'F_projection': document(hits)})
