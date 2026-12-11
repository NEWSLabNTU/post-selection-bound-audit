"""Render the six CL155 result tables (CSV) as Markdown for REPORT_CL155.md (presentation only, no computation)."""
import csv
import json

OUT = 'results/out/'


def load(fn):
    with open(OUT + fn, encoding='utf-8') as f:
        return list(csv.DictReader(f))


T = {k: load(f) for k, f in ((1, 'T1_A1_good_action_width.csv'), (2, 'T2_A2_candidate_count.csv'),
                             (3, 'T3_A3_optimal_action.csv'), (4, 'T4_A4_cross_metric.csv'),
                             (5, 'T5_A5_concentration.csv'))}
T6 = load('T6_extreme_cases.csv')
with open(OUT + 'RUN_CHECKS.json', encoding='utf-8') as f:
    RC = json.load(f)


def g(t, item, stat, caliber=None, stratum='all', metric=None):
    h = [r for r in T[t] if r['item'] == item and r['stat'] == stat and r['stratum'] == stratum
         and (caliber is None or r['caliber'] == caliber) and (metric is None or r['metric'].startswith(metric))]
    assert len(h) == 1, (t, item, stat, caliber, stratum, metric, len(h))
    return h[0]


def n(x, nd=3):
    if x == '' or x is None:
        return '—'
    if isinstance(x, str) and '.' not in x and 'e' not in x:
        return '{:,}'.format(int(x))
    return ('{:,.%df}' % nd).format(float(x))


def gv(*a, nd=3, **k):
    return n(g(*a, **k)['value'], nd)


def wd(*a, **k):
    r = g(*a, **k)
    return '%s / %s' % ('{:,}'.format(int(r['n_windows'])), r['n_days'])


L = []
P = L.append
P('## 1. 对账（原派发第 7 节第 2 步）')
P('')
P('| 项 | 脚本 | 目标 | 差 |')
P('|---|---|---|---|')
rc = RC['reconcile']
for key, name in (('H_bar_ii', 'H̄（口径 (ii)）'),
                  ('Gdel_plus_Gfill', '分析三：G_del(o\\*) 均值 + G_fill(o\\*, i\\*) 均值 = H̄'),
                  ('A4_diag_top1', '分析四：Top-1 行 Top-1 列 = H̄'),
                  ('A4_diag_pw', '分析四：概率加权 ADE 对角元 = CL152 的 H̄（概率加权 ADE）'),
                  ('A4_diag_min', '分析四：minADE@6 对角元 = CL152 的 H̄（minADE@6）'),
                  ('sum_c_w_H', '分析五：Σ c_w = H̄')):
    P('| %s | %r | %r | %.3g |' % (name, rc[key]['script'], rc[key]['target'], rc[key]['abs_diff']))
P('')
ck = RC['checks']
P('附加核对（都通过）：')
P('')
P('- 分析五对 W 的 Σ c_w = W̄，差 %.3g。' % rc['sum_c_w_W']['abs_diff'])
P('- 重算的 Top-1 ADE 与 `actions.csv` 逐动作比对（1,688,922 个动作），最大差 %.3g mm。' % ck['max_abs_dJ_top1_mm'])
P('- 存储概率的 \\|Σp − 1\\| 最大为 %.3g。' % ck['max_abs_psum_minus_1'])
P('- 逐窗 H_w 与 CL151 `windows.csv` 比对，最大差 %.3g mm。' % ck['windows_csv_max_abs_dH_mm'])
P('- 逐窗 H、W、两个次要指标下的 H 和边界替换的 D 与 CL152 `window_quantities.csv` 比对，最大差 %.3g mm，'
  '不一致的窗口 %d 个。' % (ck['cl152_max_abs_diff_mm'], ck['cl152_mismatch_windows']))
P('')
P('## 2. 六张表（事后探索）')
P('')
P('**通用表注**')
P('')
P('- 指标：Top-1 ADE 是主指标，用于分析一、二、三、五与极端个案；分析四另用概率加权 ADE 与 minADE@6。')
P('- 聚合：窗口 → recording → vehicle-day 的三级聚合，日等权，只在该量有定义的窗口上做。"窗口 / 日"是有定义的窗口数与天数。')
P('- 口径：(i) 只用 L_w ≥ 1 的 2,455 个支撑窗口；(ii) 用全部 2,915 个窗口，L_w = 0 的窗口记 0。')
P('- 窗口分布与分位数用 `numpy.quantile` 线性插值；并列取账本顺序最靠前者。')
P('- 下表只列到 3 或 6 位小数，全精度值见各 CSV。')
P('')
P('### 表 1（事后探索）分析一：好动作有多宽 `T1_A1_good_action_width.csv`')
P('')
P('日等权均值，口径 (i)：')
P('')
P('| 量 | 值 | 窗口 / 日 |')
P('|---|---|---|')
for f, nd in (('f_pos', 6), ('f_neg', 6), ('f_mid', 6), ('gap', 3), ('q10', 3), ('q50', 3), ('q90', 3), ('q99', 3)):
    P('| %s | %s | %s |' % (f, gv(1, f, 'day-equal mean', nd=nd), wd(1, f, 'day-equal mean')))
for f, nd in (('f_90', 6), ('f_50', 6), ('n_90', 3), ('n_50', 3), ('rel_gap', 6)):
    P('| %s（只在 H_w > m 的窗口） | %s | %s |' % (f, gv(1, f, 'day-equal mean', nd=nd), wd(1, f, 'day-equal mean')))
P('')
P('窗口分布（窗口等权）：')
P('')
P('| 量 | 最小值 | Q1 | 中位数 | Q3 | 最大值 | 窗口 / 日 |')
P('|---|---|---|---|---|---|---|')
for f, nd in (('f_pos', 6), ('f_neg', 6), ('gap', 6), ('f_90', 6), ('n_90', 0), ('rel_gap', 6)):
    it = f + ' distribution'
    vals = [gv(1, it, s, nd=nd) for s in ('min', 'Q1', 'median', 'Q3', 'max')]
    P('| %s | %s | %s |' % (f, ' | '.join(vals), wd(1, it, 'min')))
P('')
P('H_w > m 的窗口数与份额：')
P('')
P('| 口径 | 窗口数 | 窗口数之比 | 日等权均值 | 分母窗口 / 日 |')
P('|---|---|---|---|---|')
for cal in ('(i)', '(ii)'):
    P('| %s | %s | %s | %s | %s |' % (cal, gv(1, 'H_w > m', 'count', cal),
                                     gv(1, 'H_w > m', 'share (window count ratio)', cal, nd=6),
                                     gv(1, 'H_w > m', 'share (day-equal mean of 0/1 indicator)', cal, nd=6),
                                     wd(1, 'H_w > m', 'count', cal)))
P('')
P('另报：H_w ≤ m 的支撑窗口 %s 个；f_pos = 0 的支撑窗口 %s 个。'
  % (gv(1, 'support windows with H_w <= m', 'count'), gv(1, 'support windows with f_pos = 0', 'count')))
P('')
P('### 表 2（事后探索）分析二：控制候选个数 `T2_A2_candidate_count.csv`')
P('')
P('- 每个窗口、每个 n 抽 200 次取平均。')
P('- 随机数：`Generator(PCG64(SeedSequence([20261113, 155, 窗口序号, n])))`。')
P('- 241 上的版本：numpy %s，Python %s。' % (RC['numpy_version'], RC['python_version'].split()[0]))
P('- 日等权均值，口径 (i)。')
P('')
P('| n | 各自支撑（L_w ≥ n）窗口 / 日 | H^(n) | W^(n) | 共同支撑（L_w ≥ 32）窗口 / 日 | H^(n) | W^(n) |')
P('|---|---|---|---|---|---|---|')
for k in (1, 2, 4, 8, 16, 32):
    s = 'n=%d' % k
    P('| %d | %s | %s | %s | %s | %s | %s |' % (
        k, wd(2, 'own support (L_w >= n): H^(n)', 'day-equal mean', stratum=s),
        gv(2, 'own support (L_w >= n): H^(n)', 'day-equal mean', stratum=s),
        gv(2, 'own support (L_w >= n): W^(n)', 'day-equal mean', stratum=s),
        wd(2, 'common support (L_w >= 32): H^(n)', 'day-equal mean', stratum=s),
        gv(2, 'common support (L_w >= 32): H^(n)', 'day-equal mean', stratum=s),
        gv(2, 'common support (L_w >= 32): W^(n)', 'day-equal mean', stratum=s)))
P('| 全部候选 | | | | %s | %s | %s |' % (
    wd(2, 'common support (L_w >= 32): H with all candidates', 'day-equal mean', stratum='all candidates'),
    gv(2, 'common support (L_w >= 32): H with all candidates', 'day-equal mean', stratum='all candidates'),
    gv(2, 'common support (L_w >= 32): W with all candidates', 'day-equal mean', stratum='all candidates')))
P('')
c1 = g(2, 'S0 loss tertile cut points on the common support', 'c1')['value']
c2 = g(2, 'S0 loss tertile cut points on the common support', 'c2')['value']
P('共同支撑按 S0 Top-1 ADE 的三分位分层。切点 c1 = %s mm、c2 = %s mm，由 `numpy.quantile` 线性插值取 1/3 与 2/3；'
  '各层左闭右开。' % (n(c1, 4), n(c2, 4)))
P('')
P('| 层 | 窗口 / 日 | n | H^(n) | W^(n) |')
P('|---|---|---|---|---|')
for name, lab in (('S0 < c1', 'S0 < c1'), ('c1 <= S0 < c2', 'c1 ≤ S0 < c2'), ('S0 >= c2', 'S0 ≥ c2')):
    r = g(2, 'S0 tertile layer', 'windows', stratum=name)
    w = '%s / %s' % (r['value'], r['n_days'])
    for k in (1, 2, 4, 8, 16, 32):
        s = '%s; n=%d' % (name, k)
        P('| %s | %s | %d | %s | %s |' % (lab if k == 1 else '', w if k == 1 else '', k,
                                          gv(2, 'S0 tertile layer: H^(n)', 'day-equal mean', stratum=s),
                                          gv(2, 'S0 tertile layer: W^(n)', 'day-equal mean', stratum=s)))
    P('| | | 全部候选 | %s | %s |' % (gv(2, 'S0 tertile layer: H with all candidates', 'day-equal mean', stratum=name),
                                      gv(2, 'S0 tertile layer: W with all candidates', 'day-equal mean', stratum=name)))
P('')
P('### 表 3（事后探索）分析三：拆解最优动作 `T3_A3_optimal_action.csv`')
P('')
P('| 量 | 口径 | 值 | 窗口 / 日 |')
P('|---|---|---|---|')
P('| H̄ | (ii) | %s | %s |' % (gv(3, 'H-bar', 'day-equal mean'), wd(3, 'H-bar', 'day-equal mean')))
P('| G_del(o\\*) 的日等权均值 | (ii) | %s | %s |' % (gv(3, 'G_del(o*)', 'day-equal mean'), wd(3, 'G_del(o*)', 'day-equal mean')))
P('| G_fill(o\\*, i\\*) 的日等权均值 | (ii) | %s | %s |' % (gv(3, 'G_fill(o*, i*)', 'day-equal mean'),
                                                         wd(3, 'G_fill(o*, i*)', 'day-equal mean')))
for item, lab in (('R_w (best row mean)', 'R_w（最好的行均值）'), ('C_w (best column mean)', 'C_w（最好的列均值）')):
    for cal in ('(ii)', '(i)'):
        P('| %s | %s | %s | %s |' % (lab, cal, gv(3, item, 'day-equal mean', cal), wd(3, item, 'day-equal mean', cal)))
P('| R̄ ÷ H̄（均值之比） | (ii) | %s | |' % gv(3, 'R-bar / H-bar', 'ratio of means', nd=6))
P('| C̄ ÷ H̄（均值之比） | (ii) | %s | |' % gv(3, 'C-bar / H-bar', 'ratio of means', nd=6))
P('| 最优动作所在行的均值：D(o\\*, i) 对 i 取平均（不截到 0） | (i)，H_w > 0 的窗口 | %s | %s |'
  % (gv(3, 'mean of D(o*, i) over i (row of a*)', 'day-equal mean'), wd(3, 'mean of D(o*, i) over i (row of a*)', 'day-equal mean')))
P('| 最优动作所在列的均值：D(o, i\\*) 对 o 取平均（不截到 0） | (i)，H_w > 0 的窗口 | %s | %s |'
  % (gv(3, 'mean of D(o, i*) over o (column of a*)', 'day-equal mean'),
     wd(3, 'mean of D(o, i*) over o (column of a*)', 'day-equal mean')))
P('')
P('按 (G_del(o\\*) 的符号, G_fill(o\\*, i\\*) 的符号) 分四类，只对 H_w > 0 的 2,454 个窗口：')
P('')
P('| 类 | 窗口数 | 对 H̄ 的贡献（口径 (ii)） | 占 H̄ 的比例 |')
P('|---|---|---|---|')
for cls, name, lab in (('++', 'G_del > 0, G_fill > 0', 'G_del > 0，G_fill > 0'),
                       ('+-', 'G_del > 0, G_fill <= 0', 'G_del > 0，G_fill ≤ 0'),
                       ('-+', 'G_del <= 0, G_fill > 0', 'G_del ≤ 0，G_fill > 0'),
                       ('--', 'G_del <= 0, G_fill <= 0', 'G_del ≤ 0，G_fill ≤ 0')):
    it = 'class ' + name
    P('| %s | %s | %s | %s |' % (lab, gv(3, it, 'windows (among H_w > 0)', stratum=cls),
                                 gv(3, it, 'contribution to H-bar (day-equal mean, others 0)', stratum=cls),
                                 gv(3, it, 'share of H-bar', stratum=cls, nd=6)))
it = 'o* is the slot with the largest deletion gain'
P('')
P('o\\* 就是删除收益最大的槽位（14 个删除中取最大者，不论正负，并列取槽位号小的）：')
P('')
P('- 窗口数 %s，分母是 H_w > 0 的 %s 个窗口、%s 天。' % (gv(3, it, 'count'), '{:,}'.format(int(g(3, it, 'count')['n_windows'])),
                                         g(3, it, 'count')['n_days']))
P('- 窗口数之比 %s；0/1 指示量的日等权均值 %s。' % (gv(3, it, 'share (window count ratio)', nd=6),
                                     gv(3, it, 'share (day-equal mean of 0/1 indicator)', nd=6)))
P('')
P('### 表 4（事后探索）分析四：同一批动作在三个指标下的收益 `T4_A4_cross_metric.csv`')
P('')
P('- 每格是日等权均值（口径 (ii)，弃权记 0），括号内是该指标下收益 < 0 的窗口数（弃权不计）。')
P('- 范围：全部 2,915 个窗口、40 天。')
P('')
P('| 行（选动作的方式） | Top-1 ADE | 概率加权 ADE | minADE@6 | 没有弃权的窗口数 |')
P('|---|---|---|---|---|')
for item, lab in (('best swap under Top-1 ADE', 'Top-1 ADE 下的最优替换'),
                  ('best swap under prob-weighted ADE', '概率加权 ADE 下的最优替换'),
                  ('best swap under minADE@6', 'minADE@6 下的最优替换'),
                  ('best same-mode swap (Top-1 ADE)', 'Top-1 下同模态的最优替换'),
                  ('best policy-legal deletion (Top-1 ADE)', 'Top-1 下策略合法删除的最优删除')):
    cells = ['%s（%s）' % (gv(4, item, 'day-equal mean', metric=m), gv(4, item, 'windows with gain < 0', metric=m))
             for m in ('Top-1', 'prob', 'minADE')]
    P('| %s | %s | %s |' % (lab, ' | '.join(cells), gv(4, item, 'windows without abstention')))
P('')
P('### 表 5（事后探索）分析五：集中度 `T5_A5_concentration.csv`')
P('')
P('| 量 | H | W |')
P('|---|---|---|')
P('| Σ c_w（c_w = ω_w × 该量） | %s | %s |' % (gv(5, 'H: sum of c_w = omega_w * H_w', 'value'),
                                            gv(5, 'W: sum of c_w = omega_w * W_w', 'value')))
for p, k in (('1', 30), ('5', 146), ('10', 292), ('25', 729)):
    h = g(5, 'H: share of H-bar from the top %s%% windows by c_w' % p, 'share')
    w = g(5, 'W: share of W-bar from the top %s%% windows by c_w' % p, 'share')
    P('| 按 c_w 排序前 %s%% 的窗口（%d 个）所占份额（括号内为这些窗口所在天数） | %s（%s 天） | %s（%s 天） |'
      % (p, k, n(h['value'], 6), h['n_days'], n(w['value'], 6), w['n_days']))
P('| 累计到均值的 50%% 所需的窗口数 | %s | %s |' % (gv(5, 'H: windows needed to reach 50% of H-bar', 'count'),
                                            gv(5, 'W: windows needed to reach 50% of W-bar', 'count')))
for s, lab in (('min', '最小值'), ('Q1', 'Q1'), ('median', '中位数'), ('Q3', 'Q3'), ('max', '最大值')):
    P('| 40 天的日均值：%s | %s | %s |' % (lab, gv(5, 'H: day means', s), gv(5, 'W: day means', s)))
P('| 日均值最大的 5 天所占份额 | %s | %s |' % (
    gv(5, 'H: share of H-bar from the 5 days with the largest day mean', 'share', nd=6),
    gv(5, 'W: share of W-bar from the 5 days with the largest day mean', 'share', nd=6)))
P('| 逐一去掉一天后重算的均值：最小值 | %s | %s |' % (gv(5, 'H: leave-one-day-out H-bar', 'min'), gv(5, 'W: leave-one-day-out W-bar', 'min')))
P('| 逐一去掉一天后重算的均值：最大值 | %s | %s |' % (gv(5, 'H: leave-one-day-out H-bar', 'max'), gv(5, 'W: leave-one-day-out W-bar', 'max')))
P('')
P('### 表 6（事后探索）极端个案核查 `T6_extreme_cases.csv`')
P('')
P('- 三组各 20 行，只列表，不剔除任何数据。')
P('- 单位：J 与 G 为 mm，距离为 m。')
P('- "o 历史 / i 历史"列依次是：21 帧中有效的帧数 / 锚点帧是否有效 / 锚点帧到 ego 的距离；锚点帧无效时距离记"—"。')
P('- 三项合法性核对（i 不在 S0 的 14 个对象里；i 在合法候选集合里；o 的槽位被占用）在 60 行中全部成立，"核对"列记为 3/3。')
for grp, lab in (('largest H_w: optimal swap', 'H_w 最大的 20 个窗口：最优替换（排序值 = H_w）'),
                 ('largest W_w: worst swap', 'W_w 最大的 20 个窗口：最坏替换（排序值 = W_w）'),
                 ('largest |D(b_w)|: boundary swap', '边界替换 |D| 最大的 20 个窗口：边界替换（在 i 能确定的 2,349 个窗口里取；排序值 = |D|）')):
    P('')
    P('**%s**' % lab)
    P('')
    P('| # | window_id | 排序值 | L_w | n_occ | v0 (m/s) | o 槽位 | o ID | i ID | J(S0) | J(a) | 切换 | G_del | G_fill | o 历史 | i 历史 | 核对 |')
    P('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for r in [x for x in T6 if x['group'] == grp]:
        oh = '%s / %s / %s' % (r['o_hist_valid_frames'], r['o_anchor_valid'], n(r['o_anchor_dist_m'], 2))
        ih = '%s / %s / %s' % (r['i_hist_valid_frames'], r['i_anchor_valid'], n(r['i_anchor_dist_m'], 2))
        ok = int(r['check_i_not_in_S0']) + int(r['check_i_in_candidates']) + int(r['check_o_slot_occupied'])
        P('| %s | `%s` | %s | %s | %s | %s | %s | `%s` | `%s` | %s | %s | %s | %s | %s | %s | %s | %d/3 |' % (
            r['rank'], r['window_id'], n(r['rank_value']), r['L_w'], r['n_occ'], n(r['v0_mps'], 2), r['o_slot'],
            r['o_id'], r['i_id'], n(r['J_S0_mm']), n(r['J_a_mm']), r['top1_switch'], n(r['G_del_mm']),
            n(r['G_fill_mm']), oh, ih, ok))
with open('report_tables.md', 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(L) + '\n')
print(len(L))
