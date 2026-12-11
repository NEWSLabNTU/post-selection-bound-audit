"""Step 0.7: synthetic tests of every Appendix-B function used later. Any failure -> STOP."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from fractions import Fraction

R = []
def t(name, ok, detail=''):
    R.append(dict(test=name, passed=bool(ok), detail=str(detail)))

def segS(P0, P1):
    P0 = np.asarray(P0, float); P1 = np.asarray(P1, float); v = P1 - P0
    return dict(P0=P0[None], v=v[None], l2=(v * v).sum()[None], alpha=np.arctan2(v[1], v[0])[None], line=np.array([0]), seg=np.array([0]), n=1)

# 1. point-segment distance: projection inside, beyond P0, beyond P1
S = segS([0, 0], [10, 0])
t('pt_seg inside', np.isclose(pt_seg_dist(np.array([4.0, 3.0]), S)[0], 3.0), pt_seg_dist(np.array([4.0, 3.0]), S))
t('pt_seg before P0', np.isclose(pt_seg_dist(np.array([-3.0, 4.0]), S)[0], 5.0), pt_seg_dist(np.array([-3.0, 4.0]), S))
t('pt_seg after P1', np.isclose(pt_seg_dist(np.array([13.0, -4.0]), S)[0], 5.0), pt_seg_dist(np.array([13.0, -4.0]), S))
# seg_table channel convention & short segment drop
m = np.zeros((1, 20, 32), np.float32)
for i in range(20):
    m[0, i, -1], m[0, i, -2] = 0.0, float(i)        # P0 = (x=-1, y=-2)
    m[0, i, -3], m[0, i, -4] = 0.0, float(i + 1)    # P1 = (x=-3, y=-4)
m[0, 5, -4] = m[0, 5, -2] + 5e-4                    # 0.5 mm segment -> dropped
St = seg_table(m)
t('seg_table drops <1e-3 m and keeps order', St['n'] == 19 and list(St['seg'][:6]) == [0, 1, 2, 3, 4, 6], St['seg'][:7])
t('seg_table +Y segment alpha=pi/2', np.allclose(St['alpha'], np.pi / 2), St['alpha'][:3])
# 2. undirected angle 0, 90, 180 and around +-pi
t('angle 0', np.isclose(undirected_angle_deg(np.pi / 2, np.pi / 2), 0.0))
t('angle 90', np.isclose(undirected_angle_deg(0.0, np.pi / 2), 90.0))
t('angle 180 -> 0', np.isclose(undirected_angle_deg(-np.pi / 2, np.pi / 2), 0.0, atol=1e-6))
t('angle near +-pi', np.isclose(undirected_angle_deg(np.pi - 1e-9, -np.pi + 1e-9), 0.0, atol=1e-4)
  and np.isclose(undirected_angle_deg(np.pi - 0.1, -np.pi + 0.1), np.degrees(0.2)), undirected_angle_deg(np.pi - 0.1, -np.pi + 0.1))
t('angle in [0,90]', np.all((undirected_angle_deg(np.linspace(-7, 7, 1001), 0.3) >= 0) & (undirected_angle_deg(np.linspace(-7, 7, 1001), 0.3) <= 90 + 1e-12)))
# 3. wrap and circular difference
t('wrap(pi)=pi', wrap(np.pi) == np.pi)
t('wrap(-pi)=pi', wrap(-np.pi) == np.pi)
t('wrap(3pi)=pi', np.isclose(wrap(3 * np.pi), np.pi))
t('wrap(0)=0', wrap(0.0) == 0.0)
xs = np.linspace(-20, 20, 4001); w = wrap(xs)
t('wrap range (-pi,pi]', np.all((w > -np.pi) & (w <= np.pi)) and np.allclose(np.cos(w), np.cos(xs)) and np.allclose(np.sin(w), np.sin(xs)))
t('cd across pi', np.isclose(cd(np.pi - 0.1, -np.pi + 0.1), 0.2) and np.isclose(cd(0.1, -0.1), 0.2) and np.isclose(cd(0, np.pi), np.pi))
# 4. Delta h cos/sin identical on both sides of +-pi
a = wrap(np.array([np.pi, -np.pi, np.pi + 1e-12, -np.pi - 1e-12]))
t('dh cos/sin equal on +-pi sides', np.allclose(np.cos(a), -1) and np.allclose(np.sin(a), 0, atol=1e-11), a)
rows = np.zeros((2, 20, 9), np.float32); rows[0, 0, 2] = -3.1; rows[0, 19, 2] = 3.1; rows[1, 0, 2] = 3.1; rows[1, 19, 2] = -3.1
f = features(rows, np.array([1, 1], np.float32))
t('dh across pi', np.isclose(f['dh'][0], wrap(np.float64(np.float32(3.1)) - np.float64(np.float32(-3.1)))) and abs(f['dh'][0]) < 0.1 and abs(f['dh'][1]) < 0.1, f['dh'])
# 5. final-frame Euclidean distance
pi_ = np.zeros((20, 2)); pd_ = np.zeros((20, 2)); pi_[19] = [3, 4]; pd_[19] = [0, 0]
E = np.sqrt(((pi_[19] - pd_[19]) ** 2).sum())
t('E final frame', np.isclose(E, 5.0), E)
# 6. time differences, incl. whole history shifted by 50 ms with identical column 8
g = (0.1 * np.arange(20)).astype(np.float32); a0 = (-2.0 + 0.1 * np.arange(20)).astype(np.float32)
gd, ad = time_diffs(g, a0, g, (a0 + np.float32(0.05)).astype(np.float32))
t('grid equal, anchor shifted 50ms -> excluded', gd == 0.0 and ad > 0.005 and np.isclose(ad, 0.05, atol=1e-6), (gd, ad))
gd2, ad2 = time_diffs(g, a0, (g + np.float32(0.004)).astype(np.float32), a0)
t('grid 4ms -> within', gd2 <= 0.005 and ad2 == 0, (gd2, ad2))
gd3, ad3 = time_diffs(g, a0, (g + np.float32(0.006)).astype(np.float32), a0)
t('grid 6ms -> excluded', gd3 > 0.005, gd3)
# 7. sigma unavailable: omitted from delta and from balance
sig = np.array([1, 1, 1, 1, np.nan, 1, 1, 1, 1], float); e = np.array([3, 4, 0, 0, 100, 0, 0, 0, 0], float)
t('delta omits unavailable sigma', np.isclose(delta(e, sig), 5.0), delta(e, sig))
z = np.array([[1.0] * 9, [3.0] * 9]); ok = {'vehicle': np.isfinite(sig), 'bicycle': np.ones(9, bool)}
bm = balance_means(z, np.array(['vehicle', 'bicycle'], object), np.ones(2), ok)
t('balance excludes pairs with unavailable sigma', bm[4] == 3.0 and bm[0] == 2.0, bm)
# 8. weighting: B.11(b) and window-equal; stratified means
pw = np.array(['w1', 'w1', 'w2', 'w3']); pr = np.array(['r1', 'r1', 'r1', 'r2'])
wb = window_weights(pw, pr)       # R=2; |W_r1|=2, |W_r2|=1; c'_w1=2, c'_w2=1, c'_w3=1
t('weights (b)', np.allclose(wb, [1 / 8, 1 / 8, 1 / 4, 1 / 2]) and np.isclose(wb.sum(), 1.0), wb)
we = window_equal_weights(pw)
t('weights window-equal', np.allclose(we, [1 / 6, 1 / 6, 1 / 3, 1 / 3]) and np.isclose(we.sum(), 1.0), we)
zz = np.zeros((4, 9)); zz[:, 0] = [1, 1, 4, 8]
okall = {'vehicle': np.ones(9, bool)}; ty = np.array(['vehicle'] * 4, object)
t('weighted mean (b)', np.isclose(balance_means(zz, ty, wb, okall)[0], 1 / 8 + 1 / 8 + 1 + 4))
t('equal mean (a)', np.isclose(balance_means(zz, ty, np.ones(4), okall)[0], 3.5))
t('stratum mean', np.isclose(balance_means(zz[:2], ty[:2], np.ones(2), okall)[0], 1.0))
# 9. SHA256 string ordering (hex lower-case, lexicographic)
keys = ['00ac88d0f2df5fd7__0|19', '00ac88d0f2df5fd7__0|20', '01762326fd065290__0|19']
hs = sorted(keys, key=lambda k: sha_text(k)); hx = [sha_text(k) for k in hs]
t('sha256 ordering', hx == sorted(hx) and all(len(h) == 64 and h == h.lower() for h in hx), list(zip(hs, [h[:12] for h in hx])))
t('sha256 known value', sha_text('abc') == 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
# 10. selection order of l, s, u
P = {(l, s, u): False for l in [2, 3, 4] for s in ['2/3', '3/5', '1/2'] for u in [1, 2, 3]}
t('select none', choose_setting(P) is None)
P2 = dict(P); P2[(3, '1/2', 1)] = True; P2[(3, '3/5', 3)] = True; P2[(3, '3/5', 2)] = True; P2[(4, '2/3', 1)] = True
t('select smallest l, largest s, smallest u', choose_setting(P2) == (3, '3/5', 2), choose_setting(P2))
P3 = dict(P); P3[(2, '1/2', 3)] = True; P3[(3, '2/3', 1)] = True
t('l has priority over s', choose_setting(P3) == (2, '1/2', 3), choose_setting(P3))
# 11. n_T rounding with exact fractions
def nT(s, n):
    k = int(s * n + Fraction(1, 2)); return min(max(k, 1), n - 1)
t('n_T', [nT(Fraction(2, 3), 20), nT(Fraction(3, 5), 9), nT(Fraction(1, 2), 9), nT(Fraction(1, 2), 13), nT(Fraction(2, 3), 2)] == [13, 5, 5, 7, 1],
  [nT(Fraction(2, 3), 20), nT(Fraction(3, 5), 9), nT(Fraction(1, 2), 9), nT(Fraction(1, 2), 13), nT(Fraction(2, 3), 2)])
# 12. lane statistics: counted frames, 30 m cut, tie -> first segment, D_med
m2 = np.zeros((2, 20, 32), np.float32)
for L, x0 in [(0, 0.0), (1, 2.0)]:
    for i in range(20):
        m2[L, i, -1], m2[L, i, -2], m2[L, i, -3], m2[L, i, -4] = x0, float(i), x0, float(i + 1)
S2 = seg_table(m2)
xy = np.zeros((1, 20, 2)); xy[0, :, 0] = 1.0; xy[0, :, 1] = np.arange(20) + 0.5; th = np.full((1, 20), np.pi / 2)
xy[0, 0, 0] = 40.0                                         # frame 1 is > 30 m away -> not counted
ls = lane_stats(xy, th, S2)
t('lane stats', ls['n_counted'][0] == 19 and np.isclose(ls['D_max'][0], 1.0) and np.isclose(ls['Phi_max'][0], 0.0) and ls['line20'][0] == 0,
  {k: v.tolist() for k, v in ls.items()})
ls0 = lane_stats(xy, th, dict(n=0))
t('lane stats no segments -> NA', ls0['n_counted'][0] == 0 and np.isnan(ls0['D_max'][0]))
# 13. overlap thresholds
ego = np.zeros((20, 2)); s0 = np.zeros((1, 20, 2)); s0[0, :, 0] = 10.0; s0v = np.ones((1, 20), bool)
A = np.zeros((3, 20, 2)); A[:, :, 0] = 10.0; A[:, :, 1] = [[1.5]] * 1 + [[0.9]] * 1 + [[1.5]] * 1
f_, md = overlap(A, np.array([True, True, False]), ego, s0, s0v, np.array([True]))
t('overlap ped-ped 1.0 m, otherwise 2.0 m', list(f_) == [False, True, True] and np.allclose(md, [1.5, 0.9, 1.5]), (f_, md))
s0v2 = np.zeros((1, 20), bool)
f2, md2 = overlap(A, np.array([True, True, False]), ego, s0, s0v2, np.array([True]))
t('overlap ignores invalid S0 frames', not f2.any(), (f2, md2))
f3, _ = overlap(np.zeros((1, 20, 2)) + [1.0, 1.0], np.array([True]), ego, s0[:0], s0v[:0], np.array([], bool))
t('overlap with ego (2.0 m even for pedestrian)', f3[0])
# 14. native key
rows = np.ones((1, 20, 9), np.float32); rows[0, :, 0] = 3; rows[0, :, 1] = 4; rows[0, 5, :2] = 0
t('native key', native_key(rows)[0] == np.float32(25.0))
rows[0, :, :2] = 0
t('native key all-zero -> 1e8', native_key(rows)[0] == np.float32(1e8))
ok_all = all(r['passed'] for r in R)
WORK.mkdir(exist_ok=True)
write_json(WORK / 'function_tests.json', dict(all_passed=ok_all, tests=R))
for r in R:
    print('PASS' if r['passed'] else 'FAIL', r['test'], r['detail'][:200])
print('ALL_PASSED', ok_all)
sys.exit(0 if ok_all else 2)
