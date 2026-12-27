"""Findings 15 and 16. The sealed records of the made-up seed of toy16c, one thing changed at a time in a copy: what the acceptance check_records42 says.
Also item 12a, the gate limits and the lost donor choice (findings 6, 7, 12)."""
import copy
import json
import shutil
import sys
from pathlib import Path

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
import check_records42 as K

here = Path(__file__).resolve().parent
src, cases = here / 'out60/20261006', here / 'cases'
cases.mkdir()
wire = lambda x: (json.dumps(x, allow_nan=False, sort_keys=True, separators=(',', ':')) + '\n').encode()


def case(name, gone=(), **changes):
    """changes: record -> function of (header, arrays) that changes them in place."""
    to = cases / ('%02d' % (len(list(cases.iterdir())) + 1))
    to.mkdir()
    for p in src.iterdir():
        if p.name in gone:
            continue
        if p.name in changes and p.name != 'C':
            h, v = K.record(p.read_bytes())
            v = {k: x.copy() for k, x in v.items()}
            changes[p.name](h, v)
            h['arrays'] = [[k, list(x.shape)] for k, x in v.items()]
            (to / p.name).write_bytes(wire(h) + b''.join(x.astype('<f8').tobytes() for x in v.values()))
        elif p.name in changes:
            (to / p.name).write_bytes(changes[p.name](p.read_bytes()))
        else:
            shutil.copyfile(p, to / p.name)
    code, f, state, c, held, line = K.verdict(to)
    n61 = [x for x in held if 'N6-1se' in x]
    print('%-66s exit %d | F %-8s %s | C %s %s | lines about N6-1se %s' % (name, code, 'REFUSED' if f else 'ACCEPTED', [x[:110] for x in f][:3], state, [x[:110] for x in c][:2], n61))


def put(path, value):
    def act(h, v):
        x = h['document']
        for k in path[:-1]:
            x = x[k]
        x[path[-1]] = value(x[path[-1]]) if callable(value) else value
    return act


def swap(*pairs):
    def act(h, v):
        c = h['document']['cells']
        for a, b in pairs:
            c[a], c[b] = c[b], c[a]
    return act


h, v = K.record((src / 'F_acted').read_bytes())
s, sv = K.record((src / 'F_statistics').read_bytes())
p, _ = K.record((src / 'F_projection').read_bytes())
q, _ = K.record((src / 'F_product').read_bytes())
g = p['document']['point']
print('gate', s['gate'])
print('N6 acts in', int(v['N6|F0'].sum()), 'windows, N6-1se in', int(v['N6-1se'].sum()), ', N6-1se without N6 in', int(((v['N6-1se'] == 1) & (v['N6|F0'] == 0)).sum()), '| S acts in', int(v['S|F0'].sum()))
print('item 12a', q['item_12a'])
print('variants of the projection', list(g['variants']), '| primary', g['primary'])
print('arrays of F_statistics', [a[0] for a in s['arrays']], '| any place in the ten records with the word donor_choice:',
      any(b'donor_choice' in f.read_bytes() for f in src.iterdir()))
case('nothing')
case('F_acted not there', gone=('F_acted',))
case('F_decision not there', gone=('F_decision',))


def one_more(h, v):
    k = int(np.flatnonzero((v['replaceable'] == 1) & (v['N6|F0'] == 0))[0])
    v['N6-1se'][k] = 1
    h['counts']['N6-1se']['acted'] += 1
    h['counts']['N6-1se']['abstained'] -= 1


case('one window: N6-1se said to act, N6 not', F_acted=one_more)


def other_choice(b):
    """The first row of C in which S chose an input names the next input instead."""
    at = b.index(b'\n') + 1
    while True:
        end = b.index(b'\n', at) + 1
        r = json.loads(b[at:end])
        if r['selected']:
            r['selected'] = r['selected'] - 1 if r['selected'] > 1 + r['order_rows'] else r['selected'] + 1
            return b[:at] + wire(r) + b[end:]
        at = end + 48 * r['rows'] + 16 * r['order_rows']


case('C: another input of S in one window', C=other_choice)
case('F_profile: 1 s and 3 s change places', F_profile=swap(('mean64_10_all', 'mean64_30_all')))
case('the same, and no C there', gone=('C', 'C_product', 'C_profile'), F_profile=swap(('mean64_10_all', 'mean64_30_all')))


def two(h, v):
    d = h['document']
    for part in ('cells', 'C_minus_F'):
        d[part]['mean64_10_all'], d[part]['mean64_30_all'] = d[part]['mean64_30_all'], d[part]['mean64_10_all']


case('the same in F_profile and C_profile', F_profile=swap(('mean64_10_all', 'mean64_30_all')), C_profile=two)


def variant(h, v):
    c = h['document']['point']['variants']['top1']
    c['loss_hits'] -= 1
    c['L'] = c['loss_hits'] / c['losses']


def primary(h, v):
    c = h['document']['point']['primary']
    c['certified'] -= 1
    c['K'] = c['certified'] / c['actions']


case('projection: one hit less in the Top-1 version, its L with it', F_projection=variant)
case('projection: one certified less in the primary version, its K with it', F_projection=primary)


def ratio(h, v):
    c = next(c for c in h['item_12a'].values() if c['used'] > 4)
    c['point'] *= 2


case('item 12a: one ratio doubled', F_product=ratio)


def limits(h, v):
    h['gate']['high'] *= .5
    if 'table' in h:
        h['table']['model_minus_CV']['ci95'][1] *= .5


case('gate: upper limit halved in both records and in the table', F_product=limits, F_statistics=limits)
