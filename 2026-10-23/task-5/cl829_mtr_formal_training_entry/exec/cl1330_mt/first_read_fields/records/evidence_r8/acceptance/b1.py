"""b1_records.py of the last acceptance reviewer, adapted to check_records38 and the seeds of ff8; then c1's damaged F beside a missing C."""
from common import *
import made35 as d
W = [round(1000. + 7.3 * i, 1) for i in range(d.n)]
def cols(x, a, b):
    for r in x['replicates']: r[a], r[b] = r[b], r[a]
def reps(x):
    flat = (W * 200)[:5000]; x['replicates'] = [flat[i:i + 5] for i in range(0, 5000, 5)]
KN = ['mean_m', 'median_m', 'n', 'seed', 'unit', 'windows', 'cells', 'status', 'A95', 'arm', 'cells', 'undefined']
o7 = lambda arm: K.record((S / 's07' / arm).read_bytes())[1]
case('F_projection: replicate columns L and K exchanged', 's06', F_projection=doc(lambda x: cols(x, 0, 1)))
case('F_projection: replicates hold one value per window', 's06', F_projection=doc(reps))
case('F_projection: replicates of seed 07', 's06', F_projection=doc(lambda x: x.update(replicates=json.loads((S / 's07/F_projection').read_bytes())['document']['replicates'])))
case('F_projection: suppressed intervals/<window>', 's06', F_projection=doc(lambda x: x['suppressed'].update({'intervals/' + w: v for w, v in zip(d.ids, W)})))
case('F_projection of a refused seed: suppressed per window', 's07_refused', F_projection=doc(lambda x: x.update(suppressed={'point/' + w: v for w, v in zip(d.ids, W)})))
case('F_profile: failure holds values under known names', 's06', F_profile=doc(lambda x: x.update(failure=dict(zip(KN, W)))))
case('F_profile: one more value in 25 cells, known name', 's06', F_profile=doc(lambda x: [c.update(windows=v) for c, v in zip(x['cells'].values(), W) if c['n'] > 4]))
case('F_endpoint: failure holds 25 values as 5 lists of 5', 's06', F_endpoint=doc(lambda x: x.update(failure=[W[i:i + 5] for i in range(0, 25, 5)])))
case('F_endpoint: replicate rows in another order', 's06', F_endpoint=doc(lambda x: x['replicates'].reverse()))
case('F_product: W2 larger by 50 mm', 's06', F_product=arrays(lambda v: v['W2'].__iadd__(50.)))
case('F_product: W1 and W4 exchanged', 's06', F_product=arrays(lambda v: v.update(W1=v['W4'], W4=v['W1'])))
case('F_product: W1..W4, main, second of seed 07', 's06', F_product=arrays(lambda v: v.update({k: y for k, y in o7('F_product').items() if k != 'errors'})))
case('F_product: executed share absent, words', 's06', F_product=head(lambda h: h.update(executed={'absent': 'flag and action disagree'})))
case('F_product: executed is null', 's06', F_product=head(lambda h: h.update(executed=None)))
case('F_statistics: S|F0 and N6|F0 exchanged', 's06', F_statistics=arrays(lambda v: v.update({'S|F0': v['N6|F0'], 'N6|F0': v['S|F0']})))
case('F_statistics: E moved by 100 mm', 's06', F_statistics=head(lambda h: h['table']['E'].update(mean=h['table']['E']['mean'] + 100)))
case('C_product: N6 and S of locked exchanged', 's06', C_product=arrays(lambda v: v.update(locked=v['locked'][:, [0, 2, 1, 3, 4]])))
case('C_product: values of seed 07', 's06', C_product=arrays(lambda v: v.update(o7('C_product'))))
case('C_product: all zero', 's06', C_product=arrays(lambda v: [x.fill(0) for x in v.values()]))
case('F_statistics: gate says failed', 's06', F_statistics=head(lambda h: h['gate'].update({'pass': False})))
print('--- C stream broken, F damaged one record at a time')
for arm, ch in (('F_statistics', head(lambda h: h.update(table=None))), ('F_product', arrays(lambda v: v['errors'].__iadd__(1000.))), ('F_endpoint', doc(lambda x: x.update(cells={}, unit='km'))),
                ('F_profile', doc(lambda x: x.update(cells={}))), ('F_projection', doc(lambda x: x['point'].update(primary=None))), ('F', lambda b: b[:-8])):
    case('C broken + ' + arm, 's06_C_breaks', **{arm: ch})
    case('no C + ' + arm, 's06_no_C', **{arm: ch})
for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'):
    case('no C, %s not there' % arm, 's06_no_C', **{arm: None})
