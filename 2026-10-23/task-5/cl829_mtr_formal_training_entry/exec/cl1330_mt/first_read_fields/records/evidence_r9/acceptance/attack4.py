"""Review 2, second half of attack3.py. Usage: attack4.py <seeds folder> <new folder>"""
import sys
import numpy as np
import attack2 as A
from attack2 import K, W, show
import projection39 as P3
import json

J = lambda f, a: json.loads((W / f / a).read_bytes().partition(b'\n')[0])
doc = lambda change: dict(F_projection=lambda h: change(h['document']))
f = K.journal((W / 's06_flat' / 'F').read_bytes(), [], 'F')[1]
d = [x[1:1 + r['order_rows']] for r, x in f]
print('s06_flat, from the F journal: windows with a loss', int(sum((x[:, 5] < -1).any() for x in d)), 'with an action', int(sum((abs(x[:, 5]) > 1).any() for x in d)))
x = J('s06_flat', 'F_projection')['document']
print('  primary cell', x['point']['primary'], {k: v for k, v in x['suppressed'].items() if 'primary' in k})
c = K.counted(f)


def shown(x):
    n, m = c[0], c[1]
    x['point']['primary'].update(L=(n - 1) / n, loss_hits=n - 1, losses=n, K=.5, p=(m - 2) / m, certified=3, actions=m, agreement_hits=m - 2)
    for k in ('point/primary/L', 'point/primary/Kp'):
        x['suppressed'].pop(k)


show('c counts of three windows shown, their markers gone', 's06_flat', records=doc(shown))
show('d K alone moved by 0.1, its counts as they were', 's06', records=doc(lambda x: x['point']['primary'].update(K=x['point']['primary']['K'] - .1)))
show('d2 loss_hits - 5 with L after it', 's06', records=doc(lambda x: (lambda p: p.update(loss_hits=p['loss_hits'] - 5, L=(p['loss_hits'] - 5) / p['losses']))(x['point']['primary'])))


def theirs(x):
    y = J('s07', 'F_projection')['document']
    for k in ('companion', 'intervals', 'replicates', 'support', 'suppressed'):
        x[k] = y[k]


show('e companion, intervals and replicates of another seed', 's06', records=doc(theirs))
y = J('s06', 'F_projection')['document']
print('     s06 top1/delete: pearson n', y['companion']['top1']['delete']['pearson']['n'], 'pooled', y['companion']['top1']['delete']['pooled'])


def lost(x):
    for m in ('top1', 'min6'):
        for g in ('delete', 'legal_delete'):
            x['companion'][m][g]['pooled'] = None


show('f all four pooled correlations lost, windows with their own correlation there', 's06', records=doc(lost))
show('g digest of the bootstrap order changed', 's06', records=doc(lambda x: x.update(bootstrap_order_sha256='f' * 64)))
print('--- C without records beside it')
rows = A.rows
FDE = lambda i: 1234.5 + i
half = lambda ch: (lambda b: rows(ch)(b)[:-9999])
import hashlib
gone = ('C_product', 'C_profile')
show('h half a C journal, nothing wrong in it', 's06', C=half(lambda r, i, x: None), drop=gone)
show('i half a C journal, the CV loss is a list with the FDE', 's06', C=half(lambda r, i, x: r.update(cv_mm=[r['cv_mm'], 5.5])), drop=gone)
show('j whole C journal, the CV loss is a list with the FDE', 's06', C=rows(lambda r, i, x: r.update(cv_mm=[r['cv_mm'], 5.5])), drop=gone)
show('k whole C journal, one more column told by the header', 's06', C=rows(lambda r, i, x: None, lambda h: h.update(columns=h['columns'] + ['FDE'])), drop=gone)
show('l whole C journal, one window name for all', 's06', C=rows(lambda r, i, x: r.update(sid='same')), drop=gone)
print('--- F_product')
import shutil
for nm, cut in (('m head of F_product cut at 200 bytes', 200), ('n F_product empty', 0), ('o F_product cut behind its head', 6000)):
    g = A.out / nm[0]
    shutil.copytree(W / 's06', g, ignore=shutil.ignore_patterns('later*'))
    b = (g / 'F_product').read_bytes()
    (g / 'F_product').write_bytes(b[:cut] if cut < 6000 else b[:-100])
    print('%-70s' % nm, [v if not isinstance(v, list) or len(v) < 6 else len(v) for v in K.verdict(g)])
