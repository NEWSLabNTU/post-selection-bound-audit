"""Exact relations that hold on every sealed good seed and would close the open cases; late records against the good ones."""
from common3 import *
import math
for f in ('s06', 's07', 's08', 'x06', 'x07', 'x08'):
    p = SEALED / f
    if not (p / 'F_product').exists(): print(f, 'none'); continue
    h, v = X.record((p / 'F_product').read_bytes()); g, w = X.record((p / 'F_statistics').read_bytes())
    _, c = X.record((p / 'C_product').read_bytes()); _, cr = K.journal((p / 'C').read_bytes(), [], 'C')
    q = json.loads((p / 'F_projection').read_bytes())['document']; r = np.array(q['replicates'], float)
    iv = all(np.quantile(r[:, j], [.025, .975], method='linear').tolist() == q['intervals'][k]['interval'] for j, k in enumerate(X.METRICS))
    print(f, 'W1,W4,W2 from F_statistics', [np.array_equal(v['W1'], w['S|F0'] - w['baseline']), np.array_equal(v['W4'], w['N6|F0'] - w['baseline']), np.array_equal(v['W2'], w['S|F0'] - w['N6|F0'])],
          '| main', np.array_equal(v['main'], np.column_stack((w['baseline'], v['W3'], v['W4'], w['N6|F0'], v['W2'], v['W1'], w['S|F0'], w['baseline'] - v['W3']))),
          '| locked = fixed of the C journal', np.array_equal(c['locked'], [a['fixed'] for a, _ in cr]),
          '| intervals = quantiles of the replicates', iv, '| E mean', abs(g['table']['E']['mean'] - math.fsum(v['errors']) / len(v['errors'])) < 1e-9)
good = SEALED / 's06'; same = {}
for f in sorted(SEALED.glob('s06_*')):
    if not (f / 'later').exists(): continue
    for x in sorted((f / 'later').iterdir()):
        arm = x.name.rstrip('0123456789').rstrip('_')
        same['%s/%s' % (f.name, x.name)] = x.read_bytes().replace(('"' + x.name + '"').encode(), ('"' + arm + '"').encode(), 1) == (good / arm).read_bytes()
print('late records:', len(same), 'different from the good run:', [k for k, v in same.items() if not v])
