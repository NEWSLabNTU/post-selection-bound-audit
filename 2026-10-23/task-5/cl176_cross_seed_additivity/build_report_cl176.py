"""Assemble REPORT_CL176.md from results/r1 (presentation only).  usage: python build_report_cl176.py TRUTH_LOG_SHA"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'results')
O = os.path.join(R, 'r1')


def rows(fn):
    with open(os.path.join(O, fn), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


T1, T2, T3 = rows('T1_effect_agreement.csv'), rows('T2_transfer_split.csv'), rows('T3_checks.csv')
RC = json.load(open(os.path.join(O, 'RUN_CHECKS.json'), encoding='utf-8'))
sha = dict(reversed(l.split()) for l in open(os.path.join(R, 'r1.sha256'), encoding='utf-8'))
ident = open(os.path.join(R, 'r1.sha256')).read() == open(os.path.join(R, 'r2.sha256')).read()


def g(T, item, stat, direction='', stratum='all'):
    h = [r for r in T if r['item'] == item and r['stat'] == stat and r['direction'] == direction and r['stratum'] == stratum]
    assert len(h) == 1, (item, stat, direction, stratum, len(h))
    return h[0]


def f(x, nd=4):
    return 'NA' if x in ('NA', '', None) else ('{:,.%df}' % nd).format(float(x)).replace('-', '−')


def band(r, nd=3):
    if r['band_low'] == 'NA':
        return r['band_status']
    return '[%s, %s]' % (f(r['band_low'], nd), f(r['band_high'], nd))


L = []
P = L.append
P('# REPORT CL176：两颗种子之间换出效应与换入效应的一致性，以及迁移收益的可加拆分（事后探索分析）')
P('')
P('**事后探索分析，在看到结果之后指定**（补充说明 5）。不是登记分析，不进入确认性假设族，不设通过线或判定门槛。本报告只给定义的出处、数字和核对结果，不写解释，不下"哪一侧更一致"的结论。')
P('')
P('- 派发：用户消息中的 CL176 正文，本机副本 `PROMPT_CL176_cross_seed_additivity.md`，SHA `14336cfe2528cff488da5675301246e1794d3e8a1d711f9d98fbe1fd2704770e`。2026-11-14，+08:00。')
P('- 定义出处：登记修订稿补充说明 5 `REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_05.md`，开工前实测 SHA `ee328110028539bb990c8b8a0f80e653db92c9a123360d21bc3a77c5d795b18c`，与派发一致。可加拟合照冻结稿 B7 的全表拟合；最优替换的并列与弃权照冻结稿乙部通用规定与 CL168。')
P('- 种子：s = 2 即 20261007，s = 3 即 20261008。只用 Top-1 ADE。单位 mm；相关系数无单位。')
P('- **不读真值。** 输入只有 CL169 的逐动作指标存储与两颗种子的窗口表；对账另读 CL172 的逐窗 B7 表和 CL168 的表 3。')
P('- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode），只连 241：#161 是测试，#162 是两次运行，#163 是取回。只用 CPU（`nice -n 19`，BLAS 单线程）；运行前 `nvidia-smi` 显示两张卡空闲。没有启动多代理工作流。')
P('- **派发列出的停止条件都没有出现。** 补充说明 5、两份存储、`cl172_analysis.py`、`stat_inference.py` 的 SHA 都一致；合成测试全部通过；对账全部通过；不需要读真值。')
P('')
P('## 0. 顺序与绑定')
P('')
P('1. **先写代码再测试**：代码 `cl176_cross.py` `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d`。')
P('   - 原样调用 CL172 绑定的 `cl172_analysis.py`（`60965bf6…`）中的 `full_fit`（全表拟合）、`window_tables`（从存储重建全表）与 `spearman`（平均秩）；没有重写拟合。')
P('   - 原样调用 `cl152_desc.py`（`072fa085…`）的三级聚合 `agg` 与名义重抽带 `band`。重抽带用登记的 `stat_inference.py`（`f102a34b…`）与城市表（`8998cbaa…`），与 CL152、CL168 的做法相同。')
P('   - 合成表上 6 项测试，本机与 241 都通过，见 `CODE_BINDING.md`：')
P('     - 同一张纯可加表：r_out = r_in = 1，拆分等于手算值，交互残差为 0；')
P('     - 两颗种子的效应独立生成：r 的均值在 4·SD/√N 之内，N = 400，规则先写定；')
P('     - 常数向量的窗口被排除并计数，不记 0；')
P('     - 拆分恒等式逐窗成立，容差 1e-9；')
P('     - 合成端到端：两次运行逐字节相同，对账目标改错时报错。')
P('   - 之后把代码 SHA 写进 `CODE_BINDING.md`（14:21）。**此前没有打开任何存储文件。**')
P('2. **真实数据**：两次运行并行（14:21），结果文件逐字节相同：%s。' % ('5 / 5 个文件' if ident else '否'))
P('3. **真值访问记录**：没有读真值。按 CL172 的做法，把这次查看由 dev 标签算出的量追加为 `T5\\cl149_seed2_usability_gate\\DEV_TRUTH_ACCESS_LOG.md` 第 15 条，新版本 SHA `%s`。' % sys.argv[1])
P('')
P('## 1. 对账')
P('')
rec = RC['reconcile']
P('| 项 | 脚本 | 目标 | 差 |')
P('|---|---|---|---|')
P('| 逐窗：从存储重建的全表最大值 → 窗口表 H_top1（两颗种子，全部 2,915 个窗口） | — | — | 最大 %r mm |' % rec['H_top1_per_window_max_abs_diff_mm'])
P('| 逐窗：α̂、β̂ 导出的 R² → CL172 `PER_WINDOW_B7_s2.csv` / `_s3.csv` 的 R2 列（L_w ≥ 2） | — | — | 最大 %r |' % rec['R2_per_window_max_abs_diff_vs_cl172'])
for dn, lab, tl in (('23', '2 → 3', 'CL168 表 3 迁移均值'), ('32', '3 → 2', 'CL168 表 3 迁移均值'),
                    ('22', '2 → 2', '种子 2 的 H̄'), ('33', '3 → 3', '种子 3 的 H̄')):
    x = rec['five_term_sum_' + dn]
    P('| 第二部分五项之和，%s | %r | %r（%s；派发与 CL168 文件两处相同） | %.3g |' % (lab, x['script'], x['target_dispatch'], tl, x['abs_diff']))
x = rec['same_oracle_windows']
P('| 两颗种子最优替换相同的窗口数 | %d | %d（CL168） | %d |' % (x['script'], x['target'], x['script'] - x['target']))
P('| 拆分恒等式 μ + 换出项 + 换入项 + 交互残差 = D_dst(a*_src)，逐窗 | — | — | 最大 %.3g mm |' % rec['split_identity_max_abs_mm'])
P('')
P('容差 1e-9（mm），全部通过（`reconcile.ok = true`）。两颗种子都没有并列的最大值（并列窗口数 %d）。' % RC['checks']['windows_tied_max'])
P('')
P('## 2. 第一部分：效应排序的一致性（事后探索）')
P('')
P('定义（补充说明 5）：支撑是 L_w ≥ 2 的窗口。逐窗计算两个相关：')
P('')
P('- r_out = α̂_2 与 α̂_3 在 14 个槽位上的 Spearman；')
P('- r_in = β̂_2 与 β̂_3 在 L_w 个候选上的 Spearman；')
P('- d = r_out − r_in。')
P('')
P('并列用平均秩。两个相关与 d 只在四个向量都非常数的窗口上算（共同支撑）。三级聚合，日等权。重抽带是名义 98.75%（`stat_inference.py` f102a34b，B = 1，城市分层日级学生化重抽）。窗口分布是窗口等权，`numpy.quantile` 线性插值。')
P('')
P('**支撑与排除**')
P('')
P('| 项 | 窗口 | recording | 车辆日 |')
P('|---|---|---|---|')
for it in ('windows with L_w >= 2', 'common support (all four vectors non-constant)',
           'excluded windows (some vector constant; counted, not 0)'):
    r = g(T1, it, 'count')
    P('| %s | %s | %s | %s |' % ({'windows with L_w >= 2': 'L_w ≥ 2',
                                  'common support (all four vectors non-constant)': '共同支撑（四个向量都非常数）',
                                  'excluded windows (some vector constant; counted, not 0)': '被排除（有向量为常数；单独计数，不记 0）'}[it],
                                 r['value'], r['n_recordings'], r['n_days']))
for it, lab in (('alpha seed 2 constant', 'α̂_2 为常数'), ('alpha seed 3 constant', 'α̂_3 为常数'),
                ('beta seed 2 constant', 'β̂_2 为常数'), ('beta seed 3 constant', 'β̂_3 为常数')):
    r = g(T1, 'excluded by reason (a window can have several): ' + it, 'count')
    P('| 　其中 %s | %s | | |' % (lab, r['value']))
P('')
P('**r_out、r_in、d**（共同支撑）')
P('')
P('| 量 | 日等权均值 | 名义重抽带 | 最小值 | Q1 | 中位数 | Q3 | 最大值 | 窗口 / recording / 日 |')
P('|---|---|---|---|---|---|---|---|---|')
for it, lab in (('r_out = Spearman(alpha_2, alpha_3) over the 14 slots', 'r_out'),
                ('r_in = Spearman(beta_2, beta_3) over the L_w candidates', 'r_in'), ('d = r_out - r_in', 'd = r_out − r_in')):
    m = g(T1, it, 'day-equal mean')
    P('| %s | %s | %s | %s | %s | %s | %s | %s | %s / %s / %s |' % (
        lab, f(m['value']), band(m, 4), *(f(g(T1, it, s)['value']) for s in ('min', 'Q1', 'median', 'Q3', 'max')),
        m['n_windows'], m['n_recordings'], m['n_days']))
P('')
P('**按 B5 的 L_w 切点分层（点值）**')
P('')
P('| 层 | 窗口 / recording / 日 | r_out | r_in | d |')
P('|---|---|---|---|---|')
for st in ('L_w 2-26', 'L_w 27-52', 'L_w >= 53'):
    a = g(T1, 'r_out = Spearman(alpha_2, alpha_3) over the 14 slots', 'day-equal mean', stratum=st)
    P('| %s | %s / %s / %s | %s | %s | %s |' % (st.replace('>=', '≥').replace('-', '–'), a['n_windows'], a['n_recordings'], a['n_days'],
                                               f(a['value']),
                                               f(g(T1, 'r_in = Spearman(beta_2, beta_3) over the L_w candidates', 'day-equal mean', stratum=st)['value']),
                                               f(g(T1, 'd = r_out - r_in', 'day-equal mean', stratum=st)['value'])))
r = g(T1, 'common-support windows with L_w = 2 (r_in can only be +1 or -1)', 'count')
P('')
P('表注：L_w = 2 时 β̂ 只有两个元素，r_in 只能取 +1 或 −1；共同支撑中这样的窗口有 %s 个（%s 日）。' % (r['value'], r['n_days']))
P('')
P('## 3. 第二部分：迁移收益的可加拆分（事后探索）')
P('')
P('定义（补充说明 5）：a*_s = (o*, i*) 是种子 s 的精确最优替换（最大收益 ≤ 0 取弃权；并列取账本顺序最前者）。在 L_w ≥ 2 且 a*_s 不弃权的窗口，用目标种子 s′ 自己的全表拟合写出')
P('')
P('D_s′(o*, i*) = μ_s′ + α̂_s′(o*) + β̂_s′(i*) + e_s′(o*, i*)。')
P('')
P('口径同 CL168 表 3：全部 2,915 个窗口；L_w = 0 或 a*_s 弃权的窗口各项记 0；L_w = 1 的窗口不拆分，它们的 D_s′(a*_s) 单列为第五项。三级聚合，日等权；每项附名义 98.75% 重抽带（同上）。五项之和只报点值。')
P('')
for dn, lab in (('20261007 -> 20261008', '2 → 3（种子 2 的最优替换放到种子 3）'), ('20261008 -> 20261007', '3 → 2'),
                ('20261007 -> 20261007', '2 → 2（种子对自己）'), ('20261008 -> 20261008', '3 → 3（种子对自己）')):
    P('**%s**' % lab)
    P('')
    P('| 项 | 日等权均值 | 名义重抽带 |')
    P('|---|---|---|')
    for it, nm in (('table mean mu_dst', '表均值 μ_s′'), ('swap-out term alpha_dst(o*)', '换出项 α̂_s′(o*)'),
                   ('swap-in term beta_dst(i*)', '换入项 β̂_s′(i*)'), ('interaction residual e_dst(o*, i*)', '交互残差 e_s′(o*, i*)'),
                   ('L_w = 1 column D_dst(a*_src)', 'L_w = 1 单列项 D_s′(a*_s)')):
        m = g(T2, it, 'day-equal mean', direction=dn)
        P('| %s | %s | %s |' % (nm, f(m['value']), band(m)))
    s5 = g(T2, 'sum of the five day-equal means', 'value', direction=dn)
    P('| **五项之和** | **%s** | 点值 |' % f(s5['value'], 6))
    n2 = g(T2, 'windows where a*_src is not abstain, L_w >= 2 (split)', 'count', direction=dn)['value']
    n1 = g(T2, 'windows where a*_src is not abstain, L_w = 1 (fifth term)', 'count', direction=dn)['value']
    m = g(T2, 'table mean mu_dst', 'day-equal mean', direction=dn)
    P('')
    P('均值在 %s 个窗口（%s 个 recording、%s 日）上算；参与拆分的窗口（L_w ≥ 2，a*_s 不弃权）%s 个，进入第五项的窗口（L_w = 1，a*_s 不弃权）%s 个。' % (
        m['n_windows'], m['n_recordings'], m['n_days'], n2, n1))
    P('')
P('读法的限制按补充说明 5 原文：第二部分是恒等式下的记账，不是因果分解；种子对自己的拆分里，交互残差一项是在最大值处取的，天然偏正，只作为参照。')
P('')
P('另报（对账用）：两颗种子最优替换是同一个动作的可替换窗口 %s 个；两颗种子都弃权的可替换窗口 %s 个（L_w ≥ 1 的 2,455 个窗口）。' % (
    T3[0]['value'], T3[1]['value']))
P('')
P('## 4. 遇到的歧义')
P('')
P('补充说明 5 把定义写得很具体，计算中只遇到下面几处可能影响数值的地方，都在代码里逐窗核对过，在这批数据上两种读法的数值相同：')
P('')
P('| 编号 | 问题 | 读法 1（采用，判断更贴近补充说明 5） | 读法 2 | 在本数据上的差别 |')
P('|---|---|---|---|---|')
P('| C1 | "α̂ 与 α̂ 的 Spearman"：浮点减去 μ̂ 可能制造或消除并列 | 对 α̂ = 行均值 − μ̂（与 β̂ = 列均值 − μ̂）取秩 | 对行均值、列均值本身取秩 | 两种读法 r_out 或 r_in 不同的窗口 %d 个 |' % RC['checks']['windows_r_differs_alpha_vs_rowmeans'])
P('| C2 | "常数向量"的判定 | float64 下全部元素精确相等 | 极差小于 1e-9 mm 也算常数 | 极差在 (0, 1e-9) 之间的向量 %d 个 |' % RC['checks']['near_constant_vectors'])
P('| C3 | 最优替换的并列顺序：CL168 按 (o 槽位, i 的对象 ID 的 UTF-8 字节序)，存储按账本顺序 (o 槽位, i 的原生候选顺序) | 账本顺序 | CL168 的顺序 | 两颗种子都没有并列的最大值（%d 个窗口）；CL168 也已记录两种顺序在全部窗口相同 |' % RC['checks']['windows_tied_max'])
P('')
P('另有一处判断为原文已写定、不算歧义：窗口分布写明"最小值、Q1、中位数、Q3、最大值，线性插值"，按 CL152、CL168 的做法取窗口等权的 `numpy.quantile` 线性插值（不加权）。')
P('')
P('## 5. 文件')
P('')
P('| 文件 | SHA-256 |')
P('|---|---|')
for fn in ('PER_WINDOW_CL176.csv', 'T1_effect_agreement.csv', 'T2_transfer_split.csv', 'T3_checks.csv', 'BANDS.json', 'RUN_CHECKS.json'):
    P('| `results/r1/%s` | `%s` |' % (fn, sha[fn]))
P('')
P('- `PER_WINDOW_CL176.csv`：每个窗口的 r_out、r_in、d（另有读法 C1 的 r_out_means、r_in_means），以及四个方向的五项与合计（`mu_23`、`out_23`、`in_23`、`resid_23`、`l1_23`、`total_23` 等，23 = 2 → 3，32 = 3 → 2，22 = 2 → 2，33 = 3 → 3）。')
P('- 代码：`cl176_cross.py`、`tests/test_cl176.py`，以及 CL172 的 `cl172_analysis.py`、`cl172_sampler.py`（未改的副本）；`build_report_cl176.py` 只排版，不计算。')
P('- 第二次运行的结果留在 241（`/home/thsxw/cl131/cl176_cross_seed/run/r2/`），其 SHA 列表 `results/r2.sha256` 与第一次相同。')
P('- 全部文件的 SHA 见 `SHA256SUMS_CL176.txt`，含 ssh_log #161–#163。')
P('')
P('## 6. 约束遵守')
P('')
P('- 只用 CPU；没有动其他用户的进程，没有用 sudo，没有删除已有文件，没有往 /home 复制大数据。新文件只写在 241 的新目录 `/home/thsxw/cl131/cl176_cross_seed/` 和本机 `T5\\cl176_cross_seed_additivity\\`。')
P('- 没有读真值，没有读 confirmation 与 sealed，没有碰种子 1。')
P('- 没有做补充说明 5 以外的分析，没有加别的指标、区间方法或判定门槛；没有启动多代理工作流。')
P('- 结果出来后没有改定义、没有重跑。')
open(os.path.join(HERE, 'REPORT_CL176.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')
print(len(L))
