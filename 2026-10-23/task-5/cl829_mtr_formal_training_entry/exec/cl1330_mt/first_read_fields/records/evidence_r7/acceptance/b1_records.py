"""Altered records of one seed: what check_records36 says."""
from common3 import *
import tempfile
W = [round(1000. + 7.3 * i, 1) for i in range(d.n)]                     # stands for one FDE per window
KN = sorted(X.KNOWN['F_profile'])
def variant(name, src, **edits):
    f = copy_seed(SEALED / src, 'b1_%d' % len(list(HERE.glob('b1_*'))))
    for arm, change in edits.items(): edit(f, arm, change)
    code, bad = K.verdict(f)
    print('%-9s %s  %s' % ('ACCEPTED' if code == 0 else 'refused', name, bad[:3]), f.name, flush=True)
def cols(x, a, b):
    for r in x['replicates']: r[a], r[b] = r[b], r[a]
def reps(x):
    flat = (W * 200)[:5000]; x['replicates'] = [flat[i:i + 5] for i in range(0, 5000, 5)]
variant('F_projection: replicate columns L and K exchanged', 's06', F_projection=doc(lambda x: cols(x, 0, 1)))
variant('F_projection: replicates hold one value per window', 's06', F_projection=doc(reps))
variant('F_projection: replicates of seed 07', 's06', F_projection=doc(lambda x: x.update(replicates=json.loads((SEALED / 's07/F_projection').read_bytes())['document']['replicates'])))
variant('F_projection: suppressed holds one value per window, intervals/<window>', 's06', F_projection=doc(lambda x: x['suppressed'].update({'intervals/' + w: v for w, v in zip(d.ids, W)})))
variant('F_projection of a refused seed: suppressed holds one value per window', 's07_refused', F_projection=doc(lambda x: x.update(suppressed={'point/' + w: v for w, v in zip(d.ids, W)})))
variant('F_profile: failure holds one value per window under known names', 's06', F_profile=doc(lambda x: x.update(failure=dict(zip(KN, W)))))
variant('F_profile: one more value in 25 cells, known name', 's06', F_profile=doc(lambda x: [c.update(windows=v) for c, v in zip(x['cells'].values(), W) if c['n'] > 4]))
variant('F_endpoint: failure holds 25 values as 5 lists of 5', 's06', F_endpoint=doc(lambda x: x.update(failure=[W[i:i + 5] for i in range(0, 25, 5)])))
variant('F_endpoint: replicate rows in another order', 's06', F_endpoint=doc(lambda x: x['replicates'].reverse()))
variant('F_product: W2 larger by 50 mm in every window', 's06', F_product=arrays(lambda v: v['W2'].__iadd__(50.)))
variant('F_product: W1 and W4 exchanged', 's06', F_product=arrays(lambda v: v.update(W1=v['W4'], W4=v['W1'])))
variant('F_product: W1..W4 moved by one window', 's06', F_product=arrays(lambda v: [v.update({k: np.roll(v[k], 1)}) for k in ('W1', 'W2', 'W3', 'W4')]))
variant('F_product: W1..W4, main, second of seed 07', 's06', F_product=arrays(lambda v: v.update({k: y for k, y in X.record((SEALED / 's07/F_product').read_bytes())[1].items() if k != 'errors'})))
variant('F_product: executed share absent', 's06', F_product=head(lambda h: h.update(executed={'absent': 'flag and action disagree'})))
variant('F_product: executed is null', 's06', F_product=head(lambda h: h.update(executed=None)))
variant('F_statistics: S|F0 and N6|F0 exchanged', 's06', F_statistics=arrays(lambda v: v.update({'S|F0': v['N6|F0'], 'N6|F0': v['S|F0']})))
variant('F_statistics: mean of E in the table moved by 100 mm', 's06', F_statistics=head(lambda h: h['table']['E'].update(mean=h['table']['E']['mean'] + 100)))
variant('C_product: columns N6 and S of locked exchanged', 's06', C_product=arrays(lambda v: v.update(locked=v['locked'][:, [0, 2, 1, 3, 4]])))
variant('C_product: locked and transfer of seed 07', 's06', C_product=arrays(lambda v: v.update(X.record((SEALED / 's07/C_product').read_bytes())[1])))
variant('C_product: all zero', 's06', C_product=arrays(lambda v: [x.fill(0) for x in v.values()]))
variant('F_statistics: gate says failed', 's06', F_statistics=head(lambda h: h['gate'].update({'pass': False})))
