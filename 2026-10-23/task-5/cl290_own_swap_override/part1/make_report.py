"""Render the number sections of REPORT_CL290_PART1.md from SUMMARY.json and RUN_CHECKS.json (spec section 9 tables).
usage: python make_report.py OUT_DIR HEAD.md TAIL.md REPORT.md"""
import json
import os
import sys

out_dir, head, tail, dst = sys.argv[1:5]
S = json.load(open(os.path.join(out_dir, 'SUMMARY.json'), encoding='utf-8'))
CK = json.load(open(os.path.join(out_dir, 'RUN_CHECKS.json'), encoding='utf-8'))
R = S['results']
SYS = sorted(R['systems'])
AV = R['average']
RD = R['readings']
ST = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'ding': '丁', 'wu': '戊', None: 'NA'}


def f(x, nd=2, sign=True):
    if x is None:
        return 'NA'
    if isinstance(x, str):
        return x
    return ('%+.*f' if sign else '%.*f') % (nd, x)


def q(tree, name):
    u = tree['pairs'][name]['1_U']
    b = u.get('band') or {}
    ok = bool(b.get('usable'))
    return u.get('value'), (b.get('low') if ok else None), (b.get('high') if ok else None)


def vb(tree, name):
    v, lo, hi = q(tree, name)
    return '%s [%s, %s]' % (f(v), f(lo), f(hi))


L = []
# ---------------------------------------------------------------- regression
L.append('## 1. 逐窗回归（规格第 3 节，补充 01 第 1、2 项）')
L.append('')
L.append('参照：%s。判据：按 float64 读入后 `numpy.array_equal`（出手列按整数逐项）；另报数值相等而位型（含零的符号）不同的项数。'
         % CK['section3_regression']['reference'])
L.append('')
L.append('| 核对项 | ' + ' | '.join(SYS) + ' |')
L.append('|---|' + '---|' * len(SYS))
regs = CK['section3_regression']['systems']


def cell(r, key):
    x = r[key]
    if isinstance(x, list):
        return '%d/5 折相同' % sum(1 for v in x if v)
    s = '相同' if x['array_equal'] else '不同（首个位置 %d）' % x['first_diff']
    if 'equal_value_bit_pattern_differs' in x:
        s += '；位型不同 %d' % x['equal_value_bit_pattern_differs']
    return s


rows = [('total\|baseline', 'total|baseline'), ('total\|N6\|F0', 'total|N6|F0'), ('total\|S\|F0', 'total|S|F0'),
        ('total\|Sdonor\|F0', 'total|Sdonor|F0'), ('act\|N6\|F0', 'act|N6|F0'), ('act\|S\|F0', 'act|S|F0'),
        ('act\|Sdonor\|F0', 'act|Sdonor|F0'), ('N6 逐折参数（旧 `SUMMARY.json`）', 'per_fold|N6|F0'),
        ('S 逐折参数', 'per_fold|S|F0'), ('S_donor 逐折参数', 'per_fold|Sdonor|F0')]
for lab, key in rows:
    L.append('| %s | ' % lab + ' | '.join(cell(regs[s], key) for s in SYS) + ' |')
if any('Gc_vs_CL244_gain|C-med|P10_bitwise' in regs[s] for s in SYS):
    L.append('| G_c 对 CL244 gain\|C-med\|P10（cl259_run.py 原有核对） | ' +
             ' | '.join('相同' if regs[s].get('Gc_vs_CL244_gain|C-med|P10_bitwise') else '不同' for s in SYS) + ' |')
for nm in ('R(D_1,c) = Sdonor|F0', 'R(O,c) = S|F0'):
    L.append('| 单用模式 c：%s（总收益；生效 = 出手） | ' % nm.replace('|', '\\|') +
             ' | '.join('%s；%s' % ('相同' if regs[s]['single_use_mode_c'][nm]['total_array_equal'] else '不同',
                                   '相同' if regs[s]['single_use_mode_c'][nm]['on_equal_act'] else '不同') for s in SYS) + ' |')
for grp, lab in (('T1_all_off_equals_N6', 'T1 全关 = N6（内层 5 折、外层；总收益、最终出手、预测）'),
                 ('T2_all_off_equals_selected_T1', 'T2 全关 = 实际选出的 T1（同上）')):
    L.append('| %s | ' % lab + ' | '.join(
        '全部相同' if all(all(v2.values()) for v1 in regs[s]['nesting'][grp].values() for v2 in v1.values()) else '有不同'
        for s in SYS) + ' |')
L.append('| 修正基线的出手列 | ' + ' | '.join('无此列（补充 01 第 1 项：七列验收）' for _ in SYS) + ' |')
L.append('')
# ---------------------------------------------------------------- endpoints
L.append('## 2. 终点与判定（三系统平均；名义 98.75%% 日级带；Δ = %s mm）' % RD['delta_mm'])
L.append('')
L.append('| 量 | 点值与带（mm） |')
L.append('|---|---|')
for nm, lab in (('N6|F0', 'N6 − C-med'), ('T1', 'T1 − C-med'), ('T2', 'T2 − C-med')):
    L.append('| %s | %s |' % (lab, vb(AV, 'inc: %s - C-med(P10)' % nm)))
L.append('')
cc = RD['control_choice_points']
L.append('E1 的对照：%s（三系统平均增量 T1 %s，N6 %s；只有 T1 严格更大才取 T1，完全相等取 N6）。' %
         (RD['E1_control'], repr(cc['inc_T1']), repr(cc['inc_N6'])))
L.append('')
L.append('| 终点 | 配对 | 点值 | 带 | 原状态 |')
L.append('|---|---|---|---|---|')
for e, pair in (('E1', RD['E1_pair']), ('E2', 'E2: T1 - N6')):
    x = RD['endpoints_three_system_average'][e]
    L.append('| %s | %s | %s | [%s, %s] | %s |' % (e, pair.replace('E2: ', ''), f(x['value']), f(x['low']), f(x['high']), ST[x['state']]))
L.append('')
L.append('各种子（描述，不判定）：')
L.append('')
L.append('| 种子 | E1 点值 [带] 状态 | E2 点值 [带] 状态 |')
L.append('|---|---|---|')
for s in SYS:
    x = RD['endpoints_per_system_descriptive'][s]
    L.append('| %s | %s [%s, %s] %s | %s [%s, %s] %s |' % (
        s, f(x['E1']['value']), f(x['E1']['low']), f(x['E1']['high']), ST[x['E1']['state']],
        f(x['E2']['value']), f(x['E2']['low']), f(x['E2']['high']), ST[x['E2']['state']]))
L.append('')
fl = RD['library_flags']
L.append('库是否够大的两个标志：')
L.append('')
L.append('| 标志 | 数值 | 成立 |')
L.append('|---|---|---|')
L.append('| θ1 在 15 个折 × 种子里选 K = 16 的个数 ≥ 8 | %d | %s |' % (fl['theta1_K16_folds'], '是' if fl['theta1_K16_folds_ge_8'] else '否'))
L.append('| T1[16] − T1[4] 三系统平均点值 > 0.5 mm | %s | %s |' % (f(fl['T1[16]-T1[4]_point'], 3), '是' if fl['T1[16]-T1[4]_gt_0.5'] else '否'))
L.append('')
L.append('- E1 原状态：%s；库标志%s成立，%s；按此读出的状态：%s。' % (
    ST[RD['E1_original_state']], '' if fl['library_flag'] else '不', 'E1 标为上界' if fl['library_flag'] else 'E1 不标上界',
    ST[RD['E1_state_as_read']]))
L.append('- E2 的带整体在 0 以下：%s。%s' % ({True: '是', False: '否', None: 'NA'}[RD['E2_band_entirely_below_0']],
                                       '据此 E1 保留原状态，不给量级结论。' if RD['E2_band_entirely_below_0'] else ''))
hd = RD['holdout_default']
L.append('- 带到留出集的默认规则（设计第 3 节，机械套用）：N6 带；一次前向臂换成 T1（条件：E2 带下端 > 0）：%s；带 T2（条件：E1 按读出的状态为甲、乙或戊）：%s。' % (
    {True: '是', False: '否', None: 'NA'}[hd['one_forward_arm_T1']], {True: '是', False: '否', None: 'NA'}[hd['T2']]))
L.append('')
# ---------------------------------------------------------------- descriptive
L.append('## 3. 描述对照与库曲线（三系统平均）')
L.append('')
L.append('| 量 | 点值与带（mm） |')
L.append('|---|---|')
for nm in ('T2 - N6', 'T2 - S', 'S - T1', 'T1 - S_donor', 'T1[16] - T1[4]', 'N6 - M1', 'N6 - M2'):
    L.append('| %s | %s |' % (nm.replace(' - ', ' − '), vb(AV, nm)))
for nm, lab in (('T1[1]', 'T1[1] − C-med'), ('T1[4]', 'T1[4] − C-med'), ('T1[16]', 'T1[16] − C-med'), ('M2', 'M2 − C-med'),
                ('M1', 'M1 − C-med'), ('S|F0', 'S − C-med'), ('Sdonor|F0', 'S_donor − C-med')):
    L.append('| %s | %s |' % (lab, vb(AV, 'inc: %s - C-med(P10)' % nm)))
L.append('')
M1, M2 = RD['M1'], RD['M2_minus_Cmed']
rm1 = {'layer_axis_direction_better': '带下端 > 0：在相同的出手窗口与步长下，层主轴的方向好于 r̂ 的完整方向',
       'full_direction_better': '带上端 < 0：完整方向更好', 'not_separated': '带含 0：未分出', None: 'NA'}
rm2 = {'N6_partly_layer_correction_Cmed_weak': 'M2 − C-med 带下端 > 0：N6 有一部分是层级的修正，C-med 作为基线偏弱，各增量偏高',
       'N6_needs_own_features': 'M2 − C-med 带含 0 且 N6 − M2 带下端 > 0：N6 需要本窗口自己的特征',
       'neither': '两条规定读法都不适用', None: 'NA'}
L.append('- M1（N6 − M1）：%s。' % rm1[M1['reading']])
L.append('- M2：%s。' % rm2[M2['reading']])
L.append('')
# ---------------------------------------------------------------- rates and choices
L.append('## 4. 阶段生效率与逐折选择')
L.append('')
L.append('生效率：外层拼合后的开关在全部 2,915 个窗口上零扩展、日等权（三系统平均；调参并列时用的是 keep 上的同类率，不在此列）。')
L.append('')
L.append('| 开关 | 生效率 |')
L.append('|---|---|')
for nm, lab in (('N6|F0', 'N6 出手'), ('T1|library_on', 'T1 库阶段生效'), ('T2|own_on', 'T2 本窗阶段生效'),
                ('T1|final_acts', 'T1 最终出手（N6 或库）'), ('T2|final_acts', 'T2 最终出手'),
                ('T1[1]|library_on', 'T1[1] 库阶段'), ('T1[4]|library_on', 'T1[4] 库阶段'), ('T1[16]|library_on', 'T1[16] 库阶段'),
                ('M1', 'M1 出手（= N6）'), ('M2', 'M2 出手')):
    L.append('| %s | %.4f |' % (lab, AV['rates_day_equal_all_windows'][nm]['value']))
L.append('')
L.append('逐折选择（τ 为数值门槛，网格号为 P6 的 1–12）：')
L.append('')
L.append('| 种子 | 外层折 | N6 (α*, κ*, τ*) | θ1 (α, λ, 模式, K, τ, 网格) | θ2 (α, λ, 模式, τ, 网格) | T1[1] | T1[4] | T1[16] |')
L.append('|---|---|---|---|---|---|---|---|')


def t(x):
    return repr(float(x)) if not isinstance(x, str) else x


for s in SYS:
    pf = R['per_fold'][s]
    for a in range(5):
        n6 = pf['N6|F0'][a]['chosen']; t1 = pf['T1'][a]['chosen']; t2 = pf['T2'][a]['chosen']
        ks = [pf['T1[%d]' % K][a]['chosen'] for K in (1, 4, 16)]
        L.append('| %s | %d | %g, %g, %s | %g, %g, %s, %d, %s, %d | %g, %g, %s, %s, %d | %s |' % (
            s, a, n6['alpha'], n6['p'], t(n6['tau']), t1['alpha'], t1['lam'], t1['mode'], t1['K'], t(t1['tau']), t1['grid'],
            t2['alpha'], t2['lam'], t2['mode'], t(t2['tau']), t2['grid'],
            ' | '.join('%g, %g, %s, %d' % (k['alpha'], k['lam'], k['mode'], k['grid']) for k in ks)))
L.append('')
body = '\n'.join(L)
text = open(head, encoding='utf-8').read().rstrip() + '\n\n' + body + '\n' + open(tail, encoding='utf-8').read()
open(dst, 'w', encoding='utf-8', newline='\n').write(text)
print('wrote', dst)
