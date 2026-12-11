"""CL169: lay out the CL155 / CL158 result CSVs as Markdown, with the table numbering, order and columns of REPORT_CL155
and REPORT_CL158 (presentation only, no computation; values rounded for display, CSVs keep full precision).

usage: python make_report_cl169.py OUT155 OUT158 LABEL > tables.md
  LABEL is appended to every table heading (e.g. "读法甲" or "读法乙").  Counts that REPORT_CL155/158 wrote as fixed
  text (H_w > 0 windows, W_w > 0 windows, boundary windows, legality rows) are read from the CSVs here.
"""
import csv
import json
import os
import sys


def load(d, fn):
    with open(os.path.join(d, fn), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def num(x, nd=3):
    if x == '' or x is None:
        return '—'
    if isinstance(x, str) and '.' not in x and 'e' not in x and 'inf' not in x and 'nan' not in x:
        return '{:,}'.format(int(x))
    v = float(x)
    s = ('{:,.%df}' % nd).format(v)
    return s.replace('-', '−') if s.startswith('-') else s


def num_ascii(x, nd=3):
    if x == '' or x is None:
        return '—'
    if isinstance(x, str) and '.' not in x and 'e' not in x:
        return '{:,}'.format(int(x))
    return ('{:,.%df}' % nd).format(float(x))


class Tab:
    def __init__(self, rows):
        self.rows = rows

    def g(self, item, stat, caliber=None, stratum='all', metric=None, metric_prefix=None):
        h = [r for r in self.rows if r['item'] == item and r['stat'] == stat
             and (stratum is None or r['stratum'] == stratum) and (caliber is None or r['caliber'] == caliber)
             and (metric is None or r['metric'] == metric) and (metric_prefix is None or r['metric'].startswith(metric_prefix))]
        if len(h) != 1:
            raise KeyError((item, stat, caliber, stratum, metric, metric_prefix, len(h)))
        return h[0]

    def v(self, *a, nd=3, **k):
        return num_ascii(self.g(*a, **k)['value'], nd)

    def wd(self, *a, **k):
        r = self.g(*a, **k)
        return '%s / %s' % ('{:,}'.format(int(r['n_windows'])), r['n_days'])


# ================================================================================================ CL155
def render155(d, label, P):
    T = {k: Tab(load(d, f)) for k, f in ((1, 'T1_A1_good_action_width.csv'), (2, 'T2_A2_candidate_count.csv'),
                                         (3, 'T3_A3_optimal_action.csv'), (4, 'T4_A4_cross_metric.csv'),
                                         (5, 'T5_A5_concentration.csv'))}
    T6 = load(d, 'T6_extreme_cases.csv')
    RC = json.load(open(os.path.join(d, 'RUN_CHECKS.json'), encoding='utf-8'))
    t = T[1]
    P('### 表 1（事后探索，%s）分析一：好动作有多宽 `T1_A1_good_action_width.csv`' % label)
    P('')
    P('日等权均值，口径 (i)：')
    P('')
    P('| 量 | 值 | 窗口 / 日 |')
    P('|---|---|---|')
    for f, nd in (('f_pos', 6), ('f_neg', 6), ('f_mid', 6), ('gap', 3), ('q10', 3), ('q50', 3), ('q90', 3), ('q99', 3)):
        P('| %s | %s | %s |' % (f, t.v(f, 'day-equal mean', nd=nd), t.wd(f, 'day-equal mean')))
    for f, nd in (('f_90', 6), ('f_50', 6), ('n_90', 3), ('n_50', 3), ('rel_gap', 6)):
        P('| %s（只在 H_w > m 的窗口） | %s | %s |' % (f, t.v(f, 'day-equal mean', nd=nd), t.wd(f, 'day-equal mean')))
    P('')
    P('窗口分布（窗口等权）：')
    P('')
    P('| 量 | 最小值 | Q1 | 中位数 | Q3 | 最大值 | 窗口 / 日 |')
    P('|---|---|---|---|---|---|---|')
    for f, nd in (('f_pos', 6), ('f_neg', 6), ('gap', 6), ('f_90', 6), ('n_90', 0), ('rel_gap', 6)):
        it = f + ' distribution'
        P('| %s | %s | %s |' % (f, ' | '.join(t.v(it, s, nd=nd) for s in ('min', 'Q1', 'median', 'Q3', 'max')),
                                t.wd(it, 'min')))
    P('')
    P('H_w > m 的窗口数与份额：')
    P('')
    P('| 口径 | 窗口数 | 窗口数之比 | 日等权均值 | 分母窗口 / 日 |')
    P('|---|---|---|---|---|')
    for cal in ('(i)', '(ii)'):
        P('| %s | %s | %s | %s | %s |' % (cal, t.v('H_w > m', 'count', cal),
                                         t.v('H_w > m', 'share (window count ratio)', cal, nd=6),
                                         t.v('H_w > m', 'share (day-equal mean of 0/1 indicator)', cal, nd=6),
                                         t.wd('H_w > m', 'count', cal)))
    P('')
    P('另报：H_w ≤ m 的支撑窗口 %s 个；f_pos = 0 的支撑窗口 %s 个。'
      % (t.v('support windows with H_w <= m', 'count'), t.v('support windows with f_pos = 0', 'count')))
    P('')
    t = T[2]
    P('### 表 2（事后探索，%s）分析二：控制候选个数 `T2_A2_candidate_count.csv`' % label)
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
            k, t.wd('own support (L_w >= n): H^(n)', 'day-equal mean', stratum=s),
            t.v('own support (L_w >= n): H^(n)', 'day-equal mean', stratum=s),
            t.v('own support (L_w >= n): W^(n)', 'day-equal mean', stratum=s),
            t.wd('common support (L_w >= 32): H^(n)', 'day-equal mean', stratum=s),
            t.v('common support (L_w >= 32): H^(n)', 'day-equal mean', stratum=s),
            t.v('common support (L_w >= 32): W^(n)', 'day-equal mean', stratum=s)))
    P('| 全部候选 | | | | %s | %s | %s |' % (
        t.wd('common support (L_w >= 32): H with all candidates', 'day-equal mean', stratum='all candidates'),
        t.v('common support (L_w >= 32): H with all candidates', 'day-equal mean', stratum='all candidates'),
        t.v('common support (L_w >= 32): W with all candidates', 'day-equal mean', stratum='all candidates')))
    P('')
    c1 = t.g('S0 loss tertile cut points on the common support', 'c1')['value']
    c2 = t.g('S0 loss tertile cut points on the common support', 'c2')['value']
    P('共同支撑按 S0 Top-1 ADE 的三分位分层。切点 c1 = %s mm、c2 = %s mm，由 `numpy.quantile` 线性插值取 1/3 与 2/3；'
      '各层左闭右开。' % (num_ascii(c1, 4), num_ascii(c2, 4)))
    P('')
    P('| 层 | 窗口 / 日 | n | H^(n) | W^(n) |')
    P('|---|---|---|---|---|')
    for name, lab in (('S0 < c1', 'S0 < c1'), ('c1 <= S0 < c2', 'c1 ≤ S0 < c2'), ('S0 >= c2', 'S0 ≥ c2')):
        r = t.g('S0 tertile layer', 'windows', stratum=name)
        w = '%s / %s' % (r['value'], r['n_days'])
        for k in (1, 2, 4, 8, 16, 32):
            s = '%s; n=%d' % (name, k)
            P('| %s | %s | %d | %s | %s |' % (lab if k == 1 else '', w if k == 1 else '', k,
                                              t.v('S0 tertile layer: H^(n)', 'day-equal mean', stratum=s),
                                              t.v('S0 tertile layer: W^(n)', 'day-equal mean', stratum=s)))
        P('| | | 全部候选 | %s | %s |' % (t.v('S0 tertile layer: H with all candidates', 'day-equal mean', stratum=name),
                                          t.v('S0 tertile layer: W with all candidates', 'day-equal mean', stratum=name)))
    P('')
    t = T[3]
    P('### 表 3（事后探索，%s）分析三：拆解最优动作 `T3_A3_optimal_action.csv`' % label)
    P('')
    P('| 量 | 口径 | 值 | 窗口 / 日 |')
    P('|---|---|---|---|')
    P('| H̄ | (ii) | %s | %s |' % (t.v('H-bar', 'day-equal mean'), t.wd('H-bar', 'day-equal mean')))
    P('| G_del(o\\*) 的日等权均值 | (ii) | %s | %s |' % (t.v('G_del(o*)', 'day-equal mean'), t.wd('G_del(o*)', 'day-equal mean')))
    P('| G_fill(o\\*, i\\*) 的日等权均值 | (ii) | %s | %s |' % (t.v('G_fill(o*, i*)', 'day-equal mean'),
                                                             t.wd('G_fill(o*, i*)', 'day-equal mean')))
    for item, lab in (('R_w (best row mean)', 'R_w（最好的行均值）'), ('C_w (best column mean)', 'C_w（最好的列均值）')):
        for cal in ('(ii)', '(i)'):
            P('| %s | %s | %s | %s |' % (lab, cal, t.v(item, 'day-equal mean', cal), t.wd(item, 'day-equal mean', cal)))
    P('| R̄ ÷ H̄（均值之比） | (ii) | %s | |' % t.v('R-bar / H-bar', 'ratio of means', nd=6))
    P('| C̄ ÷ H̄（均值之比） | (ii) | %s | |' % t.v('C-bar / H-bar', 'ratio of means', nd=6))
    P('| 最优动作所在行的均值：D(o\\*, i) 对 i 取平均（不截到 0） | (i)，H_w > 0 的窗口 | %s | %s |'
      % (t.v('mean of D(o*, i) over i (row of a*)', 'day-equal mean'), t.wd('mean of D(o*, i) over i (row of a*)', 'day-equal mean')))
    P('| 最优动作所在列的均值：D(o, i\\*) 对 o 取平均（不截到 0） | (i)，H_w > 0 的窗口 | %s | %s |'
      % (t.v('mean of D(o, i*) over o (column of a*)', 'day-equal mean'),
         t.wd('mean of D(o, i*) over o (column of a*)', 'day-equal mean')))
    P('')
    nhp = t.g('class G_del > 0, G_fill > 0', 'windows (among H_w > 0)', stratum='++')['n_windows']
    P('按 (G_del(o\\*) 的符号, G_fill(o\\*, i\\*) 的符号) 分四类，只对 H_w > 0 的 %s 个窗口：' % '{:,}'.format(int(nhp)))
    P('')
    P('| 类 | 窗口数 | 对 H̄ 的贡献（口径 (ii)） | 占 H̄ 的比例 |')
    P('|---|---|---|---|')
    for cls, name, lab in (('++', 'G_del > 0, G_fill > 0', 'G_del > 0，G_fill > 0'),
                           ('+-', 'G_del > 0, G_fill <= 0', 'G_del > 0，G_fill ≤ 0'),
                           ('-+', 'G_del <= 0, G_fill > 0', 'G_del ≤ 0，G_fill > 0'),
                           ('--', 'G_del <= 0, G_fill <= 0', 'G_del ≤ 0，G_fill ≤ 0')):
        it = 'class ' + name
        P('| %s | %s | %s | %s |' % (lab, t.v(it, 'windows (among H_w > 0)', stratum=cls),
                                     t.v(it, 'contribution to H-bar (day-equal mean, others 0)', stratum=cls),
                                     t.v(it, 'share of H-bar', stratum=cls, nd=6)))
    it = 'o* is the slot with the largest deletion gain'
    P('')
    P('o\\* 就是删除收益最大的槽位（14 个删除中取最大者，不论正负，并列取槽位号小的）：')
    P('')
    P('- 窗口数 %s，分母是 H_w > 0 的 %s 个窗口、%s 天。' % (t.v(it, 'count'), '{:,}'.format(int(t.g(it, 'count')['n_windows'])),
                                             t.g(it, 'count')['n_days']))
    P('- 窗口数之比 %s；0/1 指示量的日等权均值 %s。' % (t.v(it, 'share (window count ratio)', nd=6),
                                         t.v(it, 'share (day-equal mean of 0/1 indicator)', nd=6)))
    P('')
    t = T[4]
    P('### 表 4（事后探索，%s）分析四：同一批动作在三个指标下的收益 `T4_A4_cross_metric.csv`' % label)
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
        cells = ['%s（%s）' % (t.v(item, 'day-equal mean', metric_prefix=m), t.v(item, 'windows with gain < 0', metric_prefix=m))
                 for m in ('Top-1', 'prob', 'minADE')]
        P('| %s | %s | %s |' % (lab, ' | '.join(cells), t.v(item, 'windows without abstention')))
    P('')
    t = T[5]
    P('### 表 5（事后探索，%s）分析五：集中度 `T5_A5_concentration.csv`' % label)
    P('')
    P('| 量 | H | W |')
    P('|---|---|---|')
    P('| Σ c_w（c_w = ω_w × 该量） | %s | %s |' % (t.v('H: sum of c_w = omega_w * H_w', 'value'),
                                                t.v('W: sum of c_w = omega_w * W_w', 'value')))
    for p in ('1', '5', '10', '25'):
        h = t.g('H: share of H-bar from the top %s%% windows by c_w' % p, 'share')
        w = t.g('W: share of W-bar from the top %s%% windows by c_w' % p, 'share')
        P('| 按 c_w 排序前 %s%% 的窗口（%s 个）所占份额（括号内为这些窗口所在天数） | %s（%s 天） | %s（%s 天） |'
          % (p, h['n_windows'], num_ascii(h['value'], 6), h['n_days'], num_ascii(w['value'], 6), w['n_days']))
    P('| 累计到均值的 50%% 所需的窗口数 | %s | %s |' % (t.v('H: windows needed to reach 50% of H-bar', 'count'),
                                                t.v('W: windows needed to reach 50% of W-bar', 'count')))
    for s, lab in (('min', '最小值'), ('Q1', 'Q1'), ('median', '中位数'), ('Q3', 'Q3'), ('max', '最大值')):
        P('| 40 天的日均值：%s | %s | %s |' % (lab, t.v('H: day means', s), t.v('W: day means', s)))
    P('| 日均值最大的 5 天所占份额 | %s | %s |' % (
        t.v('H: share of H-bar from the 5 days with the largest day mean', 'share', nd=6),
        t.v('W: share of W-bar from the 5 days with the largest day mean', 'share', nd=6)))
    P('| 逐一去掉一天后重算的均值：最小值 | %s | %s |' % (t.v('H: leave-one-day-out H-bar', 'min'), t.v('W: leave-one-day-out W-bar', 'min')))
    P('| 逐一去掉一天后重算的均值：最大值 | %s | %s |' % (t.v('H: leave-one-day-out H-bar', 'max'), t.v('W: leave-one-day-out W-bar', 'max')))
    P('')
    P('### 表 6（事后探索，%s）极端个案核查 `T6_extreme_cases.csv`' % label)
    P('')
    ok_rows = sum(1 for r in T6 if r['check_i_not_in_S0'] == '1' and r['check_i_in_candidates'] == '1'
                  and r['check_o_slot_occupied'] == '1')
    P('- 三组各 20 行，只列表，不剔除任何数据。')
    P('- 单位：J 与 G 为 mm，距离为 m。')
    P('- "o 历史 / i 历史"列依次是：21 帧中有效的帧数 / 锚点帧是否有效 / 锚点帧到 ego 的距离；锚点帧无效时距离记"—"。')
    P('- 三项合法性核对（i 不在 S0 的 14 个对象里；i 在合法候选集合里；o 的槽位被占用）在 %d 行中 %d 行全部成立，"核对"列记为成立的项数。'
      % (len(T6), ok_rows))
    nb = RC['legality'].get('boundary_windows')
    for grp, lab in (('largest H_w: optimal swap', 'H_w 最大的 20 个窗口：最优替换（排序值 = H_w）'),
                     ('largest W_w: worst swap', 'W_w 最大的 20 个窗口：最坏替换（排序值 = W_w）'),
                     ('largest |D(b_w)|: boundary swap', '边界替换 |D| 最大的 20 个窗口：边界替换（在 i 能确定的窗口里取；排序值 = |D|）')):
        P('')
        P('**%s**' % lab)
        P('')
        P('| # | window_id | 排序值 | L_w | n_occ | v0 (m/s) | o 槽位 | o ID | i ID | J(S0) | J(a) | 切换 | G_del | G_fill | o 历史 | i 历史 | 核对 |')
        P('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
        for r in [x for x in T6 if x['group'] == grp]:
            oh = '%s / %s / %s' % (r['o_hist_valid_frames'], r['o_anchor_valid'], num_ascii(r['o_anchor_dist_m'], 2))
            ih = '%s / %s / %s' % (r['i_hist_valid_frames'], r['i_anchor_valid'], num_ascii(r['i_anchor_dist_m'], 2))
            ok = int(r['check_i_not_in_S0']) + int(r['check_i_in_candidates']) + int(r['check_o_slot_occupied'])
            P('| %s | `%s` | %s | %s | %s | %s | %s | `%s` | `%s` | %s | %s | %s | %s | %s | %s | %s | %d/3 |' % (
                r['rank'], r['window_id'], num_ascii(r['rank_value']), r['L_w'], r['n_occ'], num_ascii(r['v0_mps'], 2),
                r['o_slot'], r['o_id'], r['i_id'], num_ascii(r['J_S0_mm']), num_ascii(r['J_a_mm']), r['top1_switch'],
                num_ascii(r['G_del_mm']), num_ascii(r['G_fill_mm']), oh, ih, ok))
    P('')


# ================================================================================================ CL158
def f3(r):
    return num(r['value'], 3)


def f6(r):
    return num(r['value'], 6)


def cnt(r):
    return '{:,}'.format(int(r['value']))


def render158(d, label, m_text, P):
    t1, t2, t3 = (Tab(load(d, f)) for f in ('T1_A_swap_vs_deletion.csv', 'T2_B_worst_swap.csv', 'T3_C_constrained_headroom.csv'))
    sup, al = 'deletions on support windows only', 'all-slot deletions on all windows'
    P('### 表 1（事后探索，%s）分析甲：替换、删除、并集的逐窗比较 `T1_A_swap_vs_deletion.csv`' % label)
    P('')
    P('定义：支撑窗口上 H_w = max(0, 全部替换的最大 D)，Hd_w = max(0, 14 个删除的最大收益)，Hc_w = max(H_w, Hd_w)；其余窗口三者都记 0。')
    P('')
    r = t1.g('H-bar', 'day-equal mean', stratum=sup)
    P('**第 1、2 项**（口径 (ii)，%s 个窗口 / %s 天）' % ('{:,}'.format(int(r['n_windows'])), r['n_days']))
    P('')
    P('| 量 | 值 |')
    P('|---|---|')
    for it, lab in (('H-bar', 'H̄'), ('Hd-bar (policy-legal deletions)', 'H̄d'), ('Hc-bar = mean of max(H_w, Hd_w)', 'H̄c'),
                    ('mean of (H_w - Hd_w)+', '(H_w − Hd_w) 正部的日等权均值'),
                    ('mean of (Hd_w - H_w)+', '(Hd_w − H_w) 正部的日等权均值')):
        P('| %s | %s |' % (lab, f3(t1.g(it, 'day-equal mean', stratum=sup))))
    P('')
    cats = [(1, 'H_w > Hd_w + m'), (2, 'Hd_w > H_w + m'), (3, '相差不超过 m，且至少一个 > m'), (4, '两者都 ≤ m')]

    def cat_rows(stratum, sub):
        out = []
        for c, lab in cats:
            it = [x['item'] for x in t1.rows if x['item'].startswith('category %d' % c) and x['stratum'] == stratum][0]
            a = t1.g(it, 'count', stratum=stratum)
            out.append((lab.replace('Hd_w', sub), a, t1.g(it, 'share (window count ratio)', stratum=stratum),
                        t1.g(it, 'share (day-equal mean of 0/1 indicator)', stratum=stratum)))
        return out
    cr = cat_rows(sup, 'Hd_w')
    P('**第 3 项**（分母：%s 个支撑窗口 / %s 天）' % ('{:,}'.format(int(cr[0][1]['n_windows'])), cr[0][1]['n_days']))
    P('')
    P('| 类 | 窗口数 | 窗口数之比 | 日等权均值 |')
    P('|---|---|---|---|')
    for lab, a, b, c in cr:
        P('| %s | %s | %s | %s |' % (lab, cnt(a), f6(b), f6(c)))
    P('')
    q = [t1.g('H_w - Hd_w distribution', s) for s in ('min', 'Q1', 'median', 'Q3', 'max')]
    P('**第 4 项**：H_w − Hd_w 的窗口分布（%s 个窗口 / %s 天）' % ('{:,}'.format(int(q[0]['n_windows'])), q[0]['n_days']))
    P('')
    P('| 最小值 | Q1 | 中位数 | Q3 | 最大值 |')
    P('|---|---|---|---|---|')
    P('| %s |' % ' | '.join(f3(x) for x in q))
    P('')
    P('**第 5 项**：删除在全部 2,915 个窗口都允许。Hd 换成全槽位删除参照 Hd_all（含 N_w ≤ 14 的窗口；n_occ = 0 记 0），'
      'H 在 N_w ≤ 14 的窗口为 0，Hc_all = max(H, Hd_all)。')
    P('')
    r = t1.g('H-bar', 'day-equal mean', stratum=al)
    P('| 量（口径 (ii)，%s / %s） | 值 |' % ('{:,}'.format(int(r['n_windows'])), r['n_days']))
    P('|---|---|')
    for it, lab in (('H-bar', 'H̄'), ('Hd_all-bar (all-slot deletion reference)', 'H̄d_all'),
                    ('Hc_all-bar = mean of max(H_w, Hd_all_w)', 'H̄c_all'),
                    ('mean of (H_w - Hd_all_w)+', '(H_w − Hd_all_w) 正部的日等权均值'),
                    ('mean of (Hd_all_w - H_w)+', '(Hd_all_w − H_w) 正部的日等权均值')):
        P('| %s | %s |' % (lab, f3(t1.g(it, 'day-equal mean', stratum=al))))
    P('')
    cr = cat_rows(al, 'Hd_all_w')
    P('| 类（分母 %s 个窗口 / %s 天） | 窗口数 | 窗口数之比 | 日等权均值 |' % ('{:,}'.format(int(cr[0][1]['n_windows'])), cr[0][1]['n_days']))
    P('|---|---|---|---|')
    for lab, a, b, c in cr:
        P('| %s | %s | %s | %s |' % (lab, cnt(a), f6(b), f6(c)))
    P('')
    # ---------------- table 2
    P('### 表 2（事后探索，%s）分析乙：最坏替换的拆分 `T2_B_worst_swap.csv`' % label)
    P('')
    P('定义：支撑窗口上 a⁻ = (o⁻, i⁻) 是 D 最小的替换（并列取账本顺序最前者），W_w = max(0, −D(a⁻))；G_del、G_fill 取 `actions.csv` 的 `G_del_mm`、`G_fill_mm`。')
    P('')
    r = t2.g('W-bar', 'day-equal mean', caliber='(ii)')
    P('**第 1 项**（口径 (ii)，%s / %s；W_w = 0 或 N_w ≤ 14 的窗口记 0）' % ('{:,}'.format(int(r['n_windows'])), r['n_days']))
    P('')
    P('| 量 | 值 |')
    P('|---|---|')
    P('| W̄ | %s |' % f3(r))
    P('| −G_del(o⁻) 的日等权均值 | %s |' % f3(t2.g('-G_del(o-)', 'day-equal mean')))
    P('| −G_fill(o⁻, i⁻) 的日等权均值 | %s |' % f3(t2.g('-G_fill(o-, i-)', 'day-equal mean')))
    P('')
    wp, w0 = t2.g('windows with W_w > 0', 'windows'), t2.g('support windows with W_w = 0', 'windows')
    P('W_w > 0 的窗口 %s 个（%s 天）；W_w = 0 的支撑窗口 %s 个（%s 天）。' % (cnt(wp), wp['n_days'], cnt(w0), w0['n_days']))
    P('')
    P('**第 2 项**：按 (G_del(o⁻), G_fill(o⁻, i⁻)) 的符号分四类，只对 W_w > 0 的 %s 个窗口分类' % cnt(wp))
    P('')
    P('| 类 | 窗口数（天数） | 对 W̄ 的贡献（口径 (ii)） | 占 W̄ 的比例 |')
    P('|---|---|---|---|')
    for cls, name, lab in (('--', 'G_del(o-) < 0, G_fill(o-, i-) < 0', 'G_del < 0，G_fill < 0'),
                           ('-+', 'G_del(o-) < 0, G_fill(o-, i-) >= 0', 'G_del < 0，G_fill ≥ 0'),
                           ('+-', 'G_del(o-) >= 0, G_fill(o-, i-) < 0', 'G_del ≥ 0，G_fill < 0'),
                           ('++', 'G_del(o-) >= 0, G_fill(o-, i-) >= 0', 'G_del ≥ 0，G_fill ≥ 0')):
        it = 'class ' + name
        a = t2.g(it, 'windows (among W_w > 0)', stratum=cls)
        P('| %s | %s（%s） | %s | %s |' % (lab, cnt(a), a['n_days'],
                                          f3(t2.g(it, 'contribution to W-bar (day-equal mean, others 0)', stratum=cls)),
                                          f6(t2.g(it, 'share of W-bar', stratum=cls))))
    P('')
    it = 'o- is the slot with the smallest deletion gain (ties: smaller slot)'
    a = t2.g(it, 'count')
    P('**第 3 项**：o⁻ 就是 14 个删除里 G_del 最小的槽位（并列取槽位号小的）')
    P('')
    P('- 窗口数 %s，分母是 W_w > 0 的 %s 个窗口、%s 天。' % (cnt(a), '{:,}'.format(int(a['n_windows'])), a['n_days']))
    P('- 窗口数之比 %s；0/1 指示量的日等权均值 %s。' % (f6(t2.g(it, 'share (window count ratio)')),
                                         f6(t2.g(it, 'share (day-equal mean of 0/1 indicator)'))))
    P('')
    P('**第 4 项**：R⁻_w = max(0, −各 o 的行均值中的最小值)；C⁻_w = max(0, −各 i 的列均值中的最小值)')
    P('')
    ri, rj = t2.g('R-_w (worst row mean)', 'day-equal mean', caliber='(ii)'), t2.g('R-_w (worst row mean)', 'day-equal mean', caliber='(i)')
    P('| 量 | 口径 (ii)（%s / %s） | 口径 (i)（%s / %s） |' % ('{:,}'.format(int(ri['n_windows'])), ri['n_days'],
                                                         '{:,}'.format(int(rj['n_windows'])), rj['n_days']))
    P('|---|---|---|')
    P('| R̄⁻ | %s | %s |' % (f3(ri), f3(rj)))
    P('| C̄⁻ | %s | %s |' % (f3(t2.g('C-_w (worst column mean)', 'day-equal mean', caliber='(ii)')),
                            f3(t2.g('C-_w (worst column mean)', 'day-equal mean', caliber='(i)'))))
    P('| W̄（同口径，作比值的分母） | %s | %s |' % (f3(t2.g('W-bar', 'day-equal mean', caliber='(ii)')),
                                          f3(t2.g('W-bar', 'day-equal mean', caliber='(i)'))))
    P('| R̄⁻ ÷ W̄（均值之比） | %s | %s |' % (f6(t2.g('R-bar / W-bar', 'ratio of means', caliber='(ii)')),
                                        f6(t2.g('R-bar / W-bar', 'ratio of means', caliber='(i)'))))
    P('| C̄⁻ ÷ W̄（均值之比） | %s | %s |' % (f6(t2.g('C-bar / W-bar', 'ratio of means', caliber='(ii)')),
                                        f6(t2.g('C-bar / W-bar', 'ratio of means', caliber='(i)'))))
    P('')
    st5 = 'item 5: o_d = slot with the smallest G_del; windows with G_del(o_d) < -m'
    a = t2.g('worst deletion row: windows', 'windows', stratum=st5)
    P('**第 5 项**：补入对最坏删除的作用。o_d = G_del 最小的槽位（并列取槽位号小的），只在 G_del(o_d) < −m 的支撑窗口上：**%s 个窗口、%s 天**。'
      % (cnt(a), a['n_days']))
    P('')
    P('| 量 | 日等权均值 | 窗口分布：最小值 / Q1 / 中位数 / Q3 / 最大值 |')
    P('|---|---|---|')

    def dist(it, st):
        return ' / '.join(f6(t2.g(it + ' distribution', s, stratum=st)) for s in ('min', 'Q1', 'median', 'Q3', 'max'))
    pre = 'worst deletion row: '
    P('| −G_del(o_d) | %s | |' % f3(t2.g(pre + '-G_del(o_d)', 'day-equal mean', stratum=st5)))
    P('| 该行 G_fill(o_d, i) 对全部 i 的均值 | %s | |' % f3(t2.g(pre + 'mean over i of G_fill(o_d, i)', 'day-equal mean', stratum=st5)))
    for it, lab in (('share of i with G_fill(o_d, i) > m', '该行 G_fill > m 的 i 的占比'),
                    ('share of i with G_fill(o_d, i) < -m', '该行 G_fill < −m 的 i 的占比'),
                    ('share of i with D(o_d, i) >= 0.5 G_del(o_d) (at least half the loss recovered)',
                     '该行 D(o_d, i) ≥ 0.5·G_del(o_d) 的 i 的占比（损失至少挽回一半）')):
        P('| %s | %s | %s |' % (lab, f6(t2.g(pre + it, 'day-equal mean', stratum=st5)), dist(pre + it, st5)))
    P('| 该行最大的 G_fill | %s | |' % f3(t2.g(pre + 'max over i of G_fill(o_d, i)', 'day-equal mean', stratum=st5)))
    P('')
    st6 = 'item 6: o_b = slot with the largest G_del; windows with G_del(o_b) > m'
    a = t2.g('best deletion row: windows', 'windows', stratum=st6)
    P('**第 6 项**：对照。o_b = G_del 最大的槽位（并列取槽位号小的），只在 G_del(o_b) > m 的支撑窗口上：**%s 个窗口、%s 天**。'
      % (cnt(a), a['n_days']))
    P('')
    P('| 量 | 日等权均值 | 窗口分布：最小值 / Q1 / 中位数 / Q3 / 最大值 |')
    P('|---|---|---|')
    pre = 'best deletion row: '
    P('| G_del(o_b) | %s | |' % f3(t2.g(pre + 'G_del(o_b)', 'day-equal mean', stratum=st6)))
    P('| 该行 G_fill(o_b, i) 对全部 i 的均值 | %s | |' % f3(t2.g(pre + 'mean over i of G_fill(o_b, i)', 'day-equal mean', stratum=st6)))
    for it, lab in (('share of i with G_fill(o_b, i) < -m', '该行 G_fill < −m 的 i 的占比'),
                    ('share of i with D(o_b, i) <= 0.5 G_del(o_b) (at least half the gain lost)',
                     '该行 D(o_b, i) ≤ 0.5·G_del(o_b) 的 i 的占比（收益至少丢掉一半）')):
        P('| %s | %s | %s |' % (lab, f6(t2.g(pre + it, 'day-equal mean', stratum=st6)), dist(pre + it, st6)))
    P('| 该行最小的 G_fill | %s | |' % f3(t2.g(pre + 'min over i of G_fill(o_b, i)', 'day-equal mean', stratum=st6)))
    P('')
    # ---------------- table 3
    P('### 表 3（事后探索，%s）分析丙：次要指标不恶化时的 Top-1 headroom `T3_C_constrained_headroom.csv`' % label)
    P('')
    P('定义：Hk_w = max(0, 满足约束的替换里最大的 D)；没有替换满足约束、或满足约束的最大 D ≤ 0 时为 0，记作弃权。'
      '约束取闭区间（D_pw ≥ −ε_pw、D_min ≥ −ε_min）。所取动作是满足约束的替换里 D 最大者（并列取账本顺序最前者）。')
    P('')
    P('**表注：容差**')
    P('')
    s0p, s0m = t3.g('S0 prob-weighted ADE', 'day-equal mean'), t3.g('S0 minADE@6', 'day-equal mean')
    ec = (float(t3.g('tolerance (c)', 'eps_pw')['value']), float(t3.g('tolerance (c)', 'eps_min')['value']))
    eb = float(t3.g('tolerance (b)', 'eps_pw')['value'])
    P('- (a) ε_pw = ε_min = 0。')
    P('- (b) ε_pw = ε_min = m = %s（%s）。' % (m_text, repr(eb)))
    P('- (c) ε_pw = 0.01 × S0 概率加权 ADE 的日等权均值 = 0.01 × %r = **%r**；ε_min = 0.01 × S0 minADE@6 的日等权均值 = 0.01 × %r = **%r**'
      '（两个均值都在全部 %s 个窗口、%s 天上取）。' % (float(s0p['value']), ec[0], float(s0m['value']), ec[1],
                                                 '{:,}'.format(int(s0p['n_windows'])), s0p['n_days']))
    P('')
    nc = t3.g('no constraint', 'day-equal mean', stratum='none')
    P('H̄ = %s（口径 (ii)）。下表前四个数值列都是口径 (ii) 的日等权均值（%s 个窗口 / %s 天，弃权记 0）；后五列是窗口数。'
      '"相同"一列的两种读法同 REPORT_CL158 第 3 节。' % (f3(nc), '{:,}'.format(int(nc['n_windows'])), nc['n_days']))
    P('')
    P('| 约束 | 容差 | H̄k | H̄k ÷ H̄ | 所取动作的 D_pw | 所取动作的 D_min | 没有弃权的窗口数 | 与不受约束的最优动作相同（读法 A） | 同（读法 B） | H_w > m 但 Hk_w ≤ m | Hk_w = 0 而 H_w > 0 |')
    P('|---|---|---|---|---|---|---|---|---|---|---|')
    lab = {'D_pw >= -eps_pw': 'D_pw ≥ −ε_pw', 'D_min >= -eps_min': 'D_min ≥ −ε_min',
           'D_pw >= -eps_pw and D_min >= -eps_min': '两条都要求'}
    strata = []
    for x in t3.rows:
        if x['item'] == 'Hk-bar' and x['stratum'] not in strata:
            strata.append(x['stratum'])
    for st in strata:
        cons, tol = st.rsplit('; tolerance ', 1)
        P('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            lab[cons], tol, f3(t3.g('Hk-bar', 'day-equal mean', stratum=st)),
            f6(t3.g('Hk-bar / H-bar', 'ratio of means', stratum=st)),
            f3(t3.g('gain of the chosen action', 'day-equal mean', stratum=st, metric='prob-weighted ADE')),
            f3(t3.g('gain of the chosen action', 'day-equal mean', stratum=st, metric='minADE@6')),
            cnt(t3.g('windows without abstention', 'count', stratum=st)),
            cnt(t3.g('constrained best = unconstrained best (reading A: among H_w > 0 windows)', 'count', stratum=st)),
            cnt(t3.g('constrained best = unconstrained best (reading B: all windows, both abstaining counts as same)',
                     'count', stratum=st)),
            cnt(t3.g('H_w > m but Hk_w <= m', 'count', stratum=st)), cnt(t3.g('Hk_w = 0 while H_w > 0', 'count', stratum=st))))
    P('')
    P('不受约束时：H̄k = %r。' % float(nc['value']))
    P('')


if __name__ == '__main__':
    L = []
    which = sys.argv[1]
    if which == '155':
        render155(sys.argv[2], sys.argv[3], L.append)
    else:
        render158(sys.argv[2], sys.argv[3], sys.argv[4], L.append)
    sys.stdout.buffer.write(('\n'.join(L) + '\n').encode('utf-8'))
