"""Builds the tables of REPORT_CL253.md from the fetched SUMMARY.json / RUN_CHECKS.json (numbers only, no reading).
usage: python make_report_cl253.py OUT_DIR HEAD.md TAIL.md REPORT.md"""
import json
import math
import os
import sys

S = ('20261006', '20261007', '20261008')
COLS = ('average',) + S
HEAD = '| 量 | 三系统平均 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|\n'
STATE = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'ding': '丁', 'wu': '戊', None: '无法归类'}
TAUS = ('100', '150', '200', '250', '300', '350', '400', '450')
BINS = ('[100,150)', '[150,200)', '[200,250)', '[250,300)', '[300,350)', '[350,400)', '[400,450)', '[450,∞)')
A3Q = ('0.01', '0.02', '0.05', '0.1', '0.2', '0.5', '1')
A3B = ('0.25', '0.5', '1')
CQ = ('0.02', '0.05', '0.1', '0.2')
C2S = ('1_g_nat', '2_g_sw', '3_f', '4_rank_g_nat_plus_rank_g_sw', '5_rank_g_nat_plus_rank_f')
C2N = {'1_g_nat': '1 g_nat', '2_g_sw': '2 g_sw', '3_f': '3 f', '4_rank_g_nat_plus_rank_g_sw': '4 rank(g_nat)+rank(g_sw)',
       '5_rank_g_nat_plus_rank_f': '5 rank(g_nat)+rank(f)'}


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


def cnt(x):
    x = num(x)
    if x is None or not math.isfinite(x):
        return '—'
    return '%d' % x if abs(x - round(x)) < 1e-9 else '%.1f' % x


def q(d, sign=True):
    """mean quantity with band"""
    if d is None:
        return '—'
    v = f3(d.get('value'), sign)
    b = d.get('band')
    if not b:
        return v
    if not b.get('usable'):
        return v + '（带不可用）'
    return '%s [%s, %s]' % (v, f3(b['low'], sign), f3(b['high'], sign))


def val(d):
    return None if d is None else d.get('value')


def get(R, col):
    return R['average'] if col == 'average' else R['systems'][col]


def row(name, cells):
    return '| %s | %s |\n' % (name, ' | '.join(cells))


def main():
    out_dir, head, tail, dst = sys.argv[1:5]
    R = json.load(open(os.path.join(out_dir, 'SUMMARY.json'), encoding='utf-8'))
    CK = json.load(open(os.path.join(out_dir, 'RUN_CHECKS.json'), encoding='utf-8'))
    meta, R = R['meta'], R['results']
    rd = R['readings']
    delta = rd['delta_mm']
    o = []
    w = o.append
    w(open(head, encoding='utf-8').read().rstrip('\n') + '\n\n')
    # ------------------------------------------------------------------ 1 summary
    w('## 1. 摘要表\n\n')
    w('Δ = %.5f mm。带为名义 98.75%% 日级带。全部窗口 %d 个，可替换窗口 %d 个。状态按规格 6.1 的表：甲（带下端 > 0，点值 ≥ Δ）、乙（带下端 > 0，点值 < Δ，带上端 ≥ Δ）、丙（带下端 > 0，带上端 < Δ）、丁（带下端 ≤ 0，带上端 < Δ）、戊（带下端 ≤ 0，带上端 ≥ Δ）。主判定只用三系统平均；各系统一列只作描述。\n\n'
      % (delta, meta['n_windows'], meta['n_replaceable']))
    w('### 1.1 终点 E1–E5 与 E_H7（mm）\n\n')
    w('| 终点 | 定义 | 三系统平均 | 状态 | 20261006 | 状态 | 20261007 | 状态 | 20261008 | 状态 |\n|---|---|---|---|---|---|---|---|---|---|\n')
    defs = {'E1': 'S(F3) − S(F1)', 'E2': 'CG(F3) − CG(F1)', 'E3': 'V − G，q = 0.05', 'E4': '分数 5 − 分数 1，q = 0.05',
            'E5': '分数 4 − 分数 1，q = 0.05', 'E_H7': 'A3：全部窗口、q = 0.05、β = 0.5，对 C-med 的增量'}

    def ep(e):
        if e['low'] is None:
            return '%s（带不可用）' % f3(e['value'], True)
        return '%s [%s, %s]' % (f3(e['value'], True), f3(e['low'], True), f3(e['high'], True))
    for k in ('E1', 'E2', 'E3', 'E4', 'E5', 'E_H7'):
        e = rd['endpoints_three_system_average'][k]
        cells = [defs[k], ep(e), STATE[e['state']]]
        for s in S:
            es = rd['endpoints_per_system_descriptive'][s][k]
            cells += [ep(es), STATE[es['state']]]
        w(row(k, cells))
    ov = {'reopen': '至少一个终点为甲或乙', 'closed': '五个终点全部为丙或丁', 'undetermined': '没有终点为甲或乙，且至少一个终点为戊', None: '有终点无法归类'}
    w('\nE1–E5 的三系统平均状态对应规格 6.1 三个条件中的：**%s**。\n\n' % ov[rd['6.1_overall']])
    # A1 criteria
    c = rd['6.2_A1']
    w('### 1.2 A1 的四项判据（三系统平均）\n\n| 项 | 数值 | 门槛 | 是否满足 |\n|---|---|---|---|\n')
    c1 = c['1_spearman_bin_mean_gain_vs_bin_index']
    w('| 1. 8 个分数箱的平均收益与箱序号的 Spearman 相关 | %s%s | ≥ 0.7 | %s |\n' % (
        f3(c1['value']), '（有箱在三个系统中都为空）' if c1['any_bin_empty_in_all_systems'] else '', '是' if c1['met'] else '否'))
    c2 = c['2_win_rate_tau200_mean_of_systems']
    w('| 2. τ = 200 出手窗口的胜率（三个系统各自胜率的平均） | %s（各系统 %s） | ≥ 60%% | %s |\n' % (
        pct(c2['value']), '、'.join(pct(x) for x in c2['per_system']), '是' if c2['met'] else '否'))
    c3 = c['3_taus_with_positive_increment_per_system']
    w('| 3. 8 个 τ 中增量为正的个数（各系统） | %s | 每个系统 ≥ 6 | %s |\n' % ('、'.join('%s: %d' % (s, c3['value'][s]) for s in S), '是' if c3['met'] else '否'))
    c4 = c['4_mean_pairwise_jaccard_tau200']
    w('| 4. τ = 200 时三对 Jaccard 的平均 | %s | ≥ 0.25 | %s |\n' % (f3(c4['value']), '是' if c4['met'] else '否'))
    rdg = {'held': '满足 3 项或 4 项', 'not_held': '满足 0 项或 1 项', 'undetermined': '满足 2 项'}
    w('\n满足 %d 项（规格 6.2 的分档：%s）。箱均值（三系统中该箱非空的系统的箱均值的平均，mm）：%s。\n\n' % (
        c['n_met'], rdg[c['reading']], '、'.join(f3(x, True) for x in c1['bin_means'])))
    # A2 summary
    w('### 1.3 A2：真实增量、安慰剂增量与超额（三系统平均，mm）\n\n| 对象 | 真实增量 | 安慰剂增量 | 超额 D = 真实 − 安慰剂 | 安慰剂 ÷ 真实 | 规格 6.2 的分档 |\n|---|---|---|---|---|---|\n')
    a2n = {'i_CL248_CG(F1)': '(i) CL248 的 CG(F1) 臂（每折 λ*、τ*）', 'ii_tau200_lam1': '(ii) τ = 200，λ = 1', 'ii_tau300_lam1': '(ii) τ = 300，λ = 1'}
    a2r = {'window_specific_component': '带下端 > 0', 'shared_direction_explains': '带下端 ≤ 0 且带上端 ≥ 0', 'below_donor_placebo': '带上端 < 0', None: '带不可用'}
    for k in a2n:
        a = R['average']['A']['A2'][k]
        w(row(a2n[k], [q(a['real_increment']), q(a['placebo_increment']), q(a['excess_real_minus_placebo']),
                       f3(val(a['real_increment']) and num(val(a['placebo_increment'])) / num(val(a['real_increment']))),
                       a2r[rd['6.2_A2'][k]['reading']]]))
    w('\n“安慰剂 ÷ 真实”为三系统平均的安慰剂增量除以三系统平均的真实增量；各系统的比值见 2.2。\n\n')
    # D summary
    w('### 1.4 D：H̄_nat 的安慰剂比值\n\n| 总体 | 安慰剂 | H̄_nat（mm） | H̄′_nat（mm） | 比值（均值之比） | 比值（各系统比值的平均） | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|---|---|---|---|\n')
    pn = {'donor': '供体', 'sign': '反号', 'rot': '旋转'}
    for pop, popn in (('all', '全部窗口'), ('replaceable', '可替换窗口')):
        for p in ('donor', 'sign', 'rot'):
            a = R['average']['D'][pop]
            w(row(popn, [pn[p], f3(val(a['H_nat'])), f3(val(a['Hp_nat_' + p])), f3(a['rho_nat_%s_ratio_of_means' % p]),
                         f3(a['rho_nat_%s_mean_of_ratios' % p])] + [f3(R['systems'][s]['D'][pop]['rho_nat_' + p]) for s in S]))
    c240 = R['D_CL240_swap_ratios']
    w('\nCL240 已有的换对象动作集比值（取自 CL240 `SUMMARY.json`）：\n\n| 安慰剂 | 均值之比 | 各系统比值的平均 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|---|---|\n')
    for p in ('donor', 'sign', 'rot'):
        w(row(pn[p], [f3(c240['three_seed'].get('rho_H_%s_ratio_of_means' % p)), f3(c240['three_seed'].get('rho_H_%s_mean_of_ratios' % p))] +
              [f3(c240['per_seed'][s]['rho_H_' + p]) for s in S]))
    r64 = rd['6.4']
    w('\n规格 6.4 的门槛：供体比值 ρ_nat ≥ 0.5。全部窗口 ρ_nat = %s（%s）；可替换窗口 ρ_nat = %s（%s）。审查方事先写下的预测区间为 0.6–0.9。\n\n' % (
        f3(r64['all']['rho_nat_donor_ratio_of_means']), '≥ 0.5' if r64['all']['ge_0.5'] else '< 0.5',
        f3(r64['replaceable']['rho_nat_donor_ratio_of_means']), '≥ 0.5' if r64['replaceable']['ge_0.5'] else '< 0.5'))
    r63 = rd['6.3']
    w('### 1.5 规格 6.3 的描述量\n\n修复调参下 S(F0) − CG(F0)（三系统平均）：%s [%s, %s] mm（%s）。\n\n' % (
        f3(r63['S(F0)-CG(F0)'], True), f3(r63['low'], True), f3(r63['high'], True),
        '带不可用' if r63['low'] is None else ('带下端 > 0' if num(r63['low']) > 0 else '带下端 ≤ 0')))
    # ------------------------------------------------------------------ 2 full tables
    w('## 2. 完整表\n\n')
    w('### 2.1 A1：门槛扫描（λ = 1，在 s_w > τ 的可替换窗口上减 p_w）\n\n')
    for col in COLS:
        A = get(R, col)['A']['A1']
        w('**%s**\n\n| τ（mm） | 出手窗口 | 涉及天数 | 出手率（占全部窗口） | 出手率（占可替换） | 对 C-med 的增量（mm） | 出手窗口平均收益（mm） | 胜率 | 收益 > Δ | 收益 < −Δ | 去掉最大 1 天 | 去掉最大 3 天 |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n'
          % ('三系统平均' if col == 'average' else col))
        for t in TAUS:
            b = A['tau'][t]
            w(row(t, [cnt(b['acted']), cnt(b['days']), pct(val(b['rate_of_all_windows'])), pct(val(b['rate_of_replaceable'])), q(b['increment_over_Cmed']),
                      f3(val(b['mean_gain_on_acted']), True), pct(val(b['win_rate_on_acted'])), pct(val(b['share_gain_gt_Delta'])),
                      pct(val(b['share_gain_lt_minus_Delta'])), f3(val(b['increment_without_top1_days']), True), f3(val(b['increment_without_top3_days']), True)]))
        w('\n')
    w('三系统平均一栏的计数、比例与“去掉最大 k 天”是三个系统各自数值的算术平均（每个系统去掉自己的最大 k 天）。\n\n')
    w('三个系统两两之间出手窗口集合的 Jaccard 系数：\n\n| τ（mm） | 06–07 | 06–08 | 07–08 | 平均 |\n|---|---|---|---|---|\n')
    J = R['jaccard_between_systems']
    for t in TAUS:
        j = J['A1'][t]
        w(row(t, [f3(j['20261006_20261007']), f3(j['20261006_20261008']), f3(j['20261007_20261008']), f3(j['mean'])]))
    w('\n按分数分箱（可替换窗口；窗口数 / 窗口等权平均收益 mm / 胜率）：\n\n| 分数箱（mm） | 20261006 | 20261007 | 20261008 | 箱均值的平均（判据 1 所用） |\n|---|---|---|---|---|\n')
    for bi, bn in enumerate(BINS):
        cells = []
        for s in S:
            b = R['systems'][s]['A']['A1']['bins'][str(bi)]
            cells.append('%s / %s / %s' % (cnt(b['windows']), f3(val(b['mean_gain']), True), pct(val(b['win_rate']))))
        cells.append(f3(c1['bin_means'][bi], True))
        w(row(bn, cells))
    w('\n### 2.2 A2：固定门槛的跨天供体超额（mm）\n\n')
    for k in a2n:
        w('**%s**\n\n' % a2n[k] + HEAD)
        for lab_, key in (('出手窗口', 'acted'), ('其中有供体池', 'acted_with_pool'), ('其中供体池为空（不进入合计）', 'acted_pool_empty')):
            w(row(lab_, [cnt(get(R, c_)['A']['A2'][k][key]) for c_ in COLS]))
        for lab_, key in (('真实增量', 'real_increment'), ('安慰剂增量', 'placebo_increment'), ('超额 D', 'excess_real_minus_placebo')):
            w(row(lab_, [q(get(R, c_)['A']['A2'][k][key]) for c_ in COLS]))
        w(row('安慰剂 ÷ 真实', [f3(num(val(R['average']['A']['A2'][k]['placebo_increment'])) / num(val(R['average']['A']['A2'][k]['real_increment']))
                                if num(val(R['average']['A']['A2'][k]['real_increment'])) else None)] +
              [f3(val(R['systems'][s]['A']['A2'][k]['placebo_over_real'])) for s in S]))
        w('\n')
    w('### 2.3 A3：不拟合的变体（预测改为 ŷ_c + β d_w；出手集合为总体内 g_nat 最大的 ⌈q·n⌉ 个窗口）\n\n')
    for pop, popn in (('all', '全部窗口'), ('replaceable', '可替换窗口')):
        for col in COLS:
            A = get(R, col)['A']['A3'][pop]
            w('**总体：%s；%s**（每格：对 C-med 的增量 mm [带]；出手窗口平均收益 mm；胜率）\n\n| q | 出手窗口 | β = 0.25 | β = 0.5 | β = 1.0 |\n|---|---|---|---|---|\n'
              % (popn, '三系统平均' if col == 'average' else col))
            for qq in A3Q:
                cells = [cnt(A['q=%s|beta=%s' % (qq, '0.5')]['acted'])]
                for bb in A3B:
                    b = A['q=%s|beta=%s' % (qq, bb)]
                    cells.append('%s；%s；%s' % (q(b['increment_over_Cmed']), f3(val(b['mean_gain_on_acted']), True), pct(val(b['win_rate_on_acted']))))
                w(row(qq, cells))
            w('\n')
    w('事先指定的一格（全部窗口、q = 0.05、β = 0.5）的附加量：\n\n' + HEAD)
    for lab_, key in (('去掉最大 1 天后的增量（mm）', 'increment_without_top1_days'), ('去掉最大 3 天后的增量（mm）', 'increment_without_top3_days')):
        w(row(lab_, [f3(val(get(R, c_)['A']['A3']['all']['q=0.05|beta=0.5'][key]), True) for c_ in COLS]))
    j = J['A3_EH7']
    w('\n该格三系统两两 Jaccard：06–07 %s，06–08 %s，07–08 %s，平均 %s。\n\n' % (
        f3(j['20261006_20261007']), f3(j['20261006_20261008']), f3(j['20261007_20261008']), f3(j['mean'])))
    # B
    w('### 2.4 B：修复调参后的三种用法（特征集 F0、F1、F3）\n\n')
    arms = ['%s|%s' % (u, fs) for fs in ('F0', 'F1', 'F3') for u in ('C', 'CG', 'S')]
    w('基线 C-med(P10) 的 U（mm）：' + '；'.join('%s %s' % ('三系统平均' if c_ == 'average' else c_, q(get(R, c_)['C-med|P10 (baseline)']['1_U_total'], False)) for c_ in COLS) + '。\n\n')
    for col in COLS:
        w('**%s**\n\n| 臂 | 总收益 U（mm） | 对 C-med 的增量（mm） | 出手率 | 出手中 D < 0 | < −Δ | > Δ | 出手窗口上预测均值 | 实现均值 | 预测 − 实现 | 每窗前向数（全部窗口均值 / 中位数） |\n|---|---|---|---|---|---|---|---|---|---|---|\n'
          % ('三系统平均' if col == 'average' else col))
        for a in arms:
            b = get(R, col)['B']['arms'][a]
            w(row(a.replace('|', '(') + ')', [q(b['1_U_total'], False), q(b['1_U_increment_over_Cmed']), pct(val(b['2_action_rate_count'])),
                                              pct(val(b['5_share_of_acted_D<0'])), pct(val(b['5_share_of_acted_D<-Delta'])), pct(val(b['5_share_of_acted_D>Delta'])),
                                              f3(val(b.get('9_pred_mean_acted'))), f3(val(b.get('9_real_mean_acted')), True), f3(val(b.get('9_pred_minus_real_acted')), True),
                                              '%s / %s' % (f3(b['forwards']['mean_all'], nd=1), f3(b['forwards']['median_all'], nd=1))]))
        w('\n')
    w('C 的出手率恒为可替换窗口比例；“出手窗口上预测均值”对 C / CG 是门槛分数 1000·mean_t|p_t|，对 S 是先验预测的收益 D̂。\n\n配对差（mm）：\n\n' + HEAD)
    for k in R['average']['B']['pairs']:
        w(row(k.replace('E1: ', '终点 E1 = ').replace('E2: ', '终点 E2 = ').replace('d: ', ''), [q(get(R, c_)['B']['pairs'][k]['1_U']) for c_ in COLS]))
    w('\n“CL248 X”指 CL248 真实运行（解耦调参，α 按预测误差选）的同名臂，逐窗总收益取自 CL248 的 `PER_WINDOW_TOTALS_s*.csv`。\n\n')
    # C
    w('### 2.5 C1：投票改选模态（V）对照概率差距改选（G）（总体：可替换窗口；mm）\n\n')
    for col in COLS:
        w('**%s**\n\n| q | 配额 Q | V 出手窗口 | V 对 C-med 的增量 | V 胜率 | G 出手窗口 | G 对 C-med 的增量 | G 胜率 | V 与 G 出手集合 Jaccard | V − G |\n|---|---|---|---|---|---|---|---|---|---|\n'
          % ('三系统平均' if col == 'average' else col))
        for qq in CQ:
            b = get(R, col)['C']['C1']['q=' + qq]
            w(row(qq, [cnt(b['quota']), cnt(b['V']['acted']), q(b['V']['increment_over_Cmed']), pct(val(b['V']['win_rate_on_acted'])),
                       cnt(b['G']['acted']), q(b['G']['increment_over_Cmed']), pct(val(b['G']['win_rate_on_acted'])),
                       f3(val(b['jaccard_V_G'])), q(b['V_minus_G'])]))
        w('\n')
    w('f_w > 0 的可替换窗口数：%s；f_w = 1 的可替换窗口数：%s。每窗前向数：V 为 1 + 14 L_w（可替换窗口均值 %s），G 为 1。\n\n' % (
        '、'.join('%s: %s' % (s, cnt(R['systems'][s]['C']['f_gt_0_windows'])) for s in S),
        '、'.join('%s: %s' % (s, cnt(R['systems'][s]['C']['f_eq_1_windows'])) for s in S),
        f3(R['systems'][S[0]]['C']['forwards_per_window']['V']['mean_replaceable'], nd=1)))
    w('### 2.6 C2：换对象的信号作为门槛（动作固定为 ŷ_c + 0.5 d_w；出手集合为可替换窗口中分数最大的 Q 个；mm）\n\n')
    for col in COLS:
        w('**%s**（每格：对 C-med 的增量 [带]；胜率；与分数 1 的配对差 [带]）\n\n| 分数 | q = 0.02 | q = 0.05 | q = 0.10 | q = 0.20 |\n|---|---|---|---|---|\n'
          % ('三系统平均' if col == 'average' else col))
        for sn in C2S:
            cells = []
            for qq in CQ:
                b = get(R, col)['C']['C2']['q=' + qq]
                x = '%s；%s' % (q(b['scores'][sn]['increment_over_Cmed']), pct(val(b['scores'][sn]['win_rate_on_acted'])))
                if sn in b['minus_score1']:
                    x += '；%s' % q(b['minus_score1'][sn])
                cells.append(x)
            w(row(C2N[sn], cells))
        w('\n')
    # D
    w('### 2.7 D：H̄_nat 的安慰剂真值（mm）\n\n')
    for pop, popn in (('all', '全部窗口'), ('replaceable', '可替换窗口（只在可替换窗口上取三级均值）')):
        w('**%s**\n\n' % popn + HEAD)
        w(row('H̄_nat', [q(get(R, c_)['D'][pop]['H_nat'], False) for c_ in COLS]))
        for p in ('donor', 'sign', 'rot'):
            w(row('H̄′_nat（%s）' % pn[p], [q(get(R, c_)['D'][pop]['Hp_nat_' + p], False) for c_ in COLS]))
            w(row('H̄_nat − H̄′_nat（%s）' % pn[p], [q(get(R, c_)['D'][pop]['diff_H_nat_minus_Hp_' + p]) for c_ in COLS]))
            w(row('比值（%s）' % pn[p], ['%s（均值之比）；%s（比值的平均）' % (f3(R['average']['D'][pop]['rho_nat_%s_ratio_of_means' % p]),
                                                                  f3(R['average']['D'][pop]['rho_nat_%s_mean_of_ratios' % p]))] +
                  [f3(R['systems'][s]['D'][pop]['rho_nat_' + p]) for s in S]))
        w(row('没有供体池的窗口数', [cnt(get(R, c_)['D'][pop]['n_windows_without_donor']) for c_ in COLS]))
        w('\n')
    # ------------------------------------------------------------------ 3 per fold
    w('## 3. 每折选出的 (α, λ, τ)\n\n每格依次为 α / λ / τ（mm；C 没有 τ）。τ = −inf 表示全部出手，+inf 表示不出手。\n\n')
    for s in S:
        w('**%s**\n\n| 臂 | 折 0 | 折 1 | 折 2 | 折 3 | 折 4 |\n|---|---|---|---|---|---|\n' % s)
        for fs in ('F0', 'F1', 'F3'):
            for u in ('C', 'CG', 'S'):
                cells = []
                for a in range(5):
                    ch = R['per_fold'][s]['B'][fs][a][u]
                    x = '%g / %g' % (ch['alpha'], ch['lam'])
                    if u != 'C':
                        t = ch['tau']
                        x += ' / %s' % (t if isinstance(t, str) else '%.3f' % t)
                    cells.append(x)
                w(row('%s(%s)' % (u, fs), cells))
        w('\n')
    w('选在网格两端的折数（3 个系统 × 5 折 = 15 个折）：\n\n| 臂 | α = 0.1 | α = 1e7 | λ = 2.0 | λ = 0（只有 C 的网格含 0） |\n|---|---|---|---|---|\n')
    for fs in ('F0', 'F1', 'F3'):
        for u in ('C', 'CG', 'S'):
            e = R['B_grid_end_counts']['%s|%s' % (u, fs)]
            w(row('%s(%s)' % (u, fs), [str(e['alpha=0.1']), str(e['alpha=1e7']), str(e['lam=2.0']), str(e['lam=0']) if u == 'C' else '—']))
    w('\nCL248 v1.1 模式（回归核对所用）下每折的选择（F1：α 按预测误差选 / C 的 λ / CG 的 λ、τ；S 的 λ、τ）：\n\n')
    for s in S:
        w('**%s**\n\n| 折 | α | C 的 λ | CG 的 λ / τ | S 的 λ / τ |\n|---|---|---|---|---|\n' % s)
        for a in range(5):
            d = R['per_fold'][s]['cl248mode|decoupled|F1'][a]
            sc = R['per_fold'][s]['cl248mode|decoupled|S|F1'][a]['chosen']

            def tt(t):
                return t if isinstance(t, str) else '%.3f' % t
            w(row(str(a), ['%g' % d['alpha'], '%g' % d['C_lam'], '%g / %s' % (d['CG_chosen']['lam'], tt(d['CG_chosen']['tau'])),
                           '%g / %s' % (sc['lam'], tt(sc['tau']))]))
        w('\n')
    # ------------------------------------------------------------------ 4 regression
    w('## 4. 规格第 1 节回归核对\n\n参照：%s。\n\n| 项 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|\n' % CK['section1_regression']['reference'])
    rg = CK['section1_regression']['systems']
    for k in sorted(rg[S[0]]):
        w(row('`%s`' % k.replace('|', '¦'), ['是' if rg[s][k] else '**否**' for s in S]))
    w('\n（表中 `¦` 代替列名里的竖线。）\n\n')
    w('运行内其他核对：\n\n| 项 | 20261006 | 20261007 | 20261008 |\n|---|---|---|---|\n')
    cs = CK['systems']
    w(row('`check_split` 返回', ['`%s`' % json.dumps(cs[s]['truth_gate'], ensure_ascii=False) for s in S]))
    w(row('三颗读出的真值与第一颗逐字节相同', ['是' if cs[s]['truth_identical_to_first'] else '否' for s in S]))
    w(row('重算收益与标签表 D 的最大差（mm）', ['%.3g' % cs[s]['max_abs_diff']['label_D'] for s in S]))
    w(row('B：选出的 (α, λ) 单独成网格且 τ = −∞ 时 CG 逐窗等于 C', ['是' if cs[s]['B_single_alpha_lambda_tau_minus_inf_CG_equals_C'] else '否' for s in S]))
    w(row('D：e′ = e 走安慰剂路径与 H_nat 不逐位相同的窗口数（最大差 mm）', ['%d（%.3g）' % (cs[s]['D_identity_e_prime_eq_e']['windows_not_bitwise'], cs[s]['D_identity_e_prime_eq_e']['max_abs_diff_mm']) for s in S]))
    w(row('D：没有供体池的窗口数', [str(cs[s]['D_donor_pool_empty_windows']) for s in S]))
    w(row('ẽ 空层回退次数', [str(cs[s]['etilde_empty_layer_fallbacks']) for s in S]))
    w(row('特征列数 F0 / F1 / F3', ['%d / %d / %d' % (cs[s]['n_features']['F0'], cs[s]['n_features']['F1'], cs[s]['n_features']['F3']) for s in S]))
    w(row('第二遍打分的先验数', [str(cs[s]['n_priors_scored']) for s in S]))
    w(row('第一遍 / 第二遍用时（s）', ['%s / %s' % (cs[s]['pass1_seconds'], cs[s]['pass2_seconds']) for s in S]))
    D = CK['D']
    w('\nD 部分与已有结果的核对：\n\n')
    h = D['H_nat_vs_CL247']
    if 'error' in h:
        w('- H̄_nat 对 CL247：比较出错 `%s`。\n' % h['error'])
    else:
        w('- H̄_nat 对 CL247 `SUMMARY.json`（%s）的 `H_nat` 与 `H_nat_on_replaceable_windows`（点值、带、窗口数，每个系统与三系统平均）：比较 %d 项，不相同 %d 项。\n' % (h['reference'], h['compared'], h['not_identical']))
    sw = D['swap_donor_bound_vs_CL240']
    if 'error' in sw:
        w('- 换对象动作集的供体安慰剂上界对 CL240：比较出错 `%s`。\n' % sw['error'])
    else:
        w('- 用同一批供体重算的换对象动作集供体安慰剂上界 H̄′（参照：%s）：\n\n| 项 | 本次 | 参照 | 逐位相同 |\n|---|---|---|---|\n' % sw['reference'])
        for k, v in sw['detail'].items():
            if isinstance(v, dict):
                w(row(k.replace('|', ' '), [repr(v['mine']), repr(v['reference']), '是' if v['bitwise'] else '**否**']))
        for k, v in sw['detail'].items():
            if not isinstance(v, dict):
                w(row(k.replace('|', ' '), [str(v), '0', '是' if v == 0 else '**否**']))
        w('\n')
    w('- e′ = e 走安慰剂路径与 H_nat 逐位相同（三个系统全部窗口）：%s。\n' % ('是' if D['identity_e_prime_eq_e_all_bitwise'] else '**否**'))
    w('- CL240 配置中的种子序号（`stream` 的第一个参数）：%s；第二个参数为窗口在 window_id 字节序中的序号。\n\n' % json.dumps(CK['cl240_seed_no']))
    w('运行元数据：开始 %s，结束 %s；numpy %s；规格 SHA `%s`。\n\n' % (meta['started'], meta['finished'], meta['numpy'], meta['spec_sha256']))
    w(open(tail, encoding='utf-8').read())
    with open(dst, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(o))
    print('written', dst, len(''.join(o)))


if __name__ == '__main__':
    main()
