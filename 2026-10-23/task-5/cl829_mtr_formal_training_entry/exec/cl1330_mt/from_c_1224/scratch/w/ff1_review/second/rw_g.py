"""Original staged.py + mtr_sink29_r2 against staged_r3 + state through JSON + restore + mtr_sink31, my own inputs."""
from rw_common import *
which = sys.argv[1]
out = R / ('g_' + which); out.mkdir()
cfg = {'one': {S6: dict(cfault=10), S7: {}, S8: {}},                                   # my earlier C fault
       'two': {S6: dict(large=9, short=True), S7: dict(large=5), S8: dict(large=6, good=False)}}[which]
a, b, live = {}, {}, {}
for s, kw in cfg.items():
    a[s], _, ra = stage(old, s, out / ('old%d' % s), **kw)
    refuse = {'one': {S7: ['F_product']}, 'two': {S6: ['F_product'], S7: ['C_product']}}[which].get(s, ())
    p, f, rb = stage(st, s, out / ('new%d' % s), refuse=refuse, **kw)
    live[s] = p; b[s] = back(p, out / ('new%d' % s))
    j = {k: (out / ('old%d' % s) / k).read_bytes() == (out / ('new%d' % s) / k).read_bytes() for k in 'FC' if (out / ('old%d' % s) / k).exists()}
    print(s, 'gate', p.product.gate['pass'], 'journals equal', j, 'stream counts equal', ra == rb, rb, 'C failure', a[s].failure, p.failure, 'unrecorded', p.unrecorded, 'read as', [k for k in p.receipts])
r0, root0, x0, p0 = finish(old, oldsink, a, out / 'agg_old')
for name, parts in (('restored', b), ('in memory', live)):
    r1, root1, x1, p1 = finish(st, sink, parts, out / ('agg_' + name))
    print(which, name, 'rc', r0[:2] == r1[:2], r1[0], '| same bytes', {k: (root0 / N[k]).read_bytes() == (root1 / N[k]).read_bytes() for k in ('primary', 'supplement', 'certificate')})
    g = J(root1 / N['statistics'])
    print('   tables against the raw original output', {s: table_same(x0.gates[s], g['gates'][str(s)]) for s in d.SEEDS},
          '| 12a', all(same(v['per'][s], g['beside_the_tables']['item_12a']['|'.join(k)]['per'][str(s)]) for k, v in x0.internal['ratio'].items() for s in v['per'])
          and all(same(v['mean_of_ratios'], g['beside_the_tables']['item_12a']['|'.join(k)]['mean_of_ratios']) for k, v in x0.internal['ratio'].items()),
          '| native', same(x0.internal['native27'], g['beside_the_tables']['native_top1']),
          '| C status', {k: v.get('error', v['state']) for k, v in J(root1 / N['certificate'])['seeds'].items()},
          '| original', {k: v.get('error', v['state']) for k, v in J(root0 / N['certificate'])['seeds'].items()},
          '| pairs', sorted(map(str, p1)), '| check', check_statistics31.verdict(root1 / N['statistics'])[:2])
