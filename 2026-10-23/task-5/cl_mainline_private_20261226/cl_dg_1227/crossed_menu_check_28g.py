"""菜单 = 换出 x 换入。造数：候选好坏的分布两档完全相同，只改窗外对象数。看固定抽 m 条是否真的不受对象数影响。另核毫米差。"""
import json
import numpy as np
D = 'cl_mainline_coord_resume_20261226/takeover/private_print28g_01/delivery/'
ch = json.load(open(D + 'additional.json'))['table2_children']; M = ['AutoBot', 'NDPNet', 'Wayformer']; K = ['rm1', 'rm3', 'rm7', 'rm15', 'H']
F = lambda b, m, k, u: ch[b]['models'][m][k][u]; Lo, Hi = '32-44', '65+'
for m in M:
    r = F(Hi, m, 'E', 'mm')['point'] / F(Lo, m, 'E', 'mm')['point']
    for k in K:
        l, h, w, q = F(Lo, m, k, 'mm'), F(Hi, m, k, 'mm'), F(Lo, m, k, 'fraction_E'), F(Hi, m, k, 'fraction_E')
        s = np.hypot(h['A95'][1] - h['A95'][0], l['A95'][1] - l['A95'][0]) / 3.92; d = h['point'] - l['point']
        print('MM %s %s %.2f [%.2f, %.2f] needed %.2f, share negative in at least 95pct of draws %s' % (m, k, d, d - 1.96 * s, d + 1.96 * s, l['point'] * (r - 1), q['A95'][1] < w['A95'][0]))
rng = np.random.default_rng(20261228); Nlo = np.arange(32, 45); Nhi = np.arange(65, 271); p = np.exp(-(Nhi - 65) / 27.); p /= p.sum()
t = lambda sh: rng.standard_t(5, sh) / np.sqrt(5 / 3)
def sim(k, shares, hi, W=6000, rep=12):
    a, b, c = np.sqrt(shares); out = np.zeros(5)
    for _ in range(W):
        L = (rng.choice(Nhi, p=p) if hi else rng.choice(Nlo)) - k
        pos = np.maximum((a * t((k, 1)) + b * t((1, L)) + c * t((k, L))).ravel() - .05, 0); n = pos.size
        out[0] += pos.mean(); out[4] += pos.max()
        x = pos[np.argpartition(rng.random((rep, n)), 14, axis=1)[:, :15]]; x = np.take_along_axis(x, rng.random(x.shape).argsort(1), 1)
        for j, m in ((1, 3), (2, 7), (3, 15)): out[j] += x[:, :m].max(1).mean()
    return out / W
for sh in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (.45, .45, .1), (.3, .6, .1), (.6, .3, .1), (.33, .33, .34)]:
    for k in (14, 31):
        l, h = sim(k, sh, 0), sim(k, sh, 1); r = h / l
        print('SAME CANDIDATES out/in/cross %s slots %d: high/low m1 %.3f m3 %.3f m7 %.3f m15 %.3f full %.3f; retention %.1f to %.1f' % (sh, k, *r, 100 * l[3] / l[4], 100 * h[3] / h[4]))
for m in M: print('OBSERVED share high/low', m, *['%s %.3f' % (k, F(Hi, m, k, 'fraction_E')['point'] / F(Lo, m, k, 'fraction_E')['point']) for k in K])
