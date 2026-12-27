"""Cross-model reading of the third model. Read-only on three received summaries. No server, label or per-window file."""
import hashlib, json, re, sys
T = sys.argv[1] if len(sys.argv) > 1 else './'
SRC = {
 'dense': ('cl_mainline_operations_20261222/dense_board_ii_20261222/DENSE_WOMD_SCIENCE.json', '1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe'),
 'ab': ('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'),
 'wf': ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', None),
 'sup': ('cl_mainline_meeting_20261223/SUPPLEMENT.txt', None)}
raw, out = {}, []
def P(*a):
    s = ' '.join(str(x) for x in a); out.append(s); print(s)
P('```text'); P('# 0 inputs')
for k, (p, h) in SRC.items():
    raw[k] = open(T + p, 'rb').read(); d = hashlib.sha256(raw[k]).hexdigest(); P(k, d, p)
    assert h is None or d == h, k
D, A = json.loads(raw['dense']), json.loads(raw['ab'])
txt, sup = raw['wf'].decode('utf8'), raw['sup'].decode('utf8')
W = json.loads(txt[txt.index('{"W2_side_mm"'):].split('\nssh_exit')[0].strip())
S3 = [20261006, 20261007, 20261008]
avg = lambda v: sum(v) / len(v)
def dt(row, key):
    for r in D['primary']['rows']:
        q = r[1]
        if q[7] == row and ((key == 'joint' and q[4] != 'seed') or (q[4] == 'seed' and q[5] == [key])): return q[8], q[9]
def wf(row, seeds):
    for r in W['core']:
        if r[4] == row and r[3] == seeds: return r[5], [r[6], r[7]]
ab = {k: (A['endpoints'][k]['point'], A['endpoints'][k]['A95']) for k in ('W1', 'W2', 'W4')}
P('# 1 difference between models. Lower end = lower minus upper, upper end = upper minus lower of the two 95% bands (both cover with probability >= 90%)')
for w in ('W2', 'W4', 'W1'):
    d, f = dt(w, 'joint'), wf(w, S3)
    for n, a, b in (('Wayformer-DenseTNT', f, d), ('AutoBot-DenseTNT', ab[w], d), ('Wayformer-AutoBot', f, ab[w])):
        P(w, n, '%.3f [%.3f, %.3f]' % (a[0] - b[0], a[1][0] - b[1][1], a[1][1] - b[1][0]))
P('# 2 headroom H against realised gain W1')
HW = {20261000 + int(m[2]): float(m[3]) for m in re.finditer(r'T3 0(\d) 0(\d) dst H, transfer, 95, 98\.75, ratio ([\d.]+)', sup)}
HD = {int(k[-8:]): v['H'] for k, v in D['groups']['transfer']['directions'].items()}
ED = {s: HD[s] / D['groups']['ratios'][str(s)]['H_over_E']['value'] for s in S3}
for s in S3:
    P(s, 'H WF %.3f DT %.3f | W1 WF %.3f [%.3f, %.3f] DT %.3f [%.3f, %.3f] | E DT %.3f' % (HW[s], HD[s], wf('W1', [s])[0], *wf('W1', [s])[1], dt('W1', s)[0], *dt('W1', s)[1], ED[s]))
hw, hd, ew, ed = avg([HW[s] for s in S3]), avg([HD[s] for s in S3]), W['threshold'][1] * 100, avg([ED[s] for s in S3])
ws = lambda n: float(re.search(r'^WF %s ([\d.]+)' % re.escape(n), sup, re.M)[1])
da = lambda n, s='joint': D['groups']['arms'][str(s)][n]['point']
aa = lambda n: A['arms_pooled'][n + '-C-eval']['point']
fw, fd = wf('W1', S3)[0], dt('W1', 'joint')[0]
P('mean H  WF %.3f DT %.3f | E  WF %.3f DT %.3f | H/E  WF %.4f DT %.4f' % (hw, hd, ew, ed, hw / ew, hd / ed))
P('W1      WF %.3f DT %.3f | W1/E  WF %.5f DT %.5f | W1/H  WF %.4f DT %.4f | W1 ratio WF/DT %.3f' % (fw, fd, fw / ew, fd / ed, fw / hw, fd / hd, fw / fd))
ow, oa, od = ws('S|F0') - ws('Sdonor|F0'), aa('S(F0)') - aa('S_donor'), da('S|F0') - da('Sdonor|F0')
P('S minus Sdonor  WF %.3f AB %.3f DT %.3f | over E  WF %.5f DT %.5f | Sdonor/S  WF %.3f AB %.3f DT %.3f' % (ow, oa, od, ow / ew, od / ed, ws('Sdonor|F0') / ws('S|F0'), aa('S_donor') / aa('S(F0)'), da('Sdonor|F0') / da('S|F0')))
P('# 3 share of headroom left after the error is replaced, mean of three seed ratios')
for a in ('swap', 'native'):
    for b in ('donor', 'sign', 'rot'):
        g = re.search(r'mean of ratios AB / WF %s %s ([\d.]+) ([\d.]+)' % (a, b), sup); j = D['groups']['ratios']['joint'][a + '_' + b]
        P(a, b, 'WF %.3f AB %.3f DT %.3f [%.3f, %.3f]' % (float(g[2]), float(g[1]), j['point'], *j['band']))
P('# 4 where S minus the best direct correction and S minus N6 come from (points)')
rows = {'WF': (ws('S|F0'), ws('N2|F0'), ws('CG|F0'), ws('N6|F0')), 'AB': (aa('S(F0)'), aa('N2'), aa('CG(F0)'), aa('N6')), 'DT': (da('S|F0'), da('N2|F0'), da('CG|F0'), da('N6|F0'))}
for k, (s, n2, cg, n6) in rows.items():
    P(k, 'S-CG %.3f = (S-N2) %.3f + (N2-CG) %.3f | S-N6 %.3f = (S-N2) %.3f + (N2-N6) %.3f' % (s - cg, s - n2, n2 - cg, s - n6, s - n2, n2 - n6))
P('DT seeds S-N2', ' '.join('%.3f' % (da('S|F0', s) - da('N2|F0', s)) for s in S3), '| kappa', ' '.join('%.4f' % (da('C|F0', s) / ED[s]) for s in S3), '| W2', ' '.join('%.3f [%.3f, %.3f]' % (dt('W2', s)[0], *dt('W2', s)[1]) for s in S3))
P('# 5 DenseTNT, gain on the target seed of the winner carried from the source seed')
dg, tr = D['groups']['diagnostics']['directions'], D['groups']['transfer']['directions']
for k, v in dg.items(): P(k, 'out %.3f in %.3f pair %.3f | whole %.3f' % (v['out'], v['in'], v['interaction'], tr[k]['mean']['value']))
m = [avg([v[c] for v in dg.values()]) for c in ('out', 'in', 'interaction')]; wh = avg([v['mean']['value'] for v in tr.values()])
P('mean out %.3f in %.3f pair %.3f | whole %.3f | not exported (menu mean and single-entrant column) %.3f' % (*m, wh, wh - sum(m)))
P('# 6 native error minus constant velocity, Wayformer', ' '.join('%.2f' % v['point'] for v in W['gates'].values()), '| implied constant-velocity error', ' '.join('%.1f' % (ew - v['point']) for v in W['gates'].values()))
P('# 7 W4 over W1  WF %.3f AB %.3f DT %.3f' % (wf('W4', S3)[0] / fw, ab['W4'][0] / ab['W1'][0], dt('W4', 'joint')[0] / fd))
P('# 8 empty menus WF', [x[1][0] for x in W['support']], 'windows', [v['n'] for v in W['gates'].values()], '| DenseTNT', [r[-3] for r in D['supplement']['rows']])
P('```')
if len(sys.argv) > 2: open(sys.argv[2], 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
