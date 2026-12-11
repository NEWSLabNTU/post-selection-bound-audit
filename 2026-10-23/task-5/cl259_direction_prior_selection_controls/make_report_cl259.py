"""Builds the tables of REPORT_CL259.md from the fetched SUMMARY.json / RUN_CHECKS.json (numbers only, no reading).
usage: python make_report_cl259.py OUT_DIR HEAD.md TAIL.md REPORT.md"""
import json
import math
import os
import sys

S = ('20261006', '20261007', '20261008')
COLS = ('average',) + S
STATE = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'ding': '丁', 'wu': '戊', None: 'NA'}
ARMS = ('C|F0', 'CG|F0', 'S|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'S+|F0', 'Sdir|F0', 'S+cheap|F0',
        'Sdonor|F0', 'Sperm|F0', 'Srand58|F0', 'N1|F1', 'N4|F1')
NAME = {'C|F0': 'C(F0)', 'CG|F0': 'CG(F0)', 'S|F0': 'S(F0)', 'N1|F0': 'N1(F0) 定步长', 'N2|F0': 'N2(F0) 限幅', 'N3|F0': 'N3(F0) 平滑基',
        'N4|F0': 'N4(F0) 原生模态', 'N5|F0': 'N5(F0) 纵向限幅', 'N6|F0': 'N6(F0) 主轴符号步', 'S+|F0': 'S⁺(F0)', 'Sdir|F0': 'S_dir(F0)',
        'S+cheap|F0': 'S⁺_cheap(F0)', 'Sdonor|F0': 'S_donor(F0)', 'Sperm|F0': 'S_perm(F0)', 'Srand58|F0': 'S_rand58(F0)',
        'N1|F1': 'N1(F1)', 'N4|F1': 'N4(F1)'}
NOTE = {'C|F0': 'CL253 复现', 'CG|F0': 'CL253 复现', 'S|F0': 'CL253 复现；终点所用的 S'}


def num(x):
    if x is None:
        return None
    if isinstance(x, str):
        try:
            return float(x)
        except ValueError:
            return None
    return float(x)


def f3(x, sign=False, nd=3):
    x = num(x)
    if x is None or not math.isfinite(x):
        return '—'
    return ('%+.*f' if sign else '%.*f') % (nd, x)


def pct(x):
    x = num(x)
    return '—' if x is None or not math.isfinite(x) else '%.1f%%' % (100 * x)


def g(x):
    if x == 'dir':
        return '纯方向'
    x = num(x)
    if x is None:
        return '—'
    if not math.isfinite(x):
        return '+∞' if x > 0 else '−∞'
    return '%g' % x


def q(d, sign=True):
    if d is None:
        return '—'
    v = f3(d.get('value'), sign)
    b = d.get('band')
    if not b:
        return v
    if not b.get('usable'):
        return v + '（带不可用）'
    return '%s [%s, %s]' % (v, f3(b['low'], sign), f3(b['high'], sign))


def ep(e):
    if e['low'] is None:
        return '%s（带不可用）' % f3(e['value'], True)
    return '%s [%s, %s]' % (f3(e['value'], True), f3(e['low'], True), f3(e['high'], True))


def row(name, cells):
    return '| %s | %s |\n' % (name, ' | '.join(cells))


def main():
    out_dir, head, tail, dst = sys.argv[1:5]
    R = json.load(open(os.path.join(out_dir, 'SUMMARY.json'), encoding='utf-8'))
    CK = json.load(open(os.path.join(out_dir, 'RUN_CHECKS.json'), encoding='utf-8'))
    meta, R = R['meta'], R['results']
    rd = R['readings']
    delta = rd['delta_mm']

    def tree(col):
        return R['average'] if col == 'average' else R['systems'][col]

    def ends(col):
        return rd['endpoints_three_system_average'] if col == 'average' else rd['endpoints_per_system_descriptive'][col]

    def incs(col):
        return rd['increment_over_Cmed_states_three_system_average'] if col == 'average' else rd['increment_over_Cmed_states_per_system_descriptive'][col]
    o = []
    w = o.append
    w(open(head, encoding='utf-8').read().rstrip('\n') + '\n\n')
    # ------------------------------------------------------------------ 1 summary
    w('## 1. 摘要表\n\n')
    w('Δ = %.5f mm。带为名义 98.75%% 日级带。全部窗口 %d 个，可替换窗口 %d 个。状态按规格 6.1 的表：甲（带下端 > 0，点值 ≥ Δ）、乙（带下端 > 0，点值 < Δ，带上端 ≥ Δ）、丙（带下端 > 0，带上端 < Δ）、丁（带下端 ≤ 0，带上端 < Δ）、戊（带下端 ≤ 0，带上端 ≥ Δ）。主判定只用三系统平均；各系统一列只作描述。\n\n'
      % (delta, meta['n_windows'], meta['n_replaceable']))
    w('### 1.1 终点 K1–K6 与 E7（mm）\n\n')
    w('| 终点 | 定义 | 三系统平均 | 状态 | 20261006 | 状态 | 20261007 | 状态 | 20261008 | 状态 |\n|---|---|---|---|---|---|---|---|---|---|\n')
    defs = {'K%d' % j: 'S(F0) − N%d(F0)' % j for j in range(1, 7)}
    defs['E7'] = 'S(F0) − S_donor(F0)'
    for k in ['K%d' % j for j in range(1, 7)] + ['E7']:
        cells = [defs[k]]
        for col in COLS:
            e = ends(col)[k]
            cells += [ep(e), STATE[e['state']]]
        w(row(k, cells))
    r62 = rd['6.2']
    w('\n### 1.2 按规格 6.2 归入的情形（三系统平均）\n\n')
    w('- 七个终点全部为甲：%s。\n' % {True: '是', False: '否', None: '无法判定（有终点缺带）'}[r62['all_seven_jia']])
    w('- K1–K6 中带上端 < Δ（丙或丁）的终点：%s。\n' % ('、'.join(r62['K_with_band_high_lt_Delta']) if r62['K_with_band_high_lt_Delta'] else '无'))
    w('- E7 的带上端 < Δ（丙或丁）：%s。\n' % {True: '是', False: '否', None: '无法判定（缺带）'}[r62['E7_band_high_lt_Delta']])
    if r62['endpoints_without_band']:
        w('- 缺带的终点：%s。\n' % '、'.join(r62['endpoints_without_band']))
    case = {'all_seven_jia': '第一条（七个终点全部为甲）', 'band_high_below_Delta': '第二条 / 第三条（见上两行，各自成立的都列出）',
            'undetermined': '第四条（其余情形：没有任何终点的带上端 < Δ，且不是七个全部为甲）', 'cannot_be_determined': '无法判定（有终点缺带）'}
    w('- 对应规格 6.2 的：**%s**。\n\n' % case[r62['case']])
    w('### 1.3 每个臂对 C-med(P10) 的增量与状态（mm）\n\n')
    w('| 臂 | 三系统平均 | 状态 | 20261006 | 状态 | 20261007 | 状态 | 20261008 | 状态 |\n|---|---|---|---|---|---|---|---|---|\n')
    for nm in ARMS:
        cells = []
        for col in COLS:
            e = incs(col)[nm]
            cells += [ep(e), STATE[e['state']]]
        w(row(NAME[nm] + ('（%s）' % NOTE[nm] if nm in NOTE else ''), cells))
    w('\nS_donor(F0)、S_perm(F0)、S_rand58(F0) 的增量见上表对应三行；第 5 节的两个描述臂为最后两行。\n\n')
    r63 = rd['6.3']
    w('### 1.4 规格 6.3 的五项（三系统平均，描述）\n\n| 项 | 数值 | 规格 6.3 的判据 | 结果 |\n|---|---|---|---|\n')
    d = r63['S+(F0)-S(F0)']
    w('| S⁺(F0) − S(F0) | %s | 带下端 > 0 → 网格上端 2.0 截断了收益；否则 → 没有显示出截断 | %s；S⁺ 选在 λ ≥ 3 或纯方向档的折数 %d / 15 |\n' % (
        ep(d), {'truncated_by_grid_end_2.0': '带下端 > 0', 'no_truncation_shown': '带下端 ≤ 0', None: '缺带，无法判定'}[d['reading']],
        d['folds_Splus_at_lam_ge_3_or_direction']))
    d = r63['S_dir(F0)-S(F0)']
    w('| S_dir(F0) − S(F0) | %s | 带含 0 → 没有可检出的差别；带下端 > 0 → 只用方向更好；带上端 < 0 → 幅度信息有用 | %s |\n' % (
        ep(d), {'direction_only_better': '带下端 > 0', 'magnitude_useful': '带上端 < 0', 'no_detectable_difference': '带下端 ≤ 0 且带上端 ≥ 0',
                None: '缺带，无法判定'}[d['reading']]))
    d = r63['S(F0)-S_perm(F0)']
    w('| S(F0) − S_perm(F0) | %s | 带下端 > 0 → 本窗口自己的 r̂ 带来额外收益 | %s |\n' % (
        ep(d), {True: '带下端 > 0', False: '带下端 ≤ 0', None: '缺带，无法判定'}[d['own_rhat_adds_gain']]))
    d = r63['S_perm(F0)-C-med']
    w('| S_perm(F0) − C-med | %s | 带下端 > 0 → 换成别的窗口的 r̂ 之后仍有收益 | %s |\n' % (
        ep(d), {True: '带下端 > 0', False: '带下端 ≤ 0', None: '缺带，无法判定'}[d['still_gains_with_other_window_rhat']]))
    d = r63['S_rand58_retention']
    w('| S_rand58 的保留比例 (S_rand58 − C-med) ÷ (S(F0) − C-med) | %s | ≥ 0.8 记为"随机的小菜单基本够" | %s |\n' % (
        'NA' if d['value'] is None else f3(d['value']), {True: '≥ 0.8', False: '< 0.8', None: '不判定'}[d['ge_0.8']]))
    d = r63['S+cheap_retention']
    w('| 便宜版保留比例 (S⁺_cheap − C-med) ÷ (S⁺ − C-med) | %s | ≥ 0.8 且 S⁺_cheap − C-med 为甲 → 可作为第二轮的实际配置 | 比例 %s；S⁺_cheap − C-med 状态 %s；两项同时满足：%s |\n' % (
        'NA' if d['value'] is None else f3(d['value']), {True: '≥ 0.8', False: '< 0.8', None: '不判定'}[d['ge_0.8']],
        STATE[d['S+cheap_minus_Cmed_state']], {True: '是', False: '否', None: '无法判定'}[d['cheap_set_usable_as_second_round_configuration']]))
    w('\n### 1.5 第 5 节两个描述臂（用 F1，一次前向；不进入第 6 节的判定）\n\n| 量 | 三系统平均 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|\n')
    for nm, key in (('N1(F1) − C-med', 'inc: N1|F1 - C-med(P10)'), ('N4(F1) − C-med', 'inc: N4|F1 - C-med(P10)'),
                    ('S(F0) − N1(F1)', 'd: S(F0) - N1(F1)'), ('S(F0) − N4(F1)', 'd: S(F0) - N4(F1)')):
        w(row(nm, [q(tree(col)['pairs'][key]['1_U']) for col in COLS]))
    # ------------------------------------------------------------------ 2 full tables
    w('\n## 2. 完整表（规格第 4 节）\n\n')
    w('基线 C-med(P10) 的 U：%s。\n\n' % '；'.join('%s %s' % ('三系统平均' if col == 'average' else col, q(tree(col)['C-med|P10 (baseline)']['1_U_total'], False)) for col in COLS))
    w('### 2.1 总收益 U（mm；全部 2,915 个窗口零扩展、日等权）\n\n| 臂 | 三系统平均 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|\n')
    for nm in ARMS:
        w(row(NAME[nm], [q(tree(col)['arms'][nm]['1_U_total'], False) for col in COLS]))
    w('\n### 2.2 出手率（出手窗口数；占全部窗口；占可替换窗口）\n\n| 臂 | 20261006 | 20261007 | 20261008 | 三系统平均（占全部 / 占可替换） |\n|---|---|---|---|---|\n')
    for nm in ARMS:
        cells = []
        for s in S:
            a = R['systems'][s]['arms'][nm]
            cells.append('%d；%s；%s' % (a['2_action_rate_count']['acted'], pct(a['2_action_rate_count']['value']), pct(a['rate_of_replaceable']['value'])))
        a = R['average']['arms'][nm]
        cells.append('%s / %s' % (pct(a['2_action_rate_count']['value']), pct(a['rate_of_replaceable']['value'])))
        w(row(NAME[nm], cells))
    w('\nC(F0) 对每个可替换窗口都施加修正，没有门槛。N1–N6 的出手数不含被强制不出手的窗口（见 2.6）。\n\n')
    w('### 2.3 出手窗口上的平均收益（mm，窗口等权）与胜率（收益 > 0 的比例）\n\n| 臂 | 20261006 | 20261007 | 20261008 | 三个系统的平均 |\n|---|---|---|---|---|\n')
    for nm in ARMS:
        cells = []
        for col in S + ('average',):
            a = tree(col)['arms'][nm]
            cells.append('%s；%s' % (f3(a['mean_gain_on_acted']['value'], True), pct(a['win_rate_on_acted']['value'])))
        w(row(NAME[nm], cells))
    w('\n最后一列是三个系统各自数值的算术平均。\n\n')
    w('### 2.4 每窗前向数（三个系统相同）\n\n| 臂 | 全部窗口：中位数 / 平均 | 可替换窗口：中位数 / 平均 |\n|---|---|---|\n')
    seen = []
    for nm in ARMS:
        f = R['systems'][S[0]]['arms'][nm]['forwards']
        w(row(NAME[nm], ['%s / %s' % (g(f['median_all']), f3(f['mean_all'], nd=2)), '%s / %s' % (g(f['median_replaceable']), f3(f['mean_replaceable'], nd=2))]))
    co = R['S+cheap_chosen_outside_pooled']
    w('\nS⁺_cheap 的前向数是采集成本（可替换窗口 28 + L_w，其余窗口 1，沿用 CL245 的账面成本）。所选动作若落在采样的一行一列之外，实际使用时还要再加一次前向：这种情形在出手窗口中占 %s（三个系统合计 %d / %d；各系统 %s）。S_donor 记 1（已有供体库时本窗的边际成本）。S_rand58 为 1 + min(58, 14 L_w)。\n\n' % (
        pct(co['share_of_acted']), co['outside'], co['acted'],
        '、'.join('%s: %d / %d' % (s, R['systems'][s]['arms']['S+cheap|F0']['chosen_outside_sampled_row_and_column']['outside'],
                                  R['systems'][s]['arms']['S+cheap|F0']['chosen_outside_sampled_row_and_column']['acted']) for s in S)))
    w('### 2.5 配对差（mm）\n\n| 配对差 | 三系统平均 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|\n')
    plist = [('K%d = S(F0) − N%d(F0)（终点）' % (j, j), 'K%d: S(F0) - N%d(F0)' % (j, j)) for j in range(1, 7)]
    plist += [('E7 = S(F0) − S_donor(F0)（终点）', 'E7: S(F0) - S_donor(F0)'), ('S(F0) − S_perm(F0)', 'd: S(F0) - S_perm(F0)')]
    plist += [('N%d(F0) − CG(F0)' % j, 'd: N%d(F0) - CG(F0)' % j) for j in range(1, 7)]
    plist += [('S⁺(F0) − S(F0)', 'd: S+(F0) - S(F0)'), ('S_dir(F0) − S(F0)', 'd: S_dir(F0) - S(F0)'), ('S⁺_cheap(F0) − S⁺(F0)', 'd: S+_cheap(F0) - S+(F0)'),
              ('S⁺_cheap(F0) − C-med', 'inc: S+cheap|F0 - C-med(P10)')]
    plist += [('S⁺(F0) − N%d(F0)' % j, 'd: S+(F0) - N%d(F0)' % j) for j in range(1, 7)]
    plist += [('S(F0) − N1(F1)', 'd: S(F0) - N1(F1)'), ('S(F0) − N4(F1)', 'd: S(F0) - N4(F1)'), ('S(F0) − CG(F0)（CL253 的描述量，复现）', 'd: S(F0) - CG(F0)')]
    for nm, key in plist:
        w(row(nm, [q(tree(col)['pairs'][key]['1_U']) for col in COLS]))
    w('\n保留比例（三系统平均的增量之比）：S_rand58 %s；便宜版 %s。各臂对 C-med 的增量见 1.3。\n\n' % (
        'NA' if r63['S_rand58_retention']['value'] is None else f3(r63['S_rand58_retention']['value']),
        'NA' if r63['S+cheap_retention']['value'] is None else f3(r63['S+cheap_retention']['value'])))
    cn = R['counts']
    w('### 2.6 计数\n\n')
    w('- S_donor：供体池为空（不出手）的可替换窗口 %d 个。\n' % cn['S_donor_empty_pool_windows'])
    w('- S_perm：同折同速度层的列长为 1（不出手）的可替换窗口 %d 个。\n' % cn['S_perm_list_length_1_windows'])
    w('- S_rand58：子集大小最小 %d、最大 %d、平均 %.2f；子集等于全部替换（14 L_w ≤ 58）的窗口 %d 个。\n' % (
        cn['S_rand58_subset_size']['min'], cn['S_rand58_subset_size']['max'], cn['S_rand58_subset_size']['mean'], cn['S_rand58_windows_with_all_swaps']))
    w('- N1–N6 在外层评估中被强制不出手（门槛分数置为 NaN）的窗口数：\n\n| 臂 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|\n')
    for nm in ARMS:
        if nm.startswith('N'):
            w(row(NAME[nm], [str(CK['systems'][s]['N_forced_not_acting_outer_windows'][nm]) for s in S]))
    w('\n- N6：每个排除集有训练窗口的 P10 速度层数：%s。\n\n' % '；'.join('%s: %d–%d' % (s, CK['systems'][s]['N6_layers_per_exclusion_set']['min'],
                                                                         CK['systems'][s]['N6_layers_per_exclusion_set']['max']) for s in S))
    # ------------------------------------------------------------------ 3 per fold
    w('## 3. 每折选出的参数\n\n')
    w('### 3.1 选在网格两端的折数（3 个系统 × 5 个外层折 = 15 折）\n\n| 臂 | α = 0.1 | α = 1e7 | 其他网格端 |\n|---|---|---|---|\n')
    lab = {'s=150': 's = 150', 's=5': 's = 5', 'b=150': 'b = 150', 'lam=2.0': 'λ = 2.0', 'kappa=1.0': 'κ = 1.0', 'lam=10': 'λ = 10',
           'direction': '纯方向档', 'lam>=3_or_direction': 'λ ≥ 3 或纯方向档', 'lam=0': 'λ = 0'}
    for nm in ARMS:
        e = R['grid_end_counts'][nm]
        other = '；'.join('%s：%d' % (lab[k], v) for k, v in e.items() if k in lab)
        w(row(NAME[nm], [str(e['alpha=0.1']), str(e['alpha=1e7']), other or '—']))
    w('\n### 3.2 每折的选择\n\n每格依次为该外层折选出的参数；τ 为门槛（−∞ 表示全部出手，+∞ 表示全不出手），括号内为 P6 网格点编号。\n\n')

    def fmt(nm, c):
        arm = nm.split('|')[0]
        tau = '' if 'tau' not in c else '，τ %s (%s)' % (g(c['tau']) if not isinstance(c['tau'], (int, float)) else '%.4g' % c['tau'], c.get('grid'))
        if arm == 'C':
            return 'α %s，λ %s' % (g(c['alpha']), g(c['lam']))
        if arm in ('N1', 'N2', 'N3', 'N4'):
            return 'α %s，s %s%s' % (g(c['alpha']), g(c['p']), tau)
        if arm == 'N5':
            return 'α %s，λ %s，b %s%s' % (g(c['alpha']), g(c['lam']), g(c['b']), tau)
        if arm == 'N6':
            return 'α %s，κ %s%s' % (g(c['alpha']), g(c['p']), tau)
        return 'α %s，λ %s%s' % (g(c['alpha']), g(c['lam']), tau)
    for nm in ARMS:
        w('**%s**\n\n| 系统 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |\n|---|---|---|---|---|---|\n' % NAME[nm])
        for s in S:
            w(row(s, [fmt(nm, x['chosen']) for x in R['per_fold'][s][nm]]))
        w('\n')
    # ------------------------------------------------------------------ 4 regression
    w('## 4. 回归核对（规格第 1 节）\n\n')
    rg = CK['section1_regression']
    w('参照：%s。逐窗总收益逐位比较（`numpy.array_equal`）。\n\n| 列 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|\n' % rg['reference'])
    for c in ('baseline', 'C|F0', 'CG|F0', 'S|F0'):
        w(row('`B|total|%s`' % c, ['逐位相同' if rg['systems'][s]['total|%s_bitwise' % c] else '**不同**' for s in S]))
    w(row('G_c 对 CL244 `gain|C-med|P10`', ['逐位相同' if rg['systems'][s]['Gc_vs_CL244_gain|C-med|P10_bitwise'] else '不同' for s in S]))
    w(row('全部通过', ['是' if rg['systems'][s]['all_identical'] is True else '否' for s in S]))
    w('\n| 运行内核对 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|\n')
    w(row('重算收益与标签表 D 的最大差（mm）', ['%.3g' % CK['systems'][s]['max_abs_diff']['label_D'] for s in S]))
    w(row('选出的 (α, λ) 单独成网格、τ = −∞ 时 CG 逐窗等于 C', ['是' if CK['systems'][s]['B_single_alpha_lambda_tau_minus_inf_CG_equals_C'] else '否' for s in S]))
    w(row('三颗种子读出的真值逐字节相同', ['是' if CK['systems'][s]['truth_identical_to_first'] else '否' for s in S]))
    w(row('第一遍用时（s）', ['%.0f' % CK['systems'][s]['pass1_seconds'] for s in S]))
    w(row('第二遍用时（s）', ['%.0f' % CK['systems'][s]['pass2_seconds'] for s in S]))
    w(row('内存中保留的动作数 / Top-1 轨迹大小（GB）', ['%d / %.2f' % (CK['systems'][s]['actions_kept_in_memory'], CK['systems'][s]['kept_top1_gb']) for s in S]))
    w(row('常驻内存（GB）：第一遍后 / 第二遍后', ['%s / %s' % (f3(CK['systems'][s]['rss_gb_after_pass1'], nd=2), f3(CK['systems'][s]['rss_gb_after_pass2'], nd=2)) for s in S]))
    w('\n测试钩子（只用于本机合成数据测试）在本次运行中的状态：%s。\n\n' % ('全部关闭' if not any(CK['test_hooks'].values()) else '**有打开的钩子**'))
    w(open(tail, encoding='utf-8').read().rstrip('\n') + '\n')
    open(dst, 'w', encoding='utf-8', newline='\n').write(''.join(o))
    print('written', dst, len(''.join(o)))


if __name__ == '__main__':
    main()
