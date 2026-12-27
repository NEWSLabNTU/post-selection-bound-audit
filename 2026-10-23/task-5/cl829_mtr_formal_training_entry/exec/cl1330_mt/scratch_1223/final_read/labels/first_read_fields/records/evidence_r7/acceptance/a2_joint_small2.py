from common3 import *
for name, first in (('flat', 'g_flat'), ('six', 'g_six')):
    fs = [HERE / first, SEALED / 's07', SEALED / 's08']
    rc, note, root, r, p = joint(fs, 'j_' + name)
    c, b, h, st = judge(root, fs)
    q = J(root / N['projection'])
    print(name, 'writer', rc, '| check_extra36', c, len(b), b, '| status', q['status'], '| reason', q['site']['reason'], '| hidden triple in the member', q['seeds']['20261006']['point']['donor']['own']['delta'])
# one window alone carries W2_FDE at the real size: does the 20 % rule of endpoint() hold?
n = 5858; M = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (2000, n))
x = np.zeros(n); x[17] = 900.
r = np.array([np.bincount(row, minlength=n) @ x / n for row in M]); se = x.std(ddof=1) / n ** .5
print('one window carries all: |mean-point|/se %.3f, std/se %.3f' % (abs(r.mean() - x.mean()) / se, r.std() / se))
# a native ratio without a point, and one with few windows
f = copy_seed(SEALED / 's06', 'a2_ratio')
edit(f, 'F_product', head(lambda h: h['item_12a'].update({'native|donor': dict(n=25, used=3, empty=22)})))
print('item 12a, three windows used:', K.verdict(f))
f = copy_seed(SEALED / 's06', 'a2_ratio2')
edit(f, 'F_product', head(lambda h: h['item_12a'].update({'native|donor': dict(n=25, used=25, empty=0, point=None, band=None, undefined=0)})))
print('item 12a, no point although 25 used (zero denominator):', K.verdict(f))
f = copy_seed(SEALED / 's06', 'a2_inf')
edit(f, 'F_statistics', head(lambda h: [r['chosen'].update(tau={'nonfinite': 'inf'}) for v in h['choices'].values() for r in v if 'tau' in r['chosen']]))
print('every chosen threshold infinite:', K.verdict(f))
