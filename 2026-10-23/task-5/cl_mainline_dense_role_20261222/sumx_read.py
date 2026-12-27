"""Reading of the DenseTNT summary export sumx-r1 beside the received F0-29 copy and the Wayformer summary.
Read-only on files already on the PC. No server, label, per-window or private file."""
import hashlib, json, re, sys
T = sys.argv[1]
SRC = {
 'sumx': ('cl1329_keyan11/dense_t1_sum/DenseTNT-CL1330-T1-a01-sumx-r1/sumx.json', '544b6fcdca9b795c55a4774957fe2a7fb38463d6dcbfefe7ab44a3579a2f7a67'),
 'dense': ('cl_mainline_operations_20261222/dense_board_ii_20261222/DENSE_WOMD_SCIENCE.json', '1754e1062ab38d88ee5ecc8231d4048ce2d3c958fe20106612a0157b9df1fabe'),
 'wf': ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964')}
raw, out = {}, []
def P(*a):
    s = ' '.join(str(x) for x in a); out.append(s); print(s)
P('```text'); P('# 0 inputs')
for k, (p, h) in SRC.items():
    raw[k] = open(T + p, 'rb').read(); d = hashlib.sha256(raw[k]).hexdigest(); P(k, d, p); assert d == h, k
G, D = json.loads(raw['sumx'])['groups'], json.loads(raw['dense'])
txt = raw['wf'].decode('utf8'); W = json.loads(txt[txt.index('{"W2_side_mm"'):].split('\nssh_exit')[0].strip())
S3 = ['20261006', '20261007', '20261008']; avg = lambda v: sum(v) / len(v)
w6, a29 = G['restricted_summary']['weight6'], D['groups']['arms']
def p29(s, k):
    for r in D['primary']['rows']:
        q = r[1]
        if ('joint' if q[4] != 'seed' else str(q[5][0])) == s and q[7] == k: return q[8], q[9]
def wf(row):
    for r in W['core']:
        if r[4] == row and len(r[3]) == 3: return r[5], [r[6], r[7]]
c = lambda x: '%.3f [%.3f, %.3f]' % (x['point'], *x['A95'])
P('# 1 registered sensitivity view F0-36-weight6 beside the main view F0-29')
for s in ['joint'] + S3:
    for k in ('W4', 'W2', 'W1'):
        a, b = w6[s][k], p29(s, k)
        P(s, k, '36:', c(a), a.get('state') or '', '| 29: %.3f [%.3f, %.3f]' % (b[0], *b[1]), '| 36 minus 29 %.3f' % (a['point'] - b[0]))
P('C_eval equal in both views (hex):', all(float(w6[s]['C_eval']['point']).hex() == float(p29(s, 'B')[0]).hex() for s in ['joint'] + S3))
DIRECT = ['CG|F0', 'C|F0', 'M1', 'N6-1se', 'N5|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0']
for s in ['joint'] + S3:
    sv = w6[s]['W1']['point']; d = {k: w6[s][k + ' minus C_eval']['point'] for k in DIRECT}; d['N6'] = w6[s]['W4']['point']
    P(s, 'direct corrections above S under F0-36: %d of %d' % (sum(v > sv for v in d.values()), len(d)), '| S %.3f min direct %.3f max direct %.3f' % (sv, min(d.values()), max(d.values())))
j = w6['joint']; n2, cg, s_, sd = (j[k + ' minus C_eval']['point'] for k in ('N2|F0', 'CG|F0')), None, None, None
n2, cg = j['N2|F0 minus C_eval']['point'], j['CG|F0 minus C_eval']['point']; s_ = j['W1']['point']; sd = j['Sdonor|F0 minus C_eval']['point']
P('F0-36 joint: S-CG %.3f = (S-N2) %.3f + (N2-CG) %.3f | Sdonor/S %.3f | S-Sdonor %.3f' % (s_ - cg, s_ - n2, n2 - cg, sd / s_, s_ - sd))
for k in DIRECT + ['Sdonor|F0', 'M2']:
    P('  %-10s 36: %s | 29: %s' % (k, c(j[k + ' minus C_eval']), c(a29['joint'][k])))
f2, f1 = wf('W2'), wf('W1')
P('Wayformer minus DenseTNT(F0-36), ends from the two 95%% bands: W2 %.3f [%.3f, %.3f] | W1 %.3f [%.3f, %.3f]' % (
  f2[0] - j['W2']['point'], f2[1][0] - j['W2']['A95'][1], f2[1][1] - j['W2']['A95'][0], f1[0] - j['W1']['point'], f1[1][0] - j['W1']['A95'][1], f1[1][1] - j['W1']['A95'][0]))
P('# 2 base quality')
st = G['summary']
for s in S3:
    e, m = st[s]['E'], st[s]['model_minus_CV']
    P(s, 'E %.3f | model minus CV mean %.3f median %.3f q25 %.3f q75 %.3f | implied CV error %.6f | E/CV %.4f' % (e['mean'], m['mean'], m['median'], m['q25'], m['q75'], e['mean'] - m['mean'], e['mean'] / (e['mean'] - m['mean'])))
ew = W['threshold'][1] * 100; gw = avg([v['point'] for v in W['gates'].values()]); mw = [r for r in W['native'] if r[0] == 'eligible_mean' and r[1] == 'S0'][0][4]
ed, hn, h = avg([st[s]['E']['mean'] for s in S3]), avg([st[s]['H_nat']['mean'] for s in S3]), avg([st[s]['H']['mean'] for s in S3])
P('Wayformer: mean E %.6f | mean (model minus CV) %.6f | implied CV error %.6f | E/CV %.4f' % (ew, gw, ew - gw, ew / (ew - gw)))
P('six-mode hindsight (E minus minADE6): DenseTNT %.3f = %.4f of E, %.2f times H | Wayformer %.3f = %.4f of E' % (hn, hn / ed, hn / h, ew - mw, (ew - mw) / ew), '| minADE6 DenseTNT %.3f Wayformer %.3f' % (ed - hn, mw))
P('# 3 how concentrated the hindsight swap headroom is, and deletion against swap')
for s in S3:
    x = st[s]; t = x['top_5pct_H_share']
    P(s, 'H mean %.3f median %.3f q75 %.3f | top %d windows hold %.4f [%.4f, %.4f] | Hdel %.3f = %.4f of H | Hcomb %.3f | Hdelall %.3f' % (
      x['H']['mean'], x['H']['median'], x['H']['q75'], t['top_scenarios'], t['value'], *t['ci95'], x['Hdel']['mean'], x['Hdel']['mean'] / x['H']['mean'], x['Hcomb']['mean'], x['Hdelall']['mean']))
P('# 4 raw gain of the chosen swap split into: order only (J0-JO), delete only (J0-JD), add after delete (JD-JR)')
ct = G['controls']
for who in ('hindsight', 'S'):
    for s in S3:
        k = ct[s]['K7'][who]; a = k['all']; tot, add = a['J0-JR'], a['JD-JR']
        P(who, s, 'selected %d | total %.3f | order %.3f | delete %.3f (%.3f) | add %.3f (%.3f) | check JO-JR-(JD-JR)+(JD-JO) %.1e' % (
          k['selected'], tot, a['J0-JO'], tot - add, (tot - add) / tot, add, add / tot, a['JO-JR'] - a['JD-JR'] + a['JD-JO']))
P('# 5 history-only selectors and controls, mean gain against the native prediction, all 5858 windows')
for k in ('R_swap', 'H_cv_zero', 'H_cv', 'G_direct', 'G_direct_forced', 'P_del', 'G_rank'):
    v = [ct[s]['first'][k] for s in S3]
    P('%-16s' % k, ' '.join('%.3f' % x['mean'] for x in v), '| mean %.3f | acted' % avg([x['mean'] for x in v]), ' '.join(str(x['acted']) for x in v))
P('S raw (K7 J0-JR)', ' '.join('%.3f' % ct[s]['K7']['S']['all']['J0-JR'] for s in S3), '| mean %.3f' % avg([ct[s]['K7']['S']['all']['J0-JR'] for s in S3]))
for k in ('boundary', 'order_mean', 'order_absolute_mean', 'order_max'):
    P('K2 %-20s' % k, ' '.join('%.3f (n=%d)' % (ct[s]['K2'][k]['mean'], ct[s]['K2'][k]['n']) for s in S3))
P('# 6 projection-sign site S6:', json.dumps(G['projection']))
P('gates', json.dumps(G['restricted_summary']['gates']), 'delta_mm', G['restricted_summary']['delta_mm'])
P('```')
if len(sys.argv) > 2: open(sys.argv[2], 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
