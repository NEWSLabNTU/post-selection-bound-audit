"""Lay out SUMMARY_<seed>.csv / RUN_CHECKS_<seed>.json as the Markdown tables of REPORT_CL172.md (presentation only;
no computation beyond rounding for display).  usage: python make_report_cl172.py RESULTS_DIR > tables.md"""
import csv
import json
import os
import sys

LAB = ('1', '5', '10', '5%', '10%', '25%')
CFG = (('cross', '十字'), ('randconn_m1', '随机连通 m₁ = K+L−1'), ('randconn_m2', '随机连通 m₂ = 2(K+L)'))
MET = (('top1', 'Top-1 ADE'), ('pw', '概率加权 ADE'), ('min', 'minADE@6'))
W1 = 'three-level weighted (AMB-02 r1, closer, weak)'
W2 = 'window-equal, numpy linear (AMB-02 r2)'
E1 = 'L>=1 (AMB-13 r1, closer)'
A1 = 'L>=1 (AMB-13 r1, closer, weak)'


class S:
    def __init__(self, path):
        with open(path, newline='', encoding='utf-8') as f:
            self.rows = list(csv.DictReader(f))
        self.idx = {}
        for r in self.rows:
            self.idx.setdefault((r['section'], r['item'], r['metric'], r['reading'], r['stratum'], r['stat']), []).append(r)

    def g(self, section, item, stat, metric='top1', reading='', stratum='all'):
        h = self.idx.get((section, item, metric, reading, stratum, stat), [])
        if len(h) != 1:
            raise KeyError((section, item, stat, metric, reading, stratum, len(h)))
        return h[0]

    def v(self, *a, nd=3, **k):
        try:
            return fmt(self.g(*a, **k)['value'], nd)
        except KeyError:
            # only an empty group (its three-level mean row is NA with 0 windows) may lack distribution rows
            section, item = a[0], a[1]
            rd = k.get('reading', '')
            base = rd.replace('; ' + W1, '').replace(W1, '').replace('; ' + W2, '').replace(W2, '')
            m = self.g(section, item, 'three-level mean', metric=k.get('metric', 'top1'), reading=base, stratum=k.get('stratum', 'all'))
            if m['n_windows'] == '0':
                return '—'
            raise

    def wd(self, *a, **k):
        r = self.g(*a, **k)
        return '%s / %s' % (r['n_windows'], r['n_days'])


def fmt(x, nd=3):
    if x in ('', 'NA', None):
        return 'NA'
    if '.' not in x and 'e' not in x and 'inf' not in x:
        return '{:,}'.format(int(x))
    v = float(x)
    if v != 0 and abs(v) < 10 ** (-nd):
        return '%.2e' % v
    return ('{:,.%df}' % nd).format(v)


def seed_tables(s, rc, seed_name, P):
    T = lambda n: '%s-%s' % (seed_name, n)                                       # noqa: E731
    P('### 表 %s：计数' % T('0'))
    P('')
    P('| 项 | 窗口 | recording | vehicle-day |')
    P('|---|---|---|---|')
    for it in ('all windows', 'L_w = 0', 'L_w = 1', 'L_w >= 2'):
        r = s.g('counts', it, 'windows')
        P('| %s | %s | %s | %s |' % (it, fmt(r['value']), r['n_recordings'], r['n_days']))
    for it in ('L_w >= 2, H_w > 0', 'L_w >= 2, H_w = 0', 'L_w >= 1, H_w > 0', 'L_w >= 1, H_w = 0', 'L_w >= 1, W_w > 0',
               'L_w >= 1, W_w = 0', 'L_w >= 1, exact max tied (t > 1)', 'L_w >= 1, exact min tied'):
        r = s.g('counts', it, 'windows', metric='top1')
        P('| %s（Top-1 ADE） | %s | %s | %s |' % (it, fmt(r['value']), r['n_recordings'], r['n_days']))
    for it in ('L_w >= 2, H_w > 0', 'L_w >= 1, H_w > 0'):
        for m, mn in MET[1:]:
            r = s.g('counts', it, 'windows', metric=m)
            P('| %s（%s） | %s | %s | %s |' % (it, mn, fmt(r['value']), r['n_recordings'], r['n_days']))
    for st in ('L: L=2-26 (B5 1-26, L_w >= 2 domain)', 'L: L=27-52', 'L: L>=53', 'switch=1', 'switch=0 (incl. H=0; AMB-12 r1)'):
        r = s.g('counts', 'L_w >= 2 by stratum', 'windows', stratum=st)
        P('| L_w ≥ 2，层 %s | %s | %s | %s |' % (st, fmt(r['value']), r['n_recordings'], r['n_days']))
    P('')
    # ---------------- B7 distributions
    P('### 表 %s：B7 可加分解（全表，L_w ≥ 2，Top-1 ADE）' % T('1'))
    P('')
    P('三级聚合均值；分布统计按三级聚合的窗口权重（AMB-02 读法 1，判断更贴近原文）；另列窗口等权的中位数（读法 2）。')
    P('')
    P('| 量 | 三级均值 | 最小值 | Q1 | 中位数 | Q3 | IQR | 窗口等权中位数 | 窗口 / 日 |')
    P('|---|---|---|---|---|---|---|---|---|')
    names = {'R2': 'R²_w', 'int_share': '交互占比 SSE/SST', 'o_share': 'o 项占比 SS_o/SST', 'i_share': 'i 项占比 SS_i/SST',
             'df_int_share': '自由度校正的交互占比', 'F_R2': 'F 表 R²', 'F_int_share': 'F 表交互占比', 'F_o_share': 'F 表 o 项占比',
             'F_i_share': 'F 表 i 项占比', 'F_df_int_share': 'F 表自由度校正的交互占比'}
    for q, nm in names.items():
        P('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            nm, s.v('B7', q, 'three-level mean', nd=4), s.v('B7', q, 'min', reading=W1, nd=4), s.v('B7', q, 'Q1', reading=W1, nd=4),
            s.v('B7', q, 'median', reading=W1, nd=4), s.v('B7', q, 'Q3', reading=W1, nd=4), s.v('B7', q, 'IQR', reading=W1, nd=4),
            s.v('B7', q, 'median', reading=W2, nd=4), s.wd('B7', q, 'three-level mean')))
    P('')
    P('- SST = 0 的窗口 %s 个；F 表 SST = 0 的窗口 %s 个（单独计数，不进入上表）。' % (
        s.v('B7', 'SST = 0 windows', 'count'), s.v('B7', 'SST_F = 0 windows', 'count')))
    P('- 恒等式核对：max |SST − (SS_o + SS_i + SSE)| = %s；F 表 max |β^F − β| = %s；max |SSE_F − SSE| = %s。' % (
        s.v('B7', 'max |SST - (SS_o + SS_i + SSE)|', 'max'), s.v('B7', 'max |beta_F - beta|', 'max'),
        s.v('B7', 'max |SSE_F - SSE|', 'max')))
    r_a = s.g('B7', 'R2 > 0.9 share', 'three-level mean', reading='three-level mean of indicator (AMB-03 r1, closer)')
    r_b = s.g('B7', 'R2 > 0.9 share', 'window count ratio', reading='count ratio (AMB-03 r2)')
    P('- **R²_w > 0.9 的窗口份额**：三级聚合的指示量均值 %s（AMB-03 读法 1，判断更贴近原文；%s 个窗口 / %s 日）；窗口数之比 %s（读法 2；%s / %s）。' % (
        fmt(r_a['value'], 4), r_a['n_windows'], r_a['n_days'], fmt(r_b['value'], 4), s.v('B7', 'R2 > 0.9 windows', 'count'), r_b['n_windows']))
    P('')
    P('### 表 %s：B7 草案第 2 节的量（全表，L_w ≥ 2，Top-1 ADE）' % T('2'))
    P('')
    P('| 量 | 三级均值 | 加权中位数 | 窗口 / 日 |')
    P('|---|---|---|---|')
    for q, nm in (('realise', '兑现比例 D(可加 argmax)/H_w（H_w > 0；AMB-10 读法 1）'),
                  ('spearman_hat', '窗内 Spearman(D̂, D)'), ('alpha_gdel_spearman', 'α̂_o 与 G_del(o) 的 Spearman'),
                  ('alpha_gdel_pearson', 'α̂_o 与 G_del(o) 的 Pearson')):
        rd = 'AMB-10 r1, closer' if q == 'realise' else ''
        P('| %s | %s | %s | %s |' % (nm, s.v('B7', q, 'three-level mean', reading=rd, nd=4),
                                     s.v('B7', q, 'median', reading=(rd + '; ' if rd else '') + W1, nd=4), s.wd('B7', q, 'three-level mean', reading=rd)))
    for q, rd, nm in (('hit_cell', 'domain L>=2 (AMB-08 r1, closer)', 'top-1 命中（可加 argmax 是否为精确最大值之一；全部 L_w ≥ 2）'),
                      ('hit_cell_worst', 'domain L>=2 (AMB-08 r1, closer)', '最坏侧命中（可加 argmin 是否为精确最小值之一）')):
        r = s.g('B7', q, 'three-level mean', reading=rd)
        P('| %s | %s | — | %s / %s |' % (nm, fmt(r['value'], 4), r['n_windows'], r['n_days']))
    P('')
    P('### 表 %s：B7 十分位区间的窗口份额（三级聚合权重；AMB-01 读法 1 + AMB-02 读法 1）' % T('3'))
    P('')
    bins = ['<0'] + ['[%.1f,%.1f)' % (k / 10, (k + 1) / 10) for k in range(9)] + ['[0.9,1.0]', '>1']
    P('| 量 | ' + ' | '.join(bins) + ' |')
    P('|---|' + '---|' * len(bins))
    rd = 'value bins (AMB-01 r1, closer); ' + W1
    for q in ('R2', 'df_int_share', 'F_R2', 'F_df_int_share', 'realise'):
        rq = ('AMB-10 r1, closer; ' if q == 'realise' else '') + rd
        P('| %s | ' % q + ' | '.join(s.v('B7', q, 'bin share ' + b, reading=rq, nd=3) for b in bins) + ' |')
    cb = ['[%.1f,%.1f)' % ((k - 5) / 5, (k - 4) / 5) for k in range(9)] + ['[0.8,1.0]']
    P('')
    P('| 量 | ' + ' | '.join(cb) + ' |')
    P('|---|' + '---|' * len(cb))
    for q in ('spearman_hat', 'alpha_gdel_spearman', 'alpha_gdel_pearson'):
        P('| %s | ' % q + ' | '.join(s.v('B7', q, 'bin share ' + b, reading=rd, nd=3) for b in cb) + ' |')
    P('')
    P('### 表 %s：B7 按 L_w（B5 切点）与"精确 argmax 是否使 Top-1 模态切换"分层' % T('4'))
    P('')
    strata = (('L: L=2-26 (B5 1-26, L_w >= 2 domain)', 'L_w 2–26'), ('L: L=27-52', 'L_w 27–52'), ('L: L>=53', 'L_w ≥ 53'),
              ('switch=1', '切换'), ('switch=0 (incl. H=0; AMB-12 r1)', '不切换（含 H_w = 0）'))
    P('| 层 | 窗口 / 日 | R² 均值 | R² 加权中位数 | R² > 0.9 份额 | 自由度校正交互占比 | F 表自由度校正交互占比 | 兑现比例 | Spearman(D̂,D) | top-1 命中 |')
    P('|---|---|---|---|---|---|---|---|---|---|')
    for st, nm in strata:
        P('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            nm, s.wd('B7', 'R2', 'three-level mean', stratum=st), s.v('B7', 'R2', 'three-level mean', stratum=st, nd=4),
            s.v('B7', 'R2', 'median', reading=W1, stratum=st, nd=4),
            s.v('B7', 'R2 > 0.9 share', 'three-level mean', reading='three-level mean of indicator (AMB-03 r1, closer)', stratum=st, nd=4),
            s.v('B7', 'df_int_share', 'three-level mean', stratum=st, nd=4), s.v('B7', 'F_df_int_share', 'three-level mean', stratum=st, nd=4),
            s.v('B7', 'realise', 'three-level mean', reading='AMB-10 r1, closer', stratum=st, nd=4),
            s.v('B7', 'spearman_hat', 'three-level mean', stratum=st, nd=4),
            s.v('B7', 'hit_cell', 'three-level mean', reading='domain L>=2 (AMB-08 r1, closer)', stratum=st, nd=4)))
    P('')
    # ---------------- B8 E-rand
    P('### 表 %s：B8 E-rand（Top-1 ADE；L_w ≥ 1，AMB-13 读法 1）' % T('5'))
    P('')
    P('(2)(3) 在 H_w > 0 的窗口，(5) 在 W_w > 0 的窗口；三级聚合均值。(4) 与预算无关：期望代价 %s（H_w > 0，%s），最坏侧 %s（%s）。' % (
        s.v('B8 E-rand', '(4) expected verified-recall cost', 'three-level mean', reading=E1, nd=2),
        s.wd('B8 E-rand', '(4) expected verified-recall cost', 'three-level mean', reading=E1),
        s.v('B8 E-rand', '(5) worst: expected verified-recall cost', 'three-level mean', reading=E1, nd=2),
        s.wd('B8 E-rand', '(5) worst: expected verified-recall cost', 'three-level mean', reading=E1)))
    P('')
    P('| 预算 m | (2) 期望命中率 | (3) 兑现比例的期望 | (5) 最坏侧期望命中率 | (5) 最坏侧兑现比例的期望 |')
    P('|---|---|---|---|---|')
    wr = E1 + '; domain W>0 (AMB-18 r1, closer)'
    for l in LAB:
        st = 'm=' + l
        P('| %s | %s | %s | %s | %s |' % (l, s.v('B8 E-rand', '(2) expected hit', 'three-level mean', reading=E1, stratum=st, nd=4),
                                          s.v('B8 E-rand', '(3) expected realisation (no floor, AMB-17 r1, closer)', 'three-level mean', reading=E1, stratum=st, nd=4),
                                          s.v('B8 E-rand', '(5) worst: expected hit', 'three-level mean', reading=wr, stratum=st, nd=4),
                                          s.v('B8 E-rand', '(5) worst: expected realisation (no floor)', 'three-level mean', reading=wr, stratum=st, nd=4)))
    r = s.g('B8 E-rand', '(2) expected hit', 'three-level mean', reading=E1, stratum='m=1')
    r2 = s.g('B8 E-rand', '(5) worst: expected hit', 'three-level mean', reading=wr, stratum='m=1')
    P('')
    P('窗口 / 日：H_w > 0 %s / %s；W_w > 0 %s / %s。H_w = 0 的窗口 %s 个，单独计数。' % (
        r['n_windows'], r['n_days'], r2['n_windows'], r2['n_days'], s.v('B8 E-rand', 'H_w = 0 windows (outside (2)-(4))', 'count', reading=E1)))
    P('')
    # ---------------- B8 E-add
    P('### 表 %s：B8 E-add（Top-1 ADE；L_w ≥ 1，AMB-13 读法 1；求解 Σα = Σβ = 0 的最小二乘）' % T('6'))
    P('')
    P('"验证过的最好收益"取已拟合格子与已验证格子中精确收益的最大值，称"验证过的下界"，不称 exact oracle。n 是新验证的格子数（按 D̂ 降序，只在未抽中的格子里排）。')
    P('')
    for cfg, cn in CFG:
        P('**%s**：拟合格数的三级均值 %s；(1) 窗内 Spearman(D̂, D)（拟合 D̂ 在全部格子上，L_w ≥ 2）%s（%s）；(4) verified-recall 代价（拟合 + 验证前向数）%s；最坏侧代价 %s；伴随量"抽中格子的精确最大值" %s mm（三级均值，全部 L_w ≥ 1 窗口）。' % (
            cn, s.v('B8 E-add', 'fitted cells m_fit', 'three-level mean', reading=A1, stratum=cfg, nd=1),
            s.v('B8 E-add', '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)', 'three-level mean', reading=A1, stratum=cfg, nd=4),
            s.wd('B8 E-add', '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)', 'three-level mean', reading=A1, stratum=cfg),
            s.v('B8 E-add', '(4) verified-recall cost, fitted + verified forwards (AMB-16 r1, closer)', 'three-level mean', reading=A1, stratum=cfg, nd=2),
            s.v('B8 E-add', '(5) worst: verified-recall cost (AMB-16 r1)', 'three-level mean', reading=A1, stratum=cfg, nd=2),
            s.v('B8 E-add', 'companion: exact max over sampled cells, mm (B7 item 8; AMB-25 r1, closer)', 'three-level mean', reading=A1, stratum=cfg, nd=3)))
        P('')
        P('| n | 总前向数均值 | (2) top-1 命中率 | (3) 兑现比例 | (5) 最坏侧命中率 | (5) 最坏侧兑现比例 |')
        P('|---|---|---|---|---|---|')
        for l in LAB:
            st = '%s; n=%s' % (cfg, l)
            P('| %s | %s | %s | %s | %s | %s |' % (
                l, s.v('B8 E-add', 'total forwards = fitted + newly verified', 'three-level mean', reading=A1, stratum=st, nd=1),
                s.v('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', reading=A1, stratum=st, nd=4),
                s.v('B8 E-add', '(3) realisation, fitted + verified, no floor (AMB-15 r1, AMB-17 r1, closer)', 'three-level mean', reading=A1, stratum=st, nd=4),
                s.v('B8 E-add', '(5) worst: hit', 'three-level mean', reading=A1 + '; domain W>0 (AMB-18 r1, closer)', stratum=st, nd=4),
                s.v('B8 E-add', '(5) worst: realisation, no floor', 'three-level mean', reading=A1 + '; domain W>0 (AMB-18 r1, closer)', stratum=st, nd=4)))
        P('')
    # ---------------- B8 (6)
    P('### 表 %s：B8 (6) 分层（Top-1 ADE；L_w ≥ 1；预算 / 验证数取 10 与 ⌈25%%·M_w⌉）' % T('7'))
    P('')
    strata6 = (('L: L=1-26', 'L_w 1–26'), ('L: L=27-52', 'L_w 27–52'), ('L: L>=53', 'L_w ≥ 53'), ('switch=1', '切换'),
               ('switch=0 (incl. H=0; AMB-12 r1)', '不切换'))
    rdr = '(6) strata, L>=1 (AMB-13 r1, closer)'
    rda = '(6) strata, L>=1 (AMB-13 r1, closer, weak)'
    P('| 层 | 窗口 / 日（H_w > 0） | E-rand 命中 m=10 | E-rand 兑现 m=10 | E-rand 命中 m=25% | E-rand 兑现 m=25% | E-add 十字 命中 n=10 | 兑现 n=10 | E-add m₂ 命中 n=10 | 兑现 n=10 |')
    P('|---|---|---|---|---|---|---|---|---|---|')
    for st, nm in strata6:
        cells = [s.wd('B8 E-rand', '(2) expected hit', 'three-level mean', reading=rdr, stratum=st + '; m=10')]
        for l in ('10', '25%'):
            cells.append(s.v('B8 E-rand', '(2) expected hit', 'three-level mean', reading=rdr, stratum='%s; m=%s' % (st, l), nd=4))
            cells.append(s.v('B8 E-rand', '(3) expected realisation (no floor, AMB-17 r1, closer)', 'three-level mean', reading=rdr, stratum='%s; m=%s' % (st, l), nd=4))
        for cfg in ('cross', 'randconn_m2'):
            cells.append(s.v('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', reading=rda, stratum='%s; %s; n=10' % (st, cfg), nd=4))
            cells.append(s.v('B8 E-add', '(3) realisation, fitted + verified, no floor (AMB-15 r1, AMB-17 r1, closer)', 'three-level mean', reading=rda, stratum='%s; %s; n=10' % (st, cfg), nd=4))
        P('| %s | %s |' % (nm, ' | '.join(cells)))
    P('')
    P('全部预算、三种设计、最坏侧、各分层（含交叉分层、H_w = 0 单独一层、按 argmin 切换分层）的值见 `SUMMARY_%s.csv`（section `B8 E-rand` / `B8 E-add`，reading 以 `(6) strata` 开头）。' % seed_name)
    P('')
    # ---------------- B8 (7)
    P('### 表 %s：B8 (7) 次要指标下的 (1)–(3)（L_w ≥ 1；E-add 在同一批格子上对该指标重新拟合，AMB-19 读法 1）' % T('8'))
    P('')
    P('| 指标 | 估计器 | (1) Spearman | (2) 命中 @10 | (3) 兑现 @10 | (2) 命中 @25% | (3) 兑现 @25% |')
    P('|---|---|---|---|---|---|---|')
    for m, mn in MET[1:]:
        cells = ['不适用']
        for l in ('10', '25%'):
            cells.append(s.v('B8 E-rand', '(2) expected hit', 'three-level mean', metric=m, reading=E1, stratum='m=' + l, nd=4))
            cells.append(s.v('B8 E-rand', '(3) expected realisation (no floor, AMB-17 r1, closer)', 'three-level mean', metric=m, reading=E1, stratum='m=' + l, nd=4))
        P('| %s | E-rand | %s |' % (mn, ' | '.join(cells)))
        rd = A1 + '; refit on this metric (AMB-19 r1, closer)'
        for cfg, cn in CFG:
            cells = [s.v('B8 E-add', '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)', 'three-level mean', metric=m, reading=rd, stratum=cfg, nd=4)]
            for l in ('10', '25%'):
                cells.append(s.v('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', metric=m, reading=rd, stratum='%s; n=%s' % (cfg, l), nd=4))
                cells.append(s.v('B8 E-add', '(3) realisation, fitted + verified, no floor (AMB-15 r1, AMB-17 r1, closer)', 'three-level mean', metric=m, reading=rd, stratum='%s; n=%s' % (cfg, l), nd=4))
            P('| %s | E-add %s | %s |' % (mn, cn, ' | '.join(cells)))
    P('')
    P('全部预算的值见 `SUMMARY_%s.csv`。' % seed_name)
    P('')


def alt_table(s, seed_name, P):
    """Compact table of the second readings (one value each)."""
    P('| 歧义 | 读法 1 | 读法 2 |')
    P('|---|---|---|')
    q = lambda *a, **k: s.v(*a, nd=4, **k)                                          # noqa: E731
    P('| AMB-02 R² 中位数 | %s（三级权重） | %s（窗口等权） |' % (q('B7', 'R2', 'median', reading=W1), q('B7', 'R2', 'median', reading=W2)))
    P('| AMB-03 R² > 0.9 份额 | %s（三级均值） | %s（窗口数之比） |' % (
        q('B7', 'R2 > 0.9 share', 'three-level mean', reading='three-level mean of indicator (AMB-03 r1, closer)'),
        q('B7', 'R2 > 0.9 share', 'window count ratio', reading='count ratio (AMB-03 r2)')))
    P('| AMB-04 B7 在次要指标下（R² 三级均值） | 不做（Top-1 %s） | 概率加权 %s；minADE@6 %s |' % (
        q('B7', 'R2', 'three-level mean'), q('B7', 'R2', 'three-level mean', metric='pw', reading='AMB-04 r2 (B7 under a secondary metric)'),
        q('B7', 'R2', 'three-level mean', metric='min', reading='AMB-04 r2 (B7 under a secondary metric)')))
    P('| AMB-08 top-1 命中的范围 | %s（全部 L_w ≥ 2） | %s（只 H_w > 0） |' % (
        q('B7', 'hit_cell', 'three-level mean', reading='domain L>=2 (AMB-08 r1, closer)'), q('B7', 'hit_cell', 'three-level mean', reading='domain H>0 (AMB-08 r2)')))
    P('| 审查意见 4.2：命中是否计入弃权 | %s（按格子） | %s（两侧都弃权算命中） |' % (
        q('B7', 'hit_cell', 'three-level mean', reading='domain L>=2 (AMB-08 r1, closer)'), q('B7', 'hit_abst', 'three-level mean', reading='abstain-aware, domain L>=2 (critic 4.2 r B)')))
    P('| AMB-09 B7 最坏侧兑现比例 | 只报命中 | %s |' % q('B7', 'realise_worst', 'three-level mean', reading='AMB-09 r2 (worst-side ratio; r1 = hit only, closer)'))
    P('| AMB-10 可加 argmax 的 D̂ ≤ 0 时 | %s（照取格子） | %s（弃权记 0） |' % (
        q('B7', 'realise', 'three-level mean', reading='AMB-10 r1, closer'), q('B7', 'realise_abst', 'three-level mean', reading='AMB-10 r2 (abstain when max D-hat <= 0)')))
    P('| AMB-13 E-rand 命中 m=10 | %s（L_w ≥ 1） | %s（L_w ≥ 2） |' % (
        q('B8 E-rand', '(2) expected hit', 'three-level mean', reading=E1, stratum='m=10'), q('B8 E-rand', '(2) expected hit', 'three-level mean', reading='L>=2 (AMB-13 r2)', stratum='m=10')))
    P('| AMB-13 E-add 十字 命中 n=10 | %s（L_w ≥ 1） | %s（L_w ≥ 2） |' % (
        q('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', reading=A1, stratum='cross; n=10'),
        q('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', reading='L>=2 (AMB-13 r2)', stratum='cross; n=10')))
    P('| AMB-14 E-add (1) 的 D̂ | 十字 %s / m₁ %s / m₂ %s（抽样拟合） | %s（全表拟合） |' % (
        q('B8 E-add', '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)', 'three-level mean', reading=A1, stratum='cross'),
        q('B8 E-add', '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)', 'three-level mean', reading=A1, stratum='randconn_m1'),
        q('B8 E-add', '(1) Spearman, sample-fit D-hat on all cells (AMB-14 r1, closer)', 'three-level mean', reading=A1, stratum='randconn_m2'),
        q('B8 E-add', '(1) Spearman, full-table D-hat (AMB-14 r2)', 'three-level mean', reading='L>=2')))
    P('| AMB-15 E-add 十字 命中 n=10 | %s（拟合 + 验证） | %s（只算验证） |' % (
        q('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', reading=A1, stratum='cross; n=10'),
        q('B8 E-add', '(2) hit, verified only (AMB-15 r2)', 'three-level mean', reading=A1, stratum='cross; n=10')))
    P('| AMB-16 E-add 十字 代价 | %s（含拟合前向） | %s（只算验证前向） |' % (
        s.v('B8 E-add', '(4) verified-recall cost, fitted + verified forwards (AMB-16 r1, closer)', 'three-level mean', reading=A1, stratum='cross', nd=2),
        s.v('B8 E-add', '(4) verified-recall cost, verification forwards only (AMB-16 r2)', 'three-level mean', reading=A1, stratum='cross', nd=2)))
    P('| AMB-17 E-rand 兑现 m=1 | %s（不截断） | %s（截到 0） |' % (
        q('B8 E-rand', '(3) expected realisation (no floor, AMB-17 r1, closer)', 'three-level mean', reading=E1, stratum='m=1'),
        q('B8 E-rand', '(3) expected realisation (floor at 0, AMB-17 r2)', 'three-level mean', reading=E1, stratum='m=1')))
    P('| AMB-18 E-rand 最坏侧命中 m=10 | %s（W_w > 0） | %s（H_w > 0 且 W_w > 0） |' % (
        q('B8 E-rand', '(5) worst: expected hit', 'three-level mean', reading=E1 + '; domain W>0 (AMB-18 r1, closer)', stratum='m=10'),
        q('B8 E-rand', '(5) worst: expected hit', 'three-level mean', reading=E1 + '; domain H>0 and W>0 (AMB-18 r2)', stratum='m=10')))
    P('| AMB-19 E-add 十字 概率加权 命中 n=10 | %s（重新拟合） | %s（用 Top-1 的 D̂ 排序） |' % (
        q('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', metric='pw', reading=A1 + '; refit on this metric (AMB-19 r1, closer)', stratum='cross; n=10'),
        q('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', metric='pw', reading=A1 + '; Top-1 D-hat ranking (AMB-19 r2)', stratum='cross; n=10')))
    P('| AMB-20 E-rand 兑现 m=10 | %s（rng.choice） | %s（permutation 前 m 个） |' % (
        q('B8 E-rand', '(3) expected realisation (no floor, AMB-17 r1, closer)', 'three-level mean', reading=E1, stratum='m=10'),
        q('B8 E-rand', '(3) expected realisation, permutation primitive (AMB-20 r2)', 'three-level mean', reading=E1, stratum='m=10')))
    P('| AMB-22 E-rand 在 E-add 十字的总前向数下，n=10 | 不做 | 命中 %s，兑现 %s |' % (
        q('B8 E-rand at E-add forwards (AMB-22 r2)', '(2) expected hit', 'three-level mean', reading='L>=1', stratum='cross; n=10'),
        q('B8 E-rand at E-add forwards (AMB-22 r2)', '(3) expected realisation (no floor)', 'three-level mean', reading='L>=1', stratum='cross; n=10')))
    P('| AMB-25 伴随量（十字） | %s mm | 与 H_w 之比 %s |' % (
        s.v('B8 E-add', 'companion: exact max over sampled cells, mm (B7 item 8; AMB-25 r1, closer)', 'three-level mean', reading=A1, stratum='cross'),
        q('B8 E-add', 'companion: exact max over sampled cells / H_w (AMB-25 r2)', 'three-level mean', reading=A1, stratum='cross')))
    for cfg, cn in CFG:
        P('| AMB-26 求解器（%s） | 验证顺序不同的窗口 %s 个；Spearman 最大差 %s | 命中 n=10 不同的窗口 %s 个；min-norm 下命中 n=10 = %s |' % (
            cn, s.v('B8 E-add', 'windows whose verification order differs between solvers (AMB-26)', 'count', stratum=cfg),
            s.v('B8 E-add', 'max |Spearman(sum-to-zero) - Spearman(min-norm)| (AMB-26)', 'max', stratum=cfg),
            s.v('B8 E-add', 'windows whose hit differs between solvers (AMB-26)', 'count', stratum='%s; n=10' % cfg),
            q('B8 E-add', '(2) hit, fitted + verified (AMB-15 r1, closer)', 'three-level mean', reading='L>=1; solver min-norm (AMB-26 r2)', stratum='%s; n=10' % cfg)))
        P('| 审查意见 4.4 最坏侧并列顺序（%s） | 升序 | 最坏侧验证值或命中不同的窗口（n=10）%s 个；代价不同 %s 个 |' % (
            cn, s.v('B8 E-add', 'windows whose worst-side verified minimum or hit differs with descending tie order (critic 4.4 r2)', 'count', stratum='%s; n=10' % cfg),
            s.v('B8 E-add', 'windows whose worst-side cost differs with descending tie order (critic 4.4 r2)', 'count', stratum=cfg)))


if __name__ == '__main__':
    R = sys.argv[1]
    L = []
    for seed, name in (('s2', '种子2'), ('s3', '种子3')):
        s = S(os.path.join(R, 'SUMMARY_%s.csv' % seed))
        rc = json.load(open(os.path.join(R, 'RUN_CHECKS_%s.json' % seed), encoding='utf-8'))
        L.append('## %s（%s）' % (name, {'s2': '20261007', 's3': '20261008'}[seed]))
        L.append('')
        seed_tables(s, rc, seed, L.append)
    L.append('## 第二种读法的取值（种子 2 在前，种子 3 在后）')
    L.append('')
    for seed, name in (('s2', '种子 2'), ('s3', '种子 3')):
        L.append('**%s**' % name)
        L.append('')
        alt_table(S(os.path.join(R, 'SUMMARY_%s.csv' % seed)), seed, L.append)
        L.append('')
    sys.stdout.buffer.write(('\n'.join(L) + '\n').encode('utf-8'))
