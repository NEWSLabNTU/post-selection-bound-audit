from rv_common import *
import copy, math
import numpy as np
out = R / 'c'; out.mkdir()
S6, S7, S8 = d.SEEDS
body = J(W / 'jointA/aggregate/MTR_F_STATISTICS_PRIVATE.json')
def verdict(name, b):
    f = out / (name + '.json'); f.write_bytes(sink.wire(b))
    c, a, h = check_statistics30.verdict(f)
    print('check |', name, '| exit', c, '| absent', len(a), a[:2], '| held', len(h))
verdict('unchanged', body)
b = copy.deepcopy(body)
gone = sorted({k for g in b['gates'].values() for k in g if k not in fields30.KEYS})
for g in b['gates'].values():
    for k in gone: g.pop(k, None)
verdict('everything but the 19 names removed (%d names)' % len(gone), b)
b = copy.deepcopy(body); b['beside_the_tables'] = {'absent': 'KeyError'}; verdict('item 12a and native totals lost', b)
b = copy.deepcopy(body); b['gates'][str(S7)]['label_in_main'] = dict(n=3, mean=.5, median=.41, q25=.33, q75=.52, ci95=[.1, .9]); verdict('other cell n=3 with quantiles', b)
b = copy.deepcopy(body); b['gates'][str(S7)] = b['gates'][str(S6)]; verdict('table of 06 stored as 07', b)
b = copy.deepcopy(body); b['gates'][str(S7)]['R2'] = dict(n=0); verdict('R2 of one seed with n=0', b)
b = copy.deepcopy(body)
for k in fields30.KEYS[:14]: b['gates'][str(S8)].pop(k)
verdict('a seed without any window of 32 candidates (names never made)', b)

# restore: mixtures and wrong index
def tryit(name, seed, rc, read, index=d.index):
    try:
        p = st.restore(seed, rc, read, index); print('restore |', name, '| accepted; gate table', p.gate is not None, 'C', p.C is not None)
    except Exception as e: print('restore |', name, '| refused', type(e).__name__, e)
rc8, rc4, rc7 = (J(W / x / 'receipts.json')['receipts'] for x in ('s08', 's08_four', 's07'))
rd = lambda x: lambda arm: (W / x / arm).read_bytes()
tryit('08 records asked for as 07', S7, rc8, rd('s08'))
tryit('wrong index', S8, rc8, rd('s08'), 'a' * 64)
tryit('F_statistics of another run, its own digest', S8, dict(rc8, F_statistics=rc4['F_statistics']), lambda a: rd('s08_four' if a == 'F_statistics' else 's08')(a))
tryit('C_product of another run, its own digest', S8, dict(rc8, C_product=rc4['C_product']), lambda a: rd('s08_four' if a == 'C_product' else 's08')(a))
tryit('F_product of another run, its own digest', S8, dict(rc8, F_product=rc4['F_product']), lambda a: rd('s08_four' if a == 'F_product' else 's08')(a))
tryit('C_product receipt dropped, C receipt kept', S8, {k: v for k, v in rc8.items() if k != 'C_product'}, rd('s08'))
tryit('F_statistics receipt dropped', S8, {k: v for k, v in rc8.items() if k != 'F_statistics'}, rd('s08'))

# small numerator in item 12a: 3 windows left
p, f = stage(S6, out / 'live')
raw = p.gate
got = json.loads((out / 'live/F_statistics').read_bytes().split(b'\n', 1)[0])['table']
def same(x, y):          # own comparison, no use of fields30
    if isinstance(x, dict): return set(map(str, x)) == set(y) and all(same(v, y[str(k)]) for k, v in x.items())
    if isinstance(x, (list, tuple)): return len(x) == len(y) and all(same(a, c) for a, c in zip(x, y))
    if isinstance(x, (float, np.floating)): return type(y) is float and float(x).hex() == y.hex()
    return x == y
bad = [k for k in raw if not (got[k] == {'n': raw[k]['n']} if 'n' in raw[k] and raw[k]['n'] <= 4 else same(raw[k], got[k]))]
print('table of the file against the raw bootstrap output: names', set(raw) == set(got), 'cells', len(raw), 'different', bad)
print('small cells in a normal seed:', [(k, v) for k, v in got.items() if set(v) == {'n'}])
rest = {S7: stored('s07'), S8: stored('s08')}
f0 = p.product.placebo[0]
x = f0['swap', 'donor'].copy(); x[3:] = np.nan; f0['swap', 'donor'] = x
folder = d.Folder(out / 'small')
q = copy.copy(p); q.receipts = {k: v for k, v in p.receipts.items() if k != 'F_product'}; q.unrecorded = {}
st.keep(q, folder, 'F_product', lambda: st.product_record(q, d.draws))
print('small: unrecorded', q.unrecorded)
def read(arm): return ((out / 'small') if arm == 'F_product' else (out / 'live') / '' if True else None).joinpath(arm).read_bytes() if arm == 'F_product' else (out / 'live' / arm).read_bytes()
r2 = st.restore(S6, q.receipts, read, d.index)
for name, part in (('in memory', q), ('restored', r2)):
    rc, root, r, pr = finish({S6: part, **rest}, out / ('small ' + name))
    z = J(root / sink.NAMES['statistics'])['beside_the_tables']['item_12a']['swap|donor']
    pts = [c.get('point') for c in z['per'].values()]
    print('small |', name, '| rc', rc[0], '| per', pts, '| mean', z['mean_of_ratios'],
          '| 3*mean - others', None if z['mean_of_ratios'] is None else 3 * z['mean_of_ratios'] - sum(v for v in pts if v is not None),
          '| true point', st.joint.placebo(x, f0['swap', 'true'], d.draws)['point'])
