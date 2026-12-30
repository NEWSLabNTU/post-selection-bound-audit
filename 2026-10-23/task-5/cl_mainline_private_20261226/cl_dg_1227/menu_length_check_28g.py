"""28G 三格四表：菜单长度的机械成分。只读三份已印汇总中的两份，不抽样，不开逐窗。"""
import json, sys
import numpy as np
D = 'cl_mainline_coord_resume_20261226/takeover/private_print28g_01/delivery/'
a = json.load(open(D + 'additional.json')); M = ['AutoBot', 'NDPNet', 'Wayformer']; B = ['32-44', '45-64', '65+']
K = ['rm1', 'rm3', 'rm7', 'rm15', 'H']; ch = a['table2_children']; n = [ch[b]['n'] for b in B]
f = lambda b, m, k: ch[b]['models'][m][k]['fraction_E']
def ib(h, l):   # 两档带当作近似独立
    d = h['point'] - l['point']; s = np.hypot(h['A95'][1] - h['A95'][0], l['A95'][1] - l['A95'][0]) / 3.92
    return '%.2f [%.2f, %.2f]' % tuple(100 * x for x in (d, d - 1.96 * s, d + 1.96 * s))
def g(b, l, k):
    p = ch[b]['pairs'][l + '-AutoBot']
    return (p['equal_budget']['delta'] if k == 'eq' else p['delta'][k])['fraction_E']
for m in M:
    for k in K: print('HIGH-LOW share pp', m, k, ib(f('65+', m, k), f('32-44', m, k)))
for l in M[1:]:
    for k in K + ['eq']: print('GAP WIDENING pp', l, '-AutoBot', k, ib(g('65+', l, k), g('32-44', l, k)))
    w = [g('65+', l, k)['point'] - g('32-44', l, k)['point'] for k in ('H', 'eq', 'rm15')]
    print('SHRINK pct', l, 'per-window equal length %.1f' % (100 * (1 - w[1] / w[0])), 'fixed 15 in both bands %.1f' % (100 * (1 - w[2] / w[0])))
    A = 100 * (f('32-44', 'AutoBot', 'H')['point'] - ch['32-44']['pairs'][l + '-AutoBot']['equal_budget']['right']['fraction_E']['point'])
    C = 100 * (f('65+', l, 'H')['point'] - ch['65+']['pairs'][l + '-AutoBot']['equal_budget']['left']['fraction_E']['point'])
    print('IDENTITY', l, 'AutoBot loss low %.2f + other loss high %.2f = %.2f = full minus equal %.2f' % (A, C, A + C, 100 * (w[0] - w[1])))
meanN = 31 + 922.8 / 31        # B2 表 B：两格可替换窗平均替换数 922.8 = 31 x (N-31)
print('MENU = slots x (objects - slots); mean objects %.1f' % meanN)
def laws(shape):
    lo, mi, hi = np.arange(32, 45), np.arange(45, 65), np.arange(65, 271)
    wt = lambda x: dict(flat=np.ones(len(x)), left=np.linspace(2, .2, len(x)), right=np.linspace(.2, 2, len(x)))[shape]
    pl, pm = wt(lo) / wt(lo).sum(), wt(mi) / wt(mi).sum()
    t = (sum(n) * meanN - n[0] * (lo @ pl) - n[1] * (mi @ pm)) / n[2]; u, v = 1e-4, 1.
    for _ in range(200):
        c = (u + v) / 2; p = np.exp(-c * (hi - 65)); p /= p.sum(); u, v = (c, v) if hi @ p > t else (u, c)
    return (lo, pl), (mi, pm), (hi, p)
def fit(y, x, q, s):
    best = None
    for c in np.geomspace(.3, 3000, 90):
        for b in np.geomspace(.01, 6, 90):
            h = lambda z: 1 - (1 + z / c) ** -b
            v = np.array([h(z) for z in (1, 3, 7, 15)] + [q @ h(s * (x - s))]); A = (v / y).sum() / ((v / y) ** 2).sum(); e = A * v / y - 1
            if best is None or e @ e < best[0]: best = (e @ e, A, c, b, abs(e).max())
    return best
for shape in ('flat', 'left', 'right'):
    L = laws(shape)
    for m in M:
        s = 14 if m == 'AutoBot' else 31; y = np.array([100 * f('32-44', m, k)['point'] for k in K])
        e, A, c, b, mx = fit(y, *L[0], s); R = lambda z: A * (1 - (1 + z / c) ** -b)
        p = [q @ R(s * (x - s)) for x, q in L]
        print('LENGTH ONLY', shape, m, 'rise predicted %.2f observed %.2f, fit max rel err %.3f' % (p[2] - p[0], 100 * (f('65+', m, 'H')['point'] - f('32-44', m, 'H')['point']), mx))
