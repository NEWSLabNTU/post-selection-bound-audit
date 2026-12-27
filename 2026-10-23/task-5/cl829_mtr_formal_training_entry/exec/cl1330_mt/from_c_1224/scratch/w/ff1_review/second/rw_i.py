from rw_common import *
out = R / 'i'; out.mkdir()
rest = {S7: stored('s07'), S8: stored('s08')}
print('--- both writes fail, then what the text tells the parent to do')
p, f, _ = stage(st, S6, out / 'both', refuse=['F_product', 'F_product_2'])
print('state', st.handed(p)['unrecorded'], sorted(p.receipts), sorted(x.name for x in (out / 'both').iterdir()))
f.refuse.clear()                                                       # the storage is mended
for arm in ('F_product', 'F_product_2', 'F_product_3'):
    st.keep(p, f, arm, lambda: st.product_record(p, d.draws))
    try: back(p, out / 'both'); got = 'restored'
    except Exception as e: got = 'refused ' + type(e).__name__
    print('keep() again as', arm, '| receipts', [k for k in p.receipts if 'product' in k], '| unrecorded', p.unrecorded, '| restore', got)
p.receipts.pop('F_product_3', None)
g = d.Folder(out / 'fresh')                                            # a fresh private folder
st.keep(p, g, 'F_product', lambda: st.product_record(p, d.draws))
q = st.restore(json.loads(json.dumps(st.handed(p))), lambda arm: ((out / 'fresh') if arm == 'F_product' else (out / 'both')).joinpath(arm).read_bytes(), d.index)
rc, root, r, pr = finish(st, sink, {S6: q, **rest}, out / 'agg_fresh')
print('keep() again in a fresh folder | rc', rc[0], {k: (root / N[k]).read_bytes() == (W / 'refA/aggregate' / N[k]).read_bytes() for k in ('primary', 'supplement', 'certificate')}, 'state still lists', st.handed(p)['unrecorded'])
print('--- item 12a with three usable windows, both routes')
p, f, _ = stage(st, S6, out / 'live')
f0 = p.product.placebo[0]; x = f0['swap', 'donor'].copy(); x[3:] = np.nan; f0['swap', 'donor'] = x
small = d.Folder(out / 'small'); q = copy.copy(p); q.receipts = {k: v for k, v in p.receipts.items() if k != 'F_product'}; q.unrecorded = {}
st.keep(q, small, 'F_product', lambda: st.product_record(q, d.draws))
z = st.restore(json.loads(json.dumps(st.handed(q))), lambda arm: (out / ('small' if arm == 'F_product' else 'live') / arm).read_bytes(), d.index)
files = {}
for name, part in (('in memory', q), ('restored', z)):
    rc, root, r, pr = finish(st, sink, {S6: part, **rest}, out / ('agg small ' + name))
    files[name] = (root / N['statistics']).read_bytes()
    c = J(root / N['statistics'])['beside_the_tables']['item_12a']['swap|donor']
    print(name, '| rc', rc[0], '| 06', c['per'][str(S6)], '| mean', c['mean_of_ratios'], '| check', check_statistics31.verdict(root / N['statistics'])[:2])
true = st.joint.placebo(x, f0['swap', 'true'], d.draws)['point']
print('statistics files of the two routes equal', files['in memory'] == files['restored'], '| the withheld ratio as text in either file', [repr(true).encode() in v for v in files.values()])
print('--- a result without certificate_failed')
parts = {S6: stored('s06'), **rest}
r = st.combined(parts, d.ids, d.draws, d.index); pr = st.paired(r, parts, d.draws); del r.certificate_failed
o = base.Origin(out / 'noflag'); t = iter(range(9))
rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(t), offered=d.SEEDS, paired=pr)
b = J(o.root / N['statistics'])['beside_the_tables']
print('rc', rc[0], 'beside', sorted(b), 'certificate_failed', b.get('certificate_failed'), 'check', check_statistics31.verdict(o.root / N['statistics'])[0])
print('--- three seeds truly refused')
parts = {}
for s in d.SEEDS:
    p, f, _ = stage(st, s, out / ('no%d' % s), good=False); parts[s] = back(p, out / ('no%d' % s))
rc, root, r, pr = finish(st, sink, parts, out / 'agg none')
print('rc', rc[:2], sorted(v.name for v in root.iterdir()), 'check', check_statistics31.verdict(root / N['statistics'])[:2])
print('--- C_product content', json.loads((W / 's06/C_product').read_bytes().split(b'\n', 1)[0])['arrays'])
