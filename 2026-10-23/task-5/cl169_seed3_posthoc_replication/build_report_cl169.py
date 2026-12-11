"""Assemble REPORT_CL169.md from the fetched results (presentation only; numbers are read from the result files)."""
import io
import json
import os
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_report_cl169 as M                              # noqa: E402

R = os.path.join(HERE, 'results')
S3 = os.path.join(R, 's3')


def J(*p):
    return json.load(open(os.path.join(R, *p), encoding='utf-8'))


def tables(kind, d, label, m_text=None):
    L = []
    if kind == '155':
        M.render155(d, label, L.append)
    else:
        M.render158(d, label, m_text, L.append)
    txt = '\n'.join(L)
    return txt.replace('（在 i 能确定的窗口里取；排序值 = |D|）', '（在 i 能确定的 2,349 个窗口里取，窗口数见 CL167 表 2；排序值 = |D|）')


def g(x):
    return '%.3g' % x if x else '0'


rc155 = {m: J('s3', 'cl155_%s' % m, 'out', 'RUN_CHECKS.json') for m in 'AB'}
rc158 = {m: J('s3', 'cl158_%s' % m, 'out', 'RUN_CHECKS.json') for m in 'AB'}
w = {(k, m): J('s3', '%s_%s.wrap.json' % (k, m)) for k in ('cl155', 'cl158') for m in 'AB'}
gate = J('gate.json')
t1a, t1b = J('t1', 'compare_cl155.json'), J('t1', 'compare_cl158.json')
cmpA, cmpB = J('s3', 'compare_cl155_B_vs_A.json'), J('s3', 'compare_cl158_B_vs_A.json')
st2, st3 = J('store', 'store_s2.json'), J('store', 'store_s3.json')
t2a, t2b = J('t2', 'cl155', 'out', 'RUN_CHECKS.json'), J('t2', 'cl158', 'out', 'RUN_CHECKS.json')

L = []
P = L.append
P('# REPORT CL169：在种子 3 上原样重做种子 2 的两批事后探索分析')
P('')
P('**事后探索，不是登记分析。** 这些分析在种子 2 上是看了结果之后才指定的（补充说明 2、3）；定义在看到种子 3 的任何结果之前已写死，'
  '这里在种子 3 上原样重复，定义一字未改。报告只给定义、数字与核对结果，不写解释，不与种子 2 比较。')
P('')
P('- 派发 `PROMPT_CL169_seed3_posthoc_replication.md`，开工前本机实测 SHA `9fcfe0e026edfe702016a4baa672c01923fa5612be9036700116e34dc499d500`，与用户消息一致。2026-11-14，+08:00。')
P('- 远程调用都经 `phase_b/ssh_log.py`（密钥，BatchMode），只连 241：#139 连接超时（rc 255，VPN 断开，服务器上没有执行任何命令）；'
  'VPN 由用户重连后，#140 部署并启动（rc 0），#145 状态查询，#146 取回。中间的 #141–#144 是其他会话的调用。')
P('- 全部计算只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）。启动前 `nvidia-smi`：两张卡都只有 Xorg（约 20 MiB），没有计算进程。')
P('- 每个分析在种子 3 上各运行一次（读法甲、读法乙各一次），没有重跑。单位 mm；份额、比值无单位。')
P('- **派发"遇到歧义时"所列的停止情况都没有出现**：两个原脚本都没有改；包装脚本除输入 SHA、路径、对账目标与派发写明的 m 之外没有发现其他写死的种子 2 取值；'
  '对账全部通过；极端个案的三项合法性核对 60 / 60 成立；没有读取允许范围以外的文件。')
P('')
P('## 0. 包装脚本、真值只读一次、两项测试')
P('')
P('| 项 | 内容 |')
P('|---|---|')
P('| 原脚本（未改，包装脚本载入前核对 SHA） | `cl155_posthoc.py` `4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640`；`cl158_posthoc2.py` `596cd7dff958da4f83b49276ec65457ef224d81f4df35d40d7849fc6f0388f7e` |')
P('| 包装脚本 | `cl169_wrap155.py` `%s`；`cl169_wrap158.py` `%s` |' % (w[('cl155', 'A')]['seed_values']['wrapper_sha256'],
                                                                   w[('cl158', 'A')]['seed_values']['wrapper_sha256']))
P('| 真值存储模块 | `cl169_store.py` `%s` |' % w[('cl155', 'A')]['seed_values']['store_module_sha256'])
P('')
P('**CL155 包装脚本替换的取值**（都从文件读入，不手填）：')
P('')
P('- `REGISTERED` 的 `actions`、`windows`、`cl152_windows` ← 对 `--actions`、`--windows`、`--cl152-windows` 指向的文件现算 SHA。'
  '种子 3：CL167 `actions.csv` `1852e475…9884`、`windows.csv` `7681e70a…5736`、`window_quantities.csv` `31e802aa…127d`；启动脚本另按 CL167 交付的 SHA 先核对过这些文件。')
P("- `RECON['H']` ← 同目录 `SUMMARY.json`（`ec5bb26f…`）`aggregate.H_w_mm.total` = %r；"
  "`RECON['pw']`、`RECON['min']` ← CL167 `T3_B4.csv`（`4794805e…`）中 H 在概率加权 ADE、minADE@6 下的日等权均值 = %r、%r。"
  % (w[('cl155', 'A')]['seed_values']['recon']['H'], w[('cl155', 'A')]['seed_values']['recon']['pw'],
     w[('cl155', 'A')]['seed_values']['recon']['min']))
P('- `M_REF`：读法甲保持 3.2495481599264366 不变（包装脚本核对原值）；读法乙 = 0.01 × `SUMMARY.json` `aggregate.J_S0_mm.total`。')
P('- 随机数种子与算法（`SeedSequence([20261113, 155, 窗口序号, n])`）没有动。')
P('')
P('**CL158 包装脚本替换的取值**：原脚本的对账目标本来就在运行时从给定的结果文件读出（`read_targets`），写死的种子 2 取值只有输入 SHA。'
  '`REGISTERED` 的 `actions`、`cl152_windows`、`cl152_bands`、`cl152_t2`、`cl155_t4` ← 对所给文件现算 SHA：种子 3 用 CL167 的 `actions.csv`、'
  '`window_quantities.csv`、`BANDS.json`（`1d524b30…`）、`T2_B2.csv`（`ff8b9a16…`），以及本次种子 3 CL155 读法甲的 `T4_A4_cross_metric.csv`（`%s`）。'
  '`M_REF` 的处理同上。容差 (c) 由原脚本按定义用种子 3 自己的 S0 均值算出。' % w[('cl158', 'A')]['seed_values']['registered']['cl155_t4'])
P('')
P('**真值只读一次、两个脚本共用**（派发"真值"一节）：')
P('')
P('- `cl169_store.py` 按两个脚本相同的路径开 `cl131.scoring.H5Truth`（用途 `scoring`，登记 SHA `9bc95cf8…`，先 `check_split` 再打开 H5），'
  '逐窗 `get` 一次，只读 `center_gt_trajs` 与 `center_gt_trajs_mask`。')
P('- 它对每个动作调用原样的 `ego_scorer.multimodal_metrics`，参数与两个脚本相同，然后存下：')
P('  - 逐动作：Top-1 ADE、概率加权 ADE、minADE@6、Top-1 模态、6 个逐模态 ADE，以及参数 (traj, probs) 的 64 位指纹；')
P('  - 逐窗：30 帧掩码；')
P('  - 不存真值坐标。')
P('- 存储留在 241：种子 3 是 `store/store_s3.npz`（`%s`）。' % open(os.path.join(R, 'store', 'store_s3.sha256')).read().split()[0])
P('- **与派发字面的差别，请审查方确认**：派发说包装脚本只替换 SHA、路径与对账目标。为做到"两个脚本共用、只读一次"，包装脚本另把脚本里 `SC` 名下的'
  '`H5Truth` 与 `load_ego_scorer` 换成从存储回放的版本：')
P('  - `StoredTruth` 调用真的 `check_split`，`get` 返回存储的掩码；')
P('  - `ReplayES` 的 `multimodal_metrics` 按调用顺序返回存储值，并逐个核对参数指纹；')
P('  - 每个存储的动作必须恰好被用一次。')
P('- 两个原脚本的文件与计算代码都没有改。这一替换是否等价，由测试 1 核对：同一路径在种子 2 上的输出与原交付逐字节相同。')
P('- 回放完整性：四次种子 3 运行都是 2,915 个窗口全部请求、1,688,922 / 1,688,922 个动作恰好用一次，没有问题记录。')
P('')
P('**测试 1**（种子 2 的输入，读法甲；从种子 2 存储 `%s` 回放）：' % open(os.path.join(R, 'store', 'store_s2.sha256')).read().split()[0][:8])
P('')
P('| 脚本 | 与原交付逐字节相同的结果文件 | `RUN_CHECKS.json` 中取值不同的键 |')
P('|---|---|---|')
for name, c in (('CL155', t1a), ('CL158', t1b)):
    same = [f for f, v in sorted(c['files'].items()) if v['identical']]
    P('| %s | %d / %d：%s | %s |' % (name, len(same), len(c['files']) - 1, '、'.join('`%s`' % f for f in same),
                                   '、'.join('`%s`' % k for k in c['run_checks_differing_keys'])))
P('')
P('只有运行时刻 `started`、`finished` 两个键不同；`truth_gate`、`checks`、`reconcile` 等其余键全部相同。记录见 `results/t1/compare_*.json`。')
P('')
P('**测试 2**（种子 2，故意把一个对账目标改错）：')
P('')
P('- CL155：`SUMMARY.json` 的 `aggregate.H_w_mm.total` 加 1.0（`results/t2/SUMMARY_wrong.json`）→ `reconcile.ok = false`（不通过的项：`H_bar_ii`，差 %s），'
  '包装脚本以 rc = %d 退出。' % (g(t2a['reconcile']['H_bar_ii']['abs_diff']), gate['t2_cl155_rc']))
P('- CL158：`T2_B2.csv` 中 W̄ 一行加 1.0（`results/t2/T2_B2_wrong.csv`）→ `reconcile.ok = false`（不通过的项：`B1_sum_vs_CL152_W_bar_T2`，差 %s），'
  '包装脚本以 rc = %d 退出。' % (g(t2b['reconcile']['B1_sum_vs_CL152_W_bar_T2']['abs_diff']), gate['t2_cl158_rc']))
P('- 原脚本在对账不过时照常写出表并返回 0；"报错退出"由包装脚本读 `RUN_CHECKS.json` 实现。测试 1 的两次运行就是正向对照（rc 0）。')
P('')
P('只有测试 1、2 都通过（`results/gate.json`，`ok = true`）之后，`run.sh` 才读种子 3 的真值并运行。')
P('')
P('**单元测试**（241，`results/tests*.log`）：CL155 自带 6 项、CL158 自带 3 项，原样重跑都通过；CL169 回放测试 2 项也通过。'
  '后者在两份合成账本上比较"直接读真值"与"从存储回放"两条路径：逐窗行、个案与表格逐项相等；篡改的指纹、未用完的窗口、别的账本的存储都被拒绝。')
P('')
# ---------------------------------------------------------------- reconciliation
P('## 1. 对账（种子 3，目标都从 CL167 输出文件读全精度）')
P('')
P('**CL155（原派发第 7 节第 2 步）**')
P('')
P('| 项 | 脚本 | 目标 | 差 | 读法乙的差 |')
P('|---|---|---|---|---|')
for key, name in (('H_bar_ii', 'H̄（口径 (ii)） = CL167 `SUMMARY.json` H̄'),
                  ('Gdel_plus_Gfill', '分析三：G_del(o\\*) 均值 + G_fill(o\\*, i\\*) 均值 = H̄'),
                  ('A4_diag_top1', '分析四：Top-1 行 Top-1 列 = H̄'),
                  ('A4_diag_pw', '分析四：概率加权 ADE 对角元 = CL167 的 H̄（概率加权 ADE）'),
                  ('A4_diag_min', '分析四：minADE@6 对角元 = CL167 的 H̄（minADE@6）'),
                  ('sum_c_w_H', '分析五：Σ c_w = H̄')):
    a, b = rc155['A']['reconcile'][key], rc155['B']['reconcile'][key]
    P('| %s | %r | %r | %s | %s |' % (name, a['script'], a['target'], g(a['abs_diff']), g(b['abs_diff'])))
P('')
P('容差 1e-9，两种读法都全部通过（`reconcile.ok = true`）。附加核对（两种读法相同）：')
P('')
ck = rc155['A']['checks']
P('- 分析五对 W 的 Σ c_w = W̄，差 %s。' % g(rc155['A']['reconcile']['sum_c_w_W']['abs_diff']))
P('- 回放的 Top-1 ADE 与种子 3 `actions.csv` 逐动作比对（%s 个动作），最大差 %s mm。' % ('{:,}'.format(ck['n_actions']), g(ck['max_abs_dJ_top1_mm'])))
P('- 存储概率的 \\|Σp − 1\\| 最大为 %.3g。' % ck['max_abs_psum_minus_1'])
P('- 逐窗 H_w 与 CL167 `windows.csv` 比对，最大差 %s mm。' % g(ck['windows_csv_max_abs_dH_mm']))
P('- 逐窗 H、W、两个次要指标下的 H 和边界替换的 D 与 CL167 `window_quantities.csv` 比对，最大差 %s mm，不一致的窗口 %d 个。'
  % (g(ck['cl152_max_abs_diff_mm']), ck['cl152_mismatch_windows']))
P('- 极端个案三项合法性核对：%d 个个案，不成立 %d 个。' % (rc155['A']['legality']['cases'], len(rc155['A']['legality']['failed'])))
P('')
P('**CL158（派发"对账"一节）**')
P('')
P('| 项 | 脚本 | 目标（来源） | 差 | 读法乙的差 |')
P('|---|---|---|---|---|')
for key, name, src in (('A1_H_bar_vs_CL152_BANDS', '1. 分析甲第 1 项：H̄（口径 (ii)）', 'CL167 `BANDS.json`'),
                       ('A1_Hd_bar_vs_CL152_BANDS_Hdel', '1. 分析甲第 1 项：H̄d', '`BANDS.json` H^del'),
                       ('A1_Hc_bar_vs_CL152_BANDS_Hcomb', '1. 分析甲第 1 项：H̄c', '`BANDS.json` H^{comb}'),
                       ('A5_Hd_all_bar_vs_CL152_BANDS_Hdelall', '1. 分析甲第 5 项：H̄d_all', '`BANDS.json` H^{del,all}'),
                       ('B1_sum_vs_CL152_W_bar_T2', '2. 分析乙第 1 项：两个均值之和 = W̄', 'CL167 `T2_B2.csv`'),
                       ('B1_sum_vs_CL152_W_bar_BANDS', '2. 同上，对 `BANDS.json` 的 W̄', '`BANDS.json`'),
                       ('C_no_constraint_vs_H_bar', '3. 分析丙去掉全部约束 = H̄', '本次 H̄'),
                       ('C_no_constraint_vs_CL152_BANDS_H', '3. 同上，对 `BANDS.json` 的 H̄', '`BANDS.json`'),
                       ('C_diag_top1_vs_CL155', '3. 对角元：Top-1 ADE 下的最优替换', '本次种子 3 CL155 `T4_A4_cross_metric.csv`'),
                       ('C_diag_pw_vs_CL155', '3. 对角元：概率加权 ADE 下的最优替换', '同上'),
                       ('C_diag_min_vs_CL155', '3. 对角元：minADE@6 下的最优替换', '同上')):
    a, b = rc158['A']['reconcile'][key], rc158['B']['reconcile'][key]
    P('| %s | %r | %r（%s） | %s | %s |' % (name, a['script'], a['target'], src, g(a['abs_diff']), g(b['abs_diff'])))
P('')
P('容差 1e-9，两种读法都全部通过。附加核对（两种读法相同）：')
P('')
ck, ex = rc158['A']['checks'], rc158['A']['extra']
offd = [v['abs_diff'] for k, v in ex['C_cross_offdiag_vs_CL155'].items()]
P('- CL155 分析四 3×3 表的全部 9 格复算，最大差 %s。' % g(max(offd)))
P('- 回放的 Top-1 ADE、minADE 与 `actions.csv` 逐动作比对（%s 个动作），最大差 %s、%s mm；\\|Σp − 1\\| 最大 %.3g。'
  % ('{:,}'.format(ck['n_actions']), g(ck['max_abs_dJ_top1_mm']), g(ck['max_abs_dminADE_mm']), ck['max_abs_psum_minus_1']))
P('- 逐窗与 CL167 `window_quantities.csv` 比对 18 列，最大差都是 %s mm，不一致的窗口 %d 个。'
  % (g(max(ck['cl152_max_abs_diff_mm'].values())), ck['cl152_mismatch_windows']))
P('- 替换行的 `G_del_mm` 与同槽位删除动作的 D 最大差 %s；\\|D − (G_del + G_fill)\\| 最大 %.3g mm。'
  % (g(ck['max_abs_Gdel_swap_vs_deletion_mm']), ck['max_abs_T6_residual_mm']))
P('')
# ---------------------------------------------------------------- tables
P('## 2. CL155 的六张表（事后探索，读法甲：m = 3.2495481599264366）')
P('')
P('**通用表注**')
P('')
P('- 指标：Top-1 ADE 是主指标，用于分析一、二、三、五与极端个案；分析四另用概率加权 ADE 与 minADE@6。')
P('- 聚合：窗口 → recording → vehicle-day 的三级聚合，日等权，只在该量有定义的窗口上做。"窗口 / 日"是有定义的窗口数与天数。')
P('- 口径：(i) 只用 L_w ≥ 1 的 2,455 个支撑窗口；(ii) 用全部 2,915 个窗口，L_w = 0 的窗口记 0。')
P('- 窗口分布与分位数用 `numpy.quantile` 线性插值；并列取账本顺序最靠前者。')
P('- 下表只列到 3 或 6 位小数，全精度值见各 CSV（`results/s3/cl155_A/out/`）。')
P('')
P(tables('155', os.path.join(S3, 'cl155_A', 'out'), '读法甲'))
P('## 3. CL158 的三张表（事后探索，读法甲：m = 3.2495481599264366）')
P('')
P('**通用表注**')
P('')
P('- 指标：分析甲、乙只用 Top-1 ADE；分析丙另用概率加权 ADE（D_pw）与 minADE@6（D_min），三者是同一动作的收益。')
P('- 聚合：窗口 → recording → vehicle-day 的三级聚合，日等权，只在该量有定义的窗口上做；"窗口 / 日"是有定义的窗口数与天数。')
P('- 口径：(i) 只用 N_w > 14 的 2,455 个支撑窗口；(ii) 用全部 2,915 个窗口，其余窗口记 0。')
P('- 窗口分布与分位数用 `numpy.quantile` 线性插值（241 上 numpy %s，Python %s）。并列取账本顺序最靠前者（先 o 的槽位号，再 i 的账本顺序）；删除之间取槽位号小的。'
  % (rc158['A']['numpy_version'], rc158['A']['python_version'].split()[0]))
P('- 下表只列到 3 或 6 位小数，全精度值见各 CSV（`results/s3/cl158_A/out/`）。')
P('')
P(tables('158', os.path.join(S3, 'cl158_A', 'out'), '读法甲', '3.2495481599264366'))
# ---------------------------------------------------------------- reading B
P('## 4. 两种读法都给出的地方')
P('')
P('### 4.1 m 的两种读法（派发"唯一需要说明的取值"）')
P('')
mB = w[('cl155', 'B')]['seed_values']
P('- 读法甲（主）：m = 3.2495481599264366，与种子 2 的阈值完全相同。CSV 按 Python 最短表示写作 `3.2495481599264364`，是同一个双精度数。')
P('- 读法乙：m = 0.01 × 种子 3 的 S0 Top-1 ADE 日等权均值 = 0.01 × %r = **%r**。均值取自 CL167 `SUMMARY.json` 的 `aggregate.J_S0_mm.total`（%s 个窗口、%s 天）。'
  '对这个数，0.01 × x 与 x ÷ 100 是同一个双精度数。'
  % (mB['m_source']['S0_top1_day_equal_mean'], mB['m'], '{:,}'.format(mB['m_source']['n_windows']), mB['m_source']['n_days']))
P('- 分析二的抽样沿用原脚本的种子与算法。CL158 分析丙的容差 (c) 按原定义用种子 3 自己的 S0 均值：ε_pw = %r，ε_min = %r（两种读法相同）。'
  % (ex['eps_c']['eps_pw'], ex['eps_c']['eps_min']))
P('')
P('**读法乙与读法甲的结果文件逐字节比较**（`results/s3/compare_*_B_vs_A.json`）：')
P('')
P('| 脚本 | 相同 | 不同 |')
P('|---|---|---|')
for name, c in (('CL155', cmpA), ('CL158', cmpB)):
    same = [f for f, v in sorted(c['files'].items()) if v['identical']]
    diff = [f for f, v in sorted(c['files'].items()) if not v['identical']]
    P('| %s | %s | %s |' % (name, '、'.join('`%s`' % f for f in same) or '—', '、'.join('`%s`' % f for f in diff) or '—'))
P('')
P('- 两份 `RUN_CHECKS.json` 也逐字节相同：两次运行同时启动，`started`、`finished` 恰好落在同一秒；它们不记录 m。')
P('- 两种读法所用的 m 记在包装脚本记录 `results/s3/*.wrap.json` 里。')
P('- 下面只列出取值不同的表：CL155 表 1，CL158 表 1–3。CL155 表 2–6 在读法乙下与第 2 节逐字节相同，不再重复。')
P('')
P('### 4.2 读法乙的表（m = %r）' % mB['m'])
P('')
t = tables('155', os.path.join(S3, 'cl155_B', 'out'), 'CL155，读法乙')
P(t.split('### 表 2')[0])
P(tables('158', os.path.join(S3, 'cl158_B', 'out'), 'CL158，读法乙', '%r' % mB['m']))
P('### 4.3 沿用 CL158 的两种读法')
P('')
P('- 分析丙"受约束的最优动作与不受约束的最优动作相同"的两种读法（A：只在 H_w > 0 的窗口上数；B：全部窗口、两者都弃权也算相同），'
  '以及分析乙第 4 项比值的两种口径，按 REPORT_CL158 第 3 节原样给出，见表 2、表 3。')
P('- 除此之外，计算中没有遇到新的只影响数值的歧义。')
P('')
# ---------------------------------------------------------------- process
P('## 5. 过程与核对')
P('')
P('1. **本机**：CL155 的 6 项、CL158 的 3 项原测试与 CL169 回放测试 2 项全部通过（按 241 的目录布局预跑）。')
P('   - 另用 CL167 的本机文件冒烟检查过包装脚本读取替换值的代码。')
P('   - 用种子 2 的交付 CSV 检查过表格生成脚本：它排出的表与 REPORT_CL155、REPORT_CL158 的表一致，只差几处原报告写成固定文字的计数，这里改为从数据读。')
P('2. **部署与启动**（ssh_log #140，09:47:23 开始，`run.sh` 09:48:12 启动）。')
P('   - 新目录 `/home/thsxw/cl131/cl169_posthoc_s3/`；部署包 `deploy_cl169.tar` `fefc0223…400d`；`run.sh` `a4d4a942…c5bb`。')
P('   - 核对的 SHA：两颗种子账本 `HEADER.json`（`26583fe3…`、`9657d50f…`）、cache_v2 `HEADER.json` `b3beef9b…`、两份冻结稿副本 `9bc95cf8…`、新 dev H5 全文 `ab698b23…`。')
P('   - 种子 2：CL151 `windows.csv`、`actions.csv`、`SUMMARY.json`；CL152 `window_quantities.csv`、`BANDS.json`、`T2_B2.csv`、`T3_B4.csv`；CL155 `T4_A4_cross_metric.csv`。')
P('   - 种子 3：CL167 `windows.csv`、`actions.csv`、`SUMMARY.json`、`window_quantities.csv`、`BANDS.json`、`T2_B2.csv`、`T3_B4.csv`。')
P('   - 另外：两份评分函数副本、两个解锁文件（`b41769c9…`、`861dbfbb…`）、`tools_sha256 914a27ae…`。全部一致。')
P('3. **顺序**（`stage.rc` 全部 rc 0，除测试 2 的两个预期 rc 3）：')
P('   - 单元测试；')
P('   - 种子 2 真值读一次（%s – %s）；' % (st2['header']['started'][11:19], st2['header']['finished'][11:19]))
P('   - 测试 1、测试 2（四次运行并行）；')
P('   - 门检查通过；')
P('   - 种子 3 真值读一次（%s – %s）；' % (st3['header']['started'][11:19], st3['header']['finished'][11:19]))
P('   - 种子 3 的 CL155 读法甲、乙（%s – %s）；' % (rc155['A']['started'][11:19], rc155['A']['finished'][11:19]))
P('   - 种子 3 的 CL158 读法甲、乙（%s – %s）。' % (rc158['A']['started'][11:19], rc158['A']['finished'][11:19]))
P('   - 两份存储都是 2,915 个窗口、1,688,922 个动作，30 帧掩码全部有效；`truth_gate` 为 purpose scoring、split dev、unlocked。')
P('4. **取回**（ssh_log #146）：110 个结果文件（不含两份存储），本机解包后与 241 上的 SHA 列表逐个一致。')
P('5. **真值访问**：追加为 `T5\\cl149_seed2_usability_gate\\DEV_TRUTH_ACCESS_LOG.md` 的第 12 条（种子 2，包装脚本测试）与第 13 条（种子 3）。'
  '第 11 条已由 CL168 占用。新版本 SHA `%s`。' % sys.argv[1])
P('')
P('## 6. 文件')
P('')
P('- 包装脚本与测试：`cl169_wrap155.py`、`cl169_wrap158.py`、`cl169_store.py`、`cl169_checks.py`、`tests/test_cl169_replay.py`。')
P('- 种子 3 结果 CSV：`results/s3/cl155_A/out/`（主）与 `cl155_B/out/`；`results/s3/cl158_A/out/`（主）与 `cl158_B/out/`。文件名与 CL155、CL158 相同。')
P('- 测试记录：`results/t1/`、`results/t2/`、`results/gate.json`、`results/tests*.log`；存储头信息 `results/store/*.json`、`*.sha256`。')
P('- 表格排版：`make_report_cl169.py`、`build_report_cl169.py`，只排版，不做计算。')
P('- 部署与查询脚本：`s_launch.template.sh`、`s_launch.sh`、`s_status.sh`、`s_fetch.sh`。')
P('- 全部文件的 SHA 见 `SHA256SUMS_CL169.txt`，含 ssh_log #139、#140、#145、#146。')
P('- 两份存储 `store_s2.npz`、`store_s3.npz` 按派发留在 241，没有取回。')
P('')
P('## 7. 约束遵守')
P('')
P('- **计算资源**：241 上先 `nvidia-smi`；只用 CPU，`nice -n 19`。没有动任何其他用户的进程（包括 MPS 服务进程），没有用 sudo，没有连接 243，没有向已存在的终端发送输入。SSH 用密钥加 `BatchMode=yes`。')
P('- **只读**：账本、缓存、H5、两颗种子的打分输出、CL152、CL155、CL158、CL167 的结果文件只读；两个原脚本与已有输出都没有改，没有删除任何文件。')
P('- **写入范围**：新文件只在 241 的新目录 `/home/thsxw/cl131/cl169_posthoc_s3/` 和本机 `T5\\cl169_seed3_posthoc_replication\\`；另外追加了真值访问记录第 12、13 条。')
P('- **真值**：只经 `H5Truth`，用途 `scoring`，只读两个字段；每颗种子各读一次，种子 3 的这一次为两个脚本共用。没有读或列出 confirmation 与 sealed。')
P('- 没有拟合或评估任何策略，没有做 CL160 的内容，没有与种子 2 比较结果。结果出来后没有改定义，也没有重跑。')
out = '\n'.join(L) + '\n'
open(os.path.join(HERE, 'REPORT_CL169.md'), 'w', encoding='utf-8', newline='\n').write(out)
print(len(L))
