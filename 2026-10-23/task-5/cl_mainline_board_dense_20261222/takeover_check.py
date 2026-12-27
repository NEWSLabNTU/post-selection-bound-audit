"""Independent recomputation for the DenseTNT update. Reads four approved aggregate files only. Prints, writes nothing.
usage: python -I -B takeover_check.py <T5 root>"""
import hashlib, json, math, re, statistics as st, sys
from pathlib import Path
T = Path(sys.argv[1])
def get(p, h):
    b = (T / p).read_bytes()
    assert hashlib.sha256(b).hexdigest() == h, p
    return b
D = json.loads(get('cl_mainline_operations_20261222/dense_board_ii_20261222/DENSE_WOMD_SCIENCE.json', '1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe'))
RD = json.loads(get('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'))
SU = get('cl_mainline_meeting_20261223/SUPPLEMENT.txt', '78b4d9aa3ead0f26318004b6dd3fcd74462ce12932d9b00190f928410c0c7edc').decode('utf-8-sig')
S = ['20261006', '20261007', '20261008']
def band(b, d=3): return '[%.*f, %.*f]' % (d, math.floor(b[0] * 10**d) / 10**d, d, math.ceil(b[1] * 10**d) / 10**d)
P = {}
for _, v in D['primary']['rows']:
    P.setdefault('joint' if v[4] != 'seed' else str(v[5][0]), {})[v[7]] = (v[8], v[9])
delta = next(v[6] for _, v in D['primary']['rows'] if v[4] != 'seed')
print('1 DenseTNT primary, mm. joint | A95 outward | seeds 06 07 08. delta %.3f' % delta)
for k in ('B', 'W3', 'B_minus_W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0'):
    print('  %-10s %8.3f %s | %s' % (k, P['joint'][k][0], band(P['joint'][k][1]), ' '.join('%.3f' % P[s][k][0] for s in S)))
A = D['groups']['arms']; R = D['groups']['ratios']; X = D['groups']['transfer']
WF = {}
for line in SU.splitlines():
    m = re.match(r'^WF (\S+) (-?\d+\.\d+) \[(-?[\d.]+), (-?[\d.]+)\]\s*$', line)
    if m: WF[m[1]] = (float(m[2]), [float(m[3]), float(m[4])])
name = {'S|F0': 'S(F0)', 'CG|F0': 'CG(F0)', 'C|F0': 'C(F0)', 'Sdonor|F0': 'S_donor', 'M1': 'M1', 'M2': 'M2', 'N6-1se': 'N6-1se', **{'N%d|F0' % i: 'N%d' % i for i in range(1, 7)}}
AB = {k: (RD['arms_pooled'][v + '-C-eval']['point'], RD['arms_pooled'][v + '-C-eval']['A95']) for k, v in name.items()}
DT = {s: {k: (A[s][k]['point'], A[s][k]['A95']) for k in name} for s in S + ['joint']}
direct = ['CG|F0', 'C|F0', 'M1', 'N6|F0', 'N6-1se', 'N5|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0']
print('2 arms minus C, mm. Wayformer | AutoBot | DenseTNT')
for k in ['S|F0'] + direct + ['Sdonor|F0', 'M2']:
    print('  %-9s' % k, ' | '.join('%8.3f %s' % (d[k][0], band(d[k][1])) for d in (WF, AB, DT['joint'])))
print('3 same-prior direct arms above S, of 10')
for n, d in (('Wayformer', WF), ('AutoBot', AB), *(('DenseTNT ' + s, DT[s]) for s in S + ['joint'])):
    s = d['S|F0'][0]; v = {k: d[k][0] for k in direct}; hi = max(v, key=v.get); lo = min(v, key=v.get)
    print('  %-18s %2d  S-best(%s) %.3f  S-lowest(%s) %.3f  CG-N2 %.3f' % (n, sum(x > s for x in v.values()), hi, s - v[hi], lo, s - v[lo], v['CG|F0'] - v['N2|F0']))
print('  DenseTNT N1 equals N2 exactly, by seed', [A[s]['N1|F0']['point'] == A[s]['N2|F0']['point'] for s in S])
H = {s: next(v['H'] for k, v in X['directions'].items() if k.endswith('>' + s)) for s in S}
print('4 scale. E = 100 delta, H = native single-swap hindsight, mm')
for n, d, dl, h in (('Wayformer', WF, 2.702, 44.172), ('AutoBot', AB, 3.789, 75.106), ('DenseTNT', DT['joint'], delta, st.mean(H.values()))):
    e = 100 * dl; g = lambda k: d[k][0]
    print('  %-10s E %.1f  H %.3f  H/E %.2f%%  C(F0)/E %.2f%%  W1/H %.1f%%  C(F0)/H %.1f%%  S_donor/S %.1f%%  S/C(F0) %.3f' % (n, e, h, 100*h/e, 100*g('C|F0')/e, 100*g('S|F0')/h, 100*g('C|F0')/h, 100*g('Sdonor|F0')/g('S|F0'), g('S|F0')/g('C|F0')))
print('5 DenseTNT, improvement over native by B + C(F0), minus H, mm')
for s in S: print('  ', s, '%.3f' % (P[s]['B'][0] + A[s]['C|F0']['point'] - H[s]), ' without B %.3f' % (A[s]['C|F0']['point'] - H[s]))
hi = R['joint']['H_over_E']['band'][1] * 100 * delta
print('   joint %.3f  without B %.3f  end-point subtraction: with B %.3f, without B %.3f (three or two marginal bands, E taken as fixed, not a paired band)' % (P['joint']['B'][0] + A['joint']['C|F0']['point'] - st.mean(H.values()), A['joint']['C|F0']['point'] - st.mean(H.values()), P['joint']['B'][1][0] + A['joint']['C|F0']['A95'][0] - hi, A['joint']['C|F0']['A95'][0] - hi))
print('   S - C(F0) end points %.3f %.3f' % (A['joint']['S|F0']['A95'][0] - A['joint']['C|F0']['A95'][1], A['joint']['S|F0']['A95'][1] - A['joint']['C|F0']['A95'][0]))
print('6 ratios DenseTNT')
for k in ('swap_donor', 'swap_sign', 'swap_rot', 'native_donor'): print('  ', k, '%.3f' % R['joint'][k]['point'], band(R['joint'][k]['band']), ['%.3f' % R[s][k]['point'] for s in S])
print('   T', {s: '%.3f %s' % (X['T'][s]['point'], band(X['T'][s]['A98'])) for s in S}, 'mean %.3f' % st.mean(v['point'] for v in X['T'].values()), 'six directions %.3f to %.3f' % (min(v['ratio'] for v in X['directions'].values()), max(v['ratio'] for v in X['directions'].values())))
print('   same winner / 3247', ['%.2f%%' % (100 * v['same'] / 3247) for v in D['groups']['diagnostics']['shared'].values()])
f = D['supplement']['fields']
print('7 gate split and overlap')
for r in D['supplement']['rows']:
    r = dict(zip(f, r)); m = 'joint' if r['member'] == 'mean' else r['member']; W4, W1, W2 = (P[m][k][0] for k in ('W4', 'W1', 'W2'))
    ax, ay = W1 + 2 * r['h_S_mm'], W4 + 2 * r['h_N_mm']; ov = (ax + ay - r['N6_abs_mm']) / 2; yp, yn = (ay + W4) / 2, (ay - W4) / 2; pi = r['S_acted'] / (r['windows'] - r['empty_double_fallback'])
    assert abs(W2 - r['D_A_mm'] - r['D_off_mm']) < 1e-9
    print('  %-8s D_A %.3f D_off %.3f gain diff %.3f loss diff %.3f acted %.2f%% gains in S-on %.2f%% losses in S-on %.2f%% overlap/|Y| %.1f%% best-of-three %.3f' % (m, r['D_A_mm'], r['D_off_mm'], r['net_improve_mm'], r['net_avoid_mm'], 100*pi, 100*(1 - r['u_off_mm']/yp), 100*(1 - r['v_off_mm']/yn), 100*ov/ay, yp + r['p_mm']))
print('8 earlier probabilities, sum of squared differences (uniform guess .667 for three classes, .5 for two)')
for n, p, k in (('W4 point', (.18, .50, .32), 2), ('W2 point', (.30, .58, .12), 0), ('B-W3', (.09, .51, .40), 1), ('swap donor ratio', (.13, .49, .38), 1), ('transfer T', (.29, .53, .18), 0), ('W2 upper < delta', (.57, .43), 0)):
    print('  %-18s given %.2f to what happened, score %.3f' % (n, p[k], sum((x - (i == k))**2 for i, x in enumerate(p))))
