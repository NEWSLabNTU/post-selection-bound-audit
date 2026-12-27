"""Review 2. Changed projections, broken C journals, a damaged F_product. Usage: attack3.py <seeds folder> <new folder>"""
import copy
import json
import sys
import numpy as np
import attack2 as A
from attack2 import K, W, head, out, rows, show, wire
import projection39 as P3

J = lambda f, a: json.loads((W / f / a).read_bytes().partition(b'\n')[0])


def supports(folder):
    """Windows behind each count, from the F journal alone: losses and actions over 1 mm, minADE and Top-1; windows with a deletion."""
    f = K.journal((W / folder / 'F').read_bytes(), [], 'F')[1]
    d = [x[1:1 + r['order_rows']] for r, x in f]
    return dict(primary_L=sum((x[:, 5] < -1).any() for x in d), primary_Kp=sum((abs(x[:, 5]) > 1).any() for x in d),
                top1_L=sum((x[:, 3] < -1).any() for x in d), top1_Kp=sum((abs(x[:, 3]) > 1).any() for x in d), deletion=sum(len(x) > 0 for x in d))


doc = lambda change: dict(F_projection=lambda h: change(h['document']))
print('windows behind the counts, from the F journal of s06:', {k: int(v) for k, v in supports('s06').items()})
print('support in the record of s06:', {k: v for k, v in J('s06', 'F_projection')['document']['support'].items() if k != 'companion'})


def all_held(x):
    """What publish_point, publish_companion and publish_intervals write if every cell had two windows."""
    marks = {}
    pt, co = x['point'], x['companion']
    for m in sorted(K.MARKS):
        if m.startswith('intervals/'):
            x['intervals'][m[10:]] = dict(valid=None, na=None, interval=None, suppressed_small_cell=True)
        else:
            cell, fields = P3.PJ.marked_cell(pt, co, m)
            for k in fields:
                cell[k] = P3.PS._blank(cell[k], 2)
        marks[m] = 2
    x['replicates'] = [[None] * 5 for _ in range(1000)]
    x['suppressed'] = marks


held = show('a every cell of the projection held back, none of them small', 's06', records=doc(all_held))
print('     held:', sum('F_projection' in h for h in held), 'lines about the projection')


def one_held(x):
    c = x['point']['primary']
    c.update(L=None, loss_hits=None, losses=None)
    x['suppressed']['point/primary/L'] = 3
    x['intervals']['L'] = dict(valid=None, na=None, interval=None, suppressed_small_cell=True)
    x['suppressed']['intervals/L'] = 3
    for r in x['replicates']:
        r[0] = None


held = show('b the main value L held back as small, 20 windows behind it', 's06', records=doc(one_held))
print('     held:', [h for h in held if 'primary' in h or 'interval' in h])

s = supports('s06_top1')
x = J('s06_top1', 'F_projection')['document']
print('s06_top1: windows from the F journal', {k: int(v) for k, v in s.items()}, '| Top-1 cell', x['point']['variants']['top1'], '| markers', [k for k in x['suppressed'] if 'top1/' in k and k.startswith('point')])
f = K.journal((W / 's06_top1' / 'F').read_bytes(), [], 'F')[1]
c = K.counted(f)


def shown(x):
    x['point']['variants']['top1'].update(L=1., loss_hits=c[2], losses=c[2], K=0., p=1., certified=0, actions=c[3], agreement_hits=c[3])
    for m in ('point/top1/L', 'point/top1/Kp'):
        x['suppressed'].pop(m)


show('c small cells of the Top-1 version shown, their markers gone', 's06_top1', records=doc(shown))
show('d K alone moved by 0.1, its counts as they were', 's06', records=doc(lambda x: x['point']['primary'].update(K=x['point']['primary']['K'] + .1)))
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
