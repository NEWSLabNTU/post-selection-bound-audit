# -*- coding: utf-8 -*-
"""Generate the result write-back entries (H10, H8) from the original result files.
Every number is read from the file by this script; point values are rounded to nearest (3 dp),
band ends are rounded OUTWARD (3 dp) and the containment is asserted. Nothing is typed by hand."""
import json, os, re
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN
T5 = os.path.expanduser('~/mnt/task-5'); HERE = os.path.dirname(os.path.abspath(__file__))
Q = Decimal('0.001')
def pt(s):
    d = Decimal(s).quantize(Q, rounding=ROUND_HALF_EVEN); return ('%s' % d).replace('-', '−')
def spt(s):
    d = Decimal(s).quantize(Q, rounding=ROUND_HALF_EVEN); return ('+%s' % d) if d >= 0 else ('%s' % d).replace('-', '−')
def band(lo, hi):
    a = Decimal(lo).quantize(Q, rounding=ROUND_FLOOR); b = Decimal(hi).quantize(Q, rounding=ROUND_CEILING)
    assert a <= Decimal(lo) and b >= Decimal(hi)
    return '[%s, %s]' % (('%s' % a).replace('-', '−'), ('%s' % b).replace('-', '−'))
def u(s): return s.replace('-', '−')
allow = []
def A(*toks):
    for t in toks:
        for x in re.findall(r'\d+\.\d+', t): allow.append(x); allow.append('-' + x)
# ---------- Wayformer WOMD first read ----------
wf_rel = 'cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt'
raw = open(os.path.join(T5, wf_rel), encoding='utf-8').read().split('\n')
assert raw[2].startswith('WF_SUMMARY_ONLY ')
js = raw[2][raw[2].index('{'):]
d = json.loads(js, parse_float=lambda s: s)
core = {}
for r in d['core']:
    key = 'pool' if len(r[3]) == 3 else str(r[3][0])
    core[(key, r[4])] = r[5:]
thr = d['threshold'][1]
for k in ('W4', 'W2', 'W1', 'W3', 'B', 'B_minus_W3'): assert core[('pool', k)][4] == thr
code = {'B': '乙', 'C': '丙', 'A': '甲', 'D': '丁'}
def P(k): return core[('pool', k)]
# identities (float)
f = float
assert abs(f(P('W1')[0]) - f(P('W4')[0]) - f(P('W2')[0])) < 1e-9
side = {('pool' if len(r[1]) == 3 else str(r[1][0])): r[3:] for r in d['W2_side_mm']}
app = {('pool' if len(r[1]) == 3 else str(r[1][0])): r[3:] for r in d['gain_appendix_mm']}
for k in side:
    W2, Ea, Eb = map(f, side[k]); hS, hN, p, q, c1, c2, R = map(f, app[k])
    assert abs(W2 - Ea - Eb) < 1e-9 and abs(Eb - (hN - hS)) < 1e-9 and abs(R - (W2 - hN)) < 1e-9 and abs(R - (Ea - hS)) < 1e-9
    assert abs(c1 - (p - Ea)) < 1e-9 and abs(c2 - (q - Eb)) < 1e-9
sup = {str(r[0]): r[1] for r in d['support']}
seeds = ['20261006', '20261007', '20261008']
assert all(sup[s][0] == 2611 for s in seeds) and all(sum(sup[s]) == 5858 for s in seeds)
assert all(d['gates'][s]['pass'] is True and d['gates'][s]['n'] == 5858 for s in seeds)
ratio = Decimal(P('W4')[0]) / Decimal(P('W1')[0]) * 100
ratio_s = '%s' % ratio.quantize(Decimal('0.1'), rounding=ROUND_HALF_EVEN)
doc_rel = 'cl_mainline_next_after1328_20261218/WAYFORMER_WOMD_FIRST_READ.md'
doc = open(os.path.join(T5, doc_rel), encoding='utf-8').read().split('\n')
def row(tag): return [i + 1 for i, l in enumerate(doc) if l.startswith('|') and tag in l.split('|')[1]][0]
rows = {k: row(t) for k, t in [('W3', 'W3　'), ('W4', 'W4　'), ('W2', 'W2　'), ('W1', 'W1　')]}
for k in rows: assert code[P(k)[3]] in doc[rows[k] - 1], k
def tri(k):
    v = P(k); t = '%s %s' % (spt(v[0]) if k == 'B_minus_W3' else pt(v[0]), band(v[1], v[2])); A(t)
    return '%s [%s, %s]（台账写作 %s）' % (u(v[0]), u(v[1]), u(v[2]), t)
w2s = [core[(s, 'W2')] for s in seeds]
assert all(f(x[1]) > 0 for x in w2s)
L = []
L.append('#L 2026-12-18 20:07｜CL1328（WF-MAIN-CL1313-a01）｜H10。Wayformer WOMD 正式首读，三颗种子均过门，各 5858 个场景，同场景等权合并，95%% 场景配对带，mm。Δ_W 为 %s（台账写作 %s）。' % (thr, pt(thr))); A(pt(thr))
t_w2 = '、'.join(pt(x[0]) for x in w2s); t_lo = '、'.join(u(x[1]) for x in w2s); A(t_w2)
L.append('#L W4（N6 − C-eval）为 %s，%s。W2（S(F0) − N6）为 %s，%s。W1（S(F0) − C-eval）为 %s，%s。W4 的点值为 W1 的 %s%%（点值比，无带）。逐颗 W2 依次为 %s（台账写作 %s），带下端依次为 %s，均大于零。' % (
    tri('W4'), code[P('W4')[3]], tri('W2'), code[P('W2')[3]], tri('W1'), code[P('W1')[3]], ratio_s, '、'.join(u(x[0]) for x in w2s), t_w2, t_lo)); A(ratio_s)
sp, ap = side['pool'], app['pool']
t = (spt(sp[1]), spt(sp[2]), pt(ap[0]), pt(ap[1]), pt(ap[2]), pt(ap[3]), spt(ap[6])); A(*t)
Rs = [app[s][6] for s in seeds]; tR = '、'.join(spt(x) for x in Rs); A(tR)
L.append('#L 正负部分解（按 12 月 17 日五模型共用裁定计算的描述量，原全集权重）：净多改善 E[a] 为 %s（台账写作 %s），净少损失 E[b] 为 %s（%s）；h_S %s（%s），h_N %s（%s），p %s（%s），q %s（%s）；事后二选一对照 R 为 %s（%s），逐颗 R 依次为 %s（%s）。执行替换窗数依次为 %d、%d、%d，空菜单每颗 %d 窗。' % (
    u(sp[1]), t[0], u(sp[2]), t[1], u(ap[0]), t[2], u(ap[1]), t[3], u(ap[2]), t[4], u(ap[3]), t[5], u(ap[6]), t[6], '、'.join(u(x) for x in Rs), tR,
    sup[seeds[0]][2], sup[seeds[1]][2], sup[seeds[2]][2], 2611))
assert f(P('W2')[1]) > 0 and f(P('W2')[2]) < f(thr) and f(P('W4')[2]) < f(thr) and f(ap[6]) < 0 and f(sp[2]) < 0
L.append('#L 推断：待定。W2 为正且带下端高于零，支持换对象在同信息定步长修正之上有正增量；带上端低于 Δ_W，削弱“多兑现至少 Δ_W”的解释。W4 亦为丙，与 AutoBot WOMD 的 W4（甲，点值为 W1 的 92.7%）不同，两模型的差别未经交互检验。R 为负，表示允许 N6 事后逐窗退回校准时，S 在该样本上平均落后；E[b] 为负，表示 S 相对校准的受损幅度大于 N6。结论限于本次 Wayformer WOMD、S(F0) 与 N6 两种策略及三颗固定检查点，带不含重训变异。正负部分解在本模型读数之前写定，属描述量，不套原阳性判据。')
L.append('#A 965 | element of the compact JSON array support on the cited line (read by json; the checker merges it with the preceding comma)')
for x in sorted(set(allow)): L.append('#A %s | rounding of an unrounded value on the cited line, computed by gen_results.py' % x)
L.append('#S %s@3 ; %s@8,%d-%d,25 ; cl1320_keyan10/RECORD_CL1320.md ; cl1320_keyan10/OWNER_SECTION2.txt ; cl_mainline_next_after1328_20261218/CLOSE241.txt ; cl_mainline_claude_takeover_20261219/backfill/LEDGER_SNAPSHOT_BEFORE_20261219.txt@270' % (wf_rel, doc_rel, min(rows.values()) - 1, max(rows.values())))
# ---------- AutoBot WOMD decomposition (CL1323) ----------
allow.clear()
tsv_rel = 'cl1323_keyan10/AUTOBOT_WOMD.tsv'
rowsT = [l.split('\t') for l in open(os.path.join(T5, tsv_rel), encoding='utf-8').read().strip().split('\n')]
hd = rowsT[0]; R_ = {r[2]: dict(zip(hd, r)) for r in rowsT[1:]}
m = R_['mean']
for k, r in R_.items():
    W2, Ea, Eb, hS, hN, p, q, c1, c2, R = [f(r[c]) for c in ('W2_mm', 'net_improve_mm', 'net_avoid_mm', 'h_S_mm', 'h_N_mm', 'p_mm', 'q_mm', 'cost_improve_mm', 'cost_avoid_mm', 'R_mm')]
    assert abs(W2 - Ea - Eb) < 1e-9 and abs(Eb - (hN - hS)) < 1e-9 and abs(R - (W2 - hN)) < 1e-9 and abs(c1 - (p - Ea)) < 1e-9 and abs(c2 - (q - Eb)) < 1e-9
t = (spt(m['net_improve_mm']), spt(m['net_avoid_mm']), pt(m['h_S_mm']), pt(m['h_N_mm']), pt(m['p_mm']), pt(m['q_mm']), spt(m['R_mm'])); A(*t)
ea = [R_[s]['net_improve_mm'] for s in seeds]; eb = [R_[s]['net_avoid_mm'] for s in seeds]
tea = '、'.join(spt(x) for x in ea); teb = '、'.join(spt(x) for x in eb); A(tea, teb)
assert f(ea[1]) < 0 and f(eb[2]) < 0 and f(m['R_mm']) < 0
L.append('#L 2026-12-18 00:37｜CL1323｜H10。AutoBot WOMD 旧表补算（看过结果后提出的事后描述；241 原保管端一次读三张旧表），三颗等权，mm。W2 复现 %s。净多改善 E[a] 为 %s（台账写作 %s），净少损失 E[b] 为 %s（%s）；h_S %s（%s），h_N %s（%s），p %s（%s），q %s（%s）；事后二选一对照 R 为 %s（%s）。逐颗 E[a] 依次为 %s（%s）；E[b] 依次为 %s（%s）。' % (
    m['W2_mm'], m['net_improve_mm'], t[0], m['net_avoid_mm'], t[1], m['h_S_mm'], t[2], m['h_N_mm'], t[3], m['p_mm'], t[4], m['q_mm'], t[5], u(m['R_mm']), t[6],
    '、'.join(u(x) for x in ea), tea, '、'.join(u(x) for x in eb), teb))
L.append('#L 推断：无关。不改变 W2 为丁的原判读。07 的 E[a] 为负、08 的 E[b] 为负，逐颗符号不一致，不能写成模型级的“多改善”或“少损失”结论。R 为负，表示 S 在该样本上平均落后于 N6 的事后二选一。')
for x in sorted(set(allow)): L.append('#A %s | rounding of an unrounded value on the cited line, computed by gen_results.py' % x)
L.append('#S %s@2-5 ; cl1323_keyan10/OWNER_ARM.txt ; cl1323_keyan10/SUMMARY_CL1323_r2.md' % tsv_rel)
# ---------- AutoBot WOMD D_A / T_off (#9813) ----------
allow.clear()
rc_rel = 'cl1329_keyan11/arm_toff/RECEIPT_TOFF_9813.json'
rc = json.loads(open(os.path.join(T5, rc_rel), encoding='utf-8').read(), parse_float=lambda s: s)
T = rc['T_off_mm']; assert rc['remote_exit'] == 0 and all(rc['reproduced']['D_A']) and all(rc['reproduced']['W2'])
t2_rel = 'cl1329_keyan11/arm_toff/TOFF_READ_02.txt'
t2 = [l.split('\t') for l in open(os.path.join(T5, t2_rel), encoding='utf-8').read().split('\n')]
h2 = [r for r in t2 if r[0] == 'member'][0]; tab = {r[0]: dict(zip(h2, r)) for r in t2 if r[0] in seeds + ['mean']}
for k, r in tab.items():
    W2, DA, Doff, To, uu, vv, a, b, aA, bA = [f(r[c]) for c in ('W2', 'D_A', 'D_off', 'T_off', 'missed_improvement_u', 'avoided_loss_v', 'a', 'b', 'a_A', 'b_A')]
    Tx = f(T[(seeds + ['mean']).index(k)])
    assert abs(To - Tx) < 1e-6 and abs(Doff - (W2 - DA)) < 2e-6 and abs(uu - (Tx - Doff) / 2) < 2e-6 and abs(vv - (Tx + Doff) / 2) < 2e-6
    assert abs(aA - (a + uu)) < 2e-6 and abs(bA - (b - vv)) < 2e-6 and abs(aA + bA - DA) < 2e-6
mm = tab['mean']; assert 0.813194 < f(T[3]) < 1.953927 and 0 < f(mm['b_A']) < f(mm['a_A'])
assert f(tab[seeds[1]]['a_A']) < 0 and f(tab[seeds[2]]['b_A']) < 0
A(pt(T[3]))
L.append('#L 2026-12-19 01:44｜CL1329（#9813）｜H10。AutoBot WOMD 三张旧表各再读一次补 T_off（事后描述；W2 与 D_A 三颗复现），mm。T_off 逐颗为 %s、%s、%s，三颗等权 %s（台账写作 %s）。以下取读表六位小数：等权 D_A（S 出手窗内的 W2 贡献）%s，D_off %s；u %s，v %s；出手部分净多改善 a_A %s，净少损失 b_A %s。逐颗 a_A 依次为 %s；b_A 依次为 %s。' % (
    T[0], T[1], T[2], T[3], pt(T[3]), u(mm['D_A']), u(mm['D_off']), mm['missed_improvement_u'], mm['avoided_loss_v'], mm['a_A'], mm['b_A'],
    '、'.join(u(tab[s]['a_A']) for s in seeds), '、'.join(u(tab[s]['b_A']) for s in seeds)))
L.append('#L 推断：无关。不改变原判读。T_off 等权值高于 0.813194、低于 1.953927，按读数前写下的分界，出手部分净少损失仍为正但小于净多改善；逐颗符号不一致（07 的 a_A 为负，08 的 b_A 为负）。首版读表把 u、v 表头对调，已更正，数值未变。')
for x in sorted(set(allow)): L.append('#A %s | rounding of an unrounded value on the cited line, computed by gen_results.py' % x)
L.append('#A 01:44 | Taipei time of the receipt exit, recorded as UTC 17:44:18 on the cited line')
L.append('#S %s@1 ; %s@4-10 ; cl_mainline_next_keyan11_active_20261218/NEXT_KEYAN11_DA_TOFF_r2.md@90 ; cl1329_keyan11/OWNER_20261218_2315.txt' % (rc_rel, t2_rel))
open(os.path.join(HERE, 'ENTRIES_R_H10.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
# ---------- H8 ----------
allow.clear(); L = []
bw = P('B_minus_W3'); assert f(bw[2]) < 0 and f(P('W3')[1]) > 0
L.append('#L 2026-12-18 20:07｜CL1328（WF-MAIN-CL1313-a01）｜H8。Wayformer WOMD 正式首读，三颗种子均过门，各 5858 个场景，同场景等权合并，95%% 场景配对带，mm。W3（C-train − S0）为 %s，%s。B（C-eval − S0）为 %s，描述量。B − W3 为 %s，带上端为负。' % (tri('W3'), code[P('W3')[3]], tri('B'), tri('B_minus_W3')))
L.append('#L 推断：支持。训练集校准在该评估样本上有正收益；本模型上折外评估侧校准的收益低于训练侧校准，差值的带不含零。W3 不能代替 B 进入相对原生的总收益（负责人 12 月 16 日口径）。')
for x in sorted(set(allow)): L.append('#A %s | rounding of an unrounded value on the cited line, computed by gen_results.py' % x)
L.append('#S %s@3 ; %s@16-18,25 ; cl1308_keyan10/OWNER_CL1308.txt ; cl_mainline_next_after1328_20261218/CLOSE241.txt' % (wf_rel, doc_rel))
allow.clear()
mt_rel = 'cl1324_keyan10/AUTOBOT_MAIN.tsv'
mt = [l.split('\t') for l in open(os.path.join(T5, mt_rel), encoding='utf-8').read().split('\n')]
def mrow(k):
    i = [i for i, r in enumerate(mt) if r[:3] == ['WOMD', 'pool', k]][0]; return i + 1, mt[i]
(iB, rB), (iW, rW), (iD, rD) = mrow('B'), mrow('W3'), mrow('B-W3')
assert abs(f(rD[3]) - (f(rB[3]) - f(rW[3]))) < 1e-9 and f(rD[5]) < 0 < f(rD[6]) and rB[4] == '95%' and rD[4] == '95%'
tb = '%s %s' % (pt(rB[3]), band(rB[5], rB[6])); td = '%s %s' % (spt(rD[3]), band(rD[5], rD[6])); A(tb, td)
L.append('#L 2026-12-18｜CL1324｜H8。AutoBot WOMD，取自 CL989 读数的整理表，95%% 带，mm。B（C-eval − S0）为 %s [%s, %s]（台账写作 %s），描述量。B − W3 为 %s [%s, %s]（台账写作 %s），带含零。推断：无关。两种校准的收益在该样本上未分开。' % (
    rB[3], rB[5], rB[6], tb, u(rD[3]), u(rD[5]), rD[6], td))
for x in sorted(set(allow)): L.append('#A %s | rounding of an unrounded value on the cited line, computed by gen_results.py' % x)
L.append('#S %s@%d-%d' % (mt_rel, iB, iD))
open(os.path.join(HERE, 'ENTRIES_R_H8.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print('generated')
