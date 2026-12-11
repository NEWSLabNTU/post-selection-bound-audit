# dev 真值访问记录

| # | 时间（+08:00，241 服务器时钟） | 任务 | 用途（解锁 purpose） | 读取的字段 | 窗口数 | 解锁所用登记 SHA | 解锁文件 |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-13 11:46:52 – 11:49:36 | CL149 | `minimum_usability_gate` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 795（development matched 的 40 条 recording 的全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0；241 上的副本重算 SHA 一致） | `/home/thsxw/cl131/cl149_gate/unlock_minimum_usability_gate.json`（`fe690129…`） |
| 2 | 2026-11-13 11:58:43 – 12:08:44（打分运行，用时 10:01） | CL151 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，即 CL149 复制到 241 的副本，重算 SHA 一致） | `/home/thsxw/cl131/cl151_scoring/unlock_scoring.json`（`b41769c9…`） |
| 3 | 2026-11-13 14:05:03 – 14:12:27（后处理运行，用时 7:24） | CL152 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（同第 2 条） | `/home/thsxw/cl131/cl152_desc/unlock_scoring.json`（`b41769c9…`，CL151 解锁文件的逐字节副本） |
| 4 | 2026-11-13 15:09:23 – 15:23:00（事后探索分析运行，用时 13:37） | CL155 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（同第 2 条） | `/home/thsxw/cl131/cl155_posthoc/unlock_scoring.json`（`b41769c9…`，CL151 解锁文件的逐字节副本） |
| 5 | 2026-11-13 16:55:27 – 17:05:11（第二批事后探索分析运行，用时 9:44） | CL158 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（同第 2 条） | `/home/thsxw/cl131/cl158_posthoc2/unlock_scoring.json`（`b41769c9…`，CL151 解锁文件的逐字节副本） |
| 6 | 2026-11-13 18:38:28 – 18:44:53（事后探索分析运行，用时 6:26） | CL160 | 无（没有解锁，没有打开 H5） | 不读真值。连接的是已有的逐窗结果：CL152 `window_quantities.csv` 的 S0 Top-1 ADE（J）、H、W，以及 CL151 `actions.csv`（对账 1、4 用） | 2,915（dev 全部窗口） | 不适用 | 不适用 |
| 7 | 2026-11-14 08:47:03 – 08:47:21（门运行，用时 0:18） | CL166（**种子 3**） | `minimum_usability_gate` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 795（development matched 的 40 条 recording 的全部窗口；评估身份列表 SHA `e20e418b…`，与 CL149 相同） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0；241 上新副本重算 SHA 一致） | `/home/thsxw/cl131/formal_s20261008/gate/unlock_minimum_usability_gate.json`（`0a15b681…`） |
| 8 | 2026-11-14 约 09:03:50 – 09:10:35（包装脚本测试 1，用时 6:45） | CL167 测试 1（**种子 2**） | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，CL166 复制到 `formal_s20261008/gate/` 的副本，重算 SHA 一致） | `/home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json`（`861dbfbb…`） |
| 9 | 2026-11-14 09:11:29 – 09:16:24（打分运行，用时 4:55） | CL167（**种子 3**） | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，CL166 复制到 `formal_s20261008/gate/` 的副本，重算 SHA 一致） | `/home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json`（`861dbfbb…`） |
| 10 | 2026-11-14 09:17:28 – 09:20:32（描述量运行，用时 3:05） | CL167（**种子 3**） | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，CL166 复制到 `formal_s20261008/gate/` 的副本，重算 SHA 一致） | `/home/thsxw/cl131/formal_s20261008/cl167/unlock_scoring.json`（`861dbfbb…`） |

## 第 1 条（CL149）

- 读取路径：`cl149_gate.py gate` → `cl131.scoring.H5Truth('dev', h5, cache_v2, 'minimum_usability_gate', unlock)`。构造函数先调用 `check_split`，通过后才打开 H5；之后逐窗用 `get(window_id)` 读这两个字段。
- 真值只交给 `ego_scorer.score` 计算 S0 的损失和最低可用性门。没有计算任何动作（删除、替换）的损失或收益；账本里 S0 以外的行没有用于计算。
- CL149 没有为 `scoring`、`predictor_quality` 或其他用途生成解锁文件。
- 这是 dev 第一次接触未来真值（ssh_log #59）。

## 第 2 条（CL151）

- 读取路径：`python -m cl131.scoring`（工具包 `914a27ae…`），运行一次 → `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → `score_ledger` 对账本全部 2,915 个窗口的全部动作打分（ssh_log #61 启动）。
- 只生成了 `scoring` 用途的解锁文件；没有运行 `cl131.predictor_quality`。
- **首次查看种子 2 的 dev oracle 层汇总**（2026-11-13 约 13:20，在第 3 步计数核对和第 4 步与 CL149 对账都通过之后）。查看的内容只限 CL151 派发 §4 的白名单：
  - 计数：窗口数、可评分窗口数、动作数、L_w = 0 的窗口份额；
  - T6 残差的最大绝对值、与 CL149 对账的最大差；
  - `SUMMARY.json` 中 S0 Top-1 ADE、S0 minADE@6、oracle headroom（H_w）三个日等权汇总，及其 vehicle-day 数、recording 数、窗口数；
  - 由 `windows.csv` 数出的 H_w > 0 的窗口数、L_w ≥ 1 的窗口数。
- 计数和对账只读了 `windows.csv` 的 `window_id`、`scorable`、`J_S0_mm`、`minADE_S0_mm`、`H_w_mm`、`L_w` 几列，以及 `actions.csv` 的 `window_id` 列（只用于计数）。没有对 `actions.csv` 做任何筛选、排序、分组或查看数值。

## 第 3 条（CL152）

- 读取路径：`cl152_desc.py run`（脚本 `072fa085…`，工具包 `914a27ae…`），运行一次 → `cl131.scoring.H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → 逐窗 `get(window_id)` 读这两个字段（ssh_log #68 启动）。
- 用途：为概率加权 ADE 重算每个动作的逐模态 ADE（`ego_scorer.multimodal_metrics`），并核对重算的 Top-1 ADE 与 CL151 `actions.csv` 逐动作一致（最大差 0.0 mm）。只生成（复制）了 `scoring` 用途的解锁文件；没有运行 `cl131.predictor_quality`，没有拟合或评估任何策略。
- **查看种子 2 的 dev oracle 层描述量**（2026-11-13 约 14:20，在 CL151 对账通过、表已由脚本写出之后）。查看的内容只限 CL152 派发第 6 节的五张表（`T1_B1.csv` … `T5_B9.csv`，含名义重抽带）、`RUN_CHECKS.json`（核对最大差与对账）和 `BANDS.json`（重抽带的明细）。逐窗中间文件 `window_quantities.csv` 已取回以记录 SHA，没有另作查看或分析。

## 第 4 条（CL155）

- 读取路径：`cl155_posthoc.py`（脚本 `4ae24d7d…`，工具包 `914a27ae…`），运行一次 → `cl131.scoring.H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → 逐窗 `get(window_id)` 读这两个字段（ssh_log #73 启动）。
- 用途：为分析四重算每个动作的概率加权 ADE（`ego_scorer.multimodal_metrics` 的逐模态 ADE），并核对重算的 Top-1 ADE 与 CL151 `actions.csv` 逐动作一致（最大差 0.0 mm）。CL155 派发 §0 与补充派发 1 §1 同意本次读取。没有拟合或评估任何策略。
- **查看种子 2 的事后探索分析结果**（2026-11-13 约 15:30，对账通过之后）。查看的内容只限 CL155 的六张表（`T1_A1…` 至 `T6_extreme_cases.csv`）和 `RUN_CHECKS.json`（对账、核对与合法性）。

## 第 5 条（CL158）

- 读取路径：`cl158_posthoc2.py`（脚本 `596cd7df…`，工具包 `914a27ae…`），运行一次 → `cl131.scoring.H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → 逐窗 `get(window_id)` 读这两个字段（ssh_log #82 启动）。
- 用途：为分析丙重算每个动作的概率加权 ADE（`ego_scorer.multimodal_metrics` 的逐模态 ADE），并核对重算的 Top-1 ADE、minADE 与 CL151 `actions.csv` 逐动作一致（最大差都是 0.0 mm）。CL155 没有保存逐动作的概率加权 ADE（ssh_log #81 列出 `/home/thsxw/cl131/cl155_posthoc/` 只有汇总表），所以按 CL158 派发"数据"一节再读一次。登记依据是补充说明 3（`ebd3ebac…`）。没有调用预测器，没有拟合或评估任何策略。
- 运行前在本机查看过的、与 dev 标签有关的内容：CL152 `window_quantities.csv` 的表头和前两行数据（`head -3`，为确认列名）；CL152 `BANDS.json`、`T2_B2.csv` 中 W̄ 一行、CL155 `T4_A4_cross_metric.csv`（作为对账目标，都已在第 3、4 条的查看范围内）。
- **查看种子 2 的第二批事后探索分析结果**（2026-11-13 约 17:10，对账通过之后）。查看的内容只限 CL158 的三张表（`T1_A_swap_vs_deletion.csv`、`T2_B_worst_swap.csv`、`T3_C_constrained_headroom.csv`）和 `RUN_CHECKS.json`（对账与核对）。

## 第 6 条（CL160）

- 性质：**没有读取真值**，没有解锁，没有打开 H5，没有调用预测器。按 CL160 派发"输入"一节，把账本里 S0 前向输出（6 个模态的概率与轨迹，不含标签）与已有的逐窗结果连接，这算一次对 dev 标签的查看，所以记在这里。登记依据是补充说明 4（`bcb6868e…`）。
- 读取路径：`cl160_uncert.py`（脚本 `b7f4a583…`，工具包 `914a27ae…`），运行一次（ssh_log #86 启动）。读取：账本全部 2,915 个窗口的 S0 行（概率、轨迹；同时逐行核对 `actions.csv` 与账本动作对齐）；cache_v2 的元数据（ego v0、候选 id、天与 recording）；CL152 `window_quantities.csv`（`bb77c1e1…`）的 `S0_top1`、`H_top1`、`W_top1`、`v0_mps`、`L_w` 等列；CL151 `actions.csv`（`c7aebaa9…`）的 S0 行 `top1_mode` 与各动作的 `J_top1_mm`（对账 1：Top-1 模态；对账 4：由逐动作 J 重算 J、H、W 与 CL152 比对）。
- 运行前在本机查看过的、与 dev 标签有关的内容：CL152 `window_quantities.csv` 的表头和前两行数据（`head -c 1500`，为确认列名）；CL155 `T5_A5_concentration.csv` 中前 5%、10%、25% 的 H 份额三行（已在第 4 条的查看范围内；脚本最终不读这个文件，对账 3 只用派发里写出的三个数）。
- **查看种子 2 的 CL160 结果**（2026-11-13 约 18:50，对账通过之后）。查看的内容只限 CL160 的四张表（`T1_spearman.csv`、`T2_capture.csv`、`T3_strata_spearman.csv`、`T4_conditional_means.csv`）与 `RUN_CHECKS.json`。逐窗文件 `window_uncertainty.csv` 只含由 S0 输出算出的 u1–u5（不含标签），已取回以记录 SHA。

## 第 7 条（CL166，种子 3）

- 读取路径：`cl149_gate.py gate`（脚本 `32331495…`，未改；工具包 `914a27ae…`），运行一次 → `cl131.scoring.H5Truth('dev', h5, cache_v2, 'minimum_usability_gate', unlock)`，构造函数先调用 `check_split`，通过后才打开 H5；之后逐窗 `get(window_id)` 读这两个字段（ssh_log #127）。
- 模型输出是种子 3 的账本（`formal_s20261008/ledger`，`HEADER.json` `9657d50f…`，checkpoint `2fc343be…`），每窗只读 S0 行。真值只交给 `ego_scorer.score` 计算 S0 的各量和最低可用性门。没有计算任何动作的损失或收益；账本里 S0 以外的行没有用于计算。
- 只生成了 `minimum_usability_gate` 用途的解锁文件；没有运行 `cl131.scoring` 的打分流程和 `cl131.predictor_quality`。
- 这是种子 3 第一次接触 dev 未来真值。查看的内容只限 CL149 派发 §5 允许的门结果与 S0 汇总；`GATE_RESULT.json` 是 `score` 的完整返回值（含逐 recording/逐日的 S0 量），逐窗 S0 结果写入 `GATE_PER_WINDOW_S0.csv`。没有读种子 2 门结果以外的任何种子 2 打分或分析输出。

## 第 8 条（CL167 包装脚本测试 1，种子 2）

- 读取路径：`cl167_wrap.py`（`cb7b0d38…`）→ 原样的 `cl152_desc.py run`（`072fa085…`）→ `cl131.scoring.H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → 逐窗 `get(window_id)`（ssh_log #129 启动）。
- 用途：CL167 补充派发 1 的测试 1——用种子 2 已有的打分输出（CL151 `actions.csv` `c7aebaa9…`、`windows.csv` `01cc14ac…`、`SUMMARY.json` `2b388be6…`）重跑描述量，核对输出与 CL152 的交付逐字节相同。补充派发 1 允许这次读取。
- 查看的内容：只比较输出文件的 SHA（`t1_compare.json`），以及 `RUN_CHECKS.json` 中取值不同的键名（只有 `checks/started`、`checks/finished`）；没有查看测试 1 的任何表或数值。种子 2 的四个对账目标值出现在包装脚本的 stderr 记录里，它们与 REPORT_CL151 已报告的数相同。

## 第 9 条（CL167 打分，种子 3）

- 读取路径：`python -m cl131.scoring`（工具包 `914a27ae…`），运行一次 → `H5Truth('dev', h5, cache_v2, 'scoring', unlock)` → `score_ledger` 对种子 3 账本（`formal_s20261008/ledger`，`HEADER.json` `9657d50f…`，checkpoint `2fc343be…`）全部 2,915 个窗口的全部动作打分（ssh_log #132 启动）。
- 只生成了 `scoring` 用途的解锁文件；没有运行 `cl131.predictor_quality`。
- **首次查看种子 3 的 dev oracle 层汇总**（2026-11-14 约 09:17，在计数核对与 CL166 一致性核对都通过之后）：`SUMMARY.json` 的 S0 Top-1 ADE、S0 minADE@6、H̄ 三个日等权汇总及其天数、recording 数、窗口数，T6 最大残差，L_w = 0 份额；由 `windows.csv` 数出的 H_w > 0 与 L_w ≥ 1 的窗口数。计数只读了 `windows.csv` 的 `window_id`、`scorable` 列和 `actions.csv` 的 `window_id` 列；一致性核对只读了 795 个 matched 窗口的 `J_S0_mm`、`minADE_S0_mm`。

## 第 10 条（CL167 描述量，种子 3）

- 读取路径：`cl167_wrap.py`（`cb7b0d38…`）→ 原样的 `cl152_desc.py run`（`072fa085…`）→ `H5Truth('dev', h5, cache_v2, 'scoring', unlock)` → 逐窗 `get(window_id)` 读这两个字段（ssh_log #136 启动）。用途：概率加权 ADE 需要的逐模态 ADE，并逐动作核对重算的 Top-1 ADE、minADE 与种子 3 `actions.csv`（`1852e475…`）一致（最大差 0.0 mm）。没有拟合或评估任何策略。
- **查看种子 3 的 dev oracle 层描述量**（2026-11-14 约 09:21，对账通过、表已由脚本写出之后）：五张表（`T1_B1.csv` … `T5_B9.csv`）、`RUN_CHECKS.json`、`BANDS.json`（带的可用性、q 的范围、带中心与点值之差）、`PREFLIGHT.json`。逐窗中间文件 `window_quantities.csv` 已取回以记录 SHA，没有另作查看或分析。

## 第 11 条（CL168，种子 2 与种子 3 的跨种子分析）

- 性质：**没有读取真值**，没有解锁，没有打开 H5，没有调用预测器。按 CL168 派发"输入"一节，把两颗种子已有的逐动作打分输出连接起来，这算一次对 dev 标签的查看，所以记在这里。
- 读取路径：`cl168_cross.py`（`ed64ad2a…`），运行一次（ssh_log #142 启动，2026-11-14 09:48:24 +08:00）。读取：种子 2 CL151 `actions.csv`（`c7aebaa9…`）与 `windows.csv`（`01cc14ac…`），种子 3 CL167 `actions.csv`（`1852e475…`）与 `windows.csv`（`7681e70a…`）的 `window_id`、`a_type`、`o_slot`、`o_id`、`i_id`、`J_top1_mm`、`D_mm` 列及逐窗的 `H_w_mm`、`J_S0_mm`、`L_w`、`n_occ`、`best_swap`、`max_G_del_mm`、天与 recording。另读登记的城市表与 `stat_inference.py`（名义带）。
- 运行前在本机查看过的、与 dev 标签有关的内容：CL152、CL167 `T1_B1.csv` 中 H̄ 与 H̄^del 两行（作对账目标，已在第 3、10 条的查看范围内）；两份 `windows.csv` 的表头与第一行数据（为确认列名）。
- **查看两颗种子的跨种子结果**（2026-11-14，对账之后）：CL168 的四张表（`T1_H_consistency.csv`、`T2_D_within.csv`、`T3_oracle_transfer.csv`、`T4_supplement_posthoc.csv`）、`RUN_CHECKS.json`、`BANDS.json`。逐窗文件 `window_cross.csv` 取回以记录 SHA。

## 第 12 条（CL169 包装脚本测试用的真值读取，种子 2）

- 读取路径：`cl169_store.py`（`cfdd44d3…`，工具包 `914a27ae…`），运行一次（ssh_log #140 启动；2026-11-14 09:48:13 – 09:51:01 +08:00）→ `cl131.scoring.H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，构造函数先 `check_split`（登记 SHA `9bc95cf8…`，解锁文件 `b41769c9…`），通过后才打开 H5 → 种子 2 账本（`formal_s20261007/ledger`，`HEADER.json` `26583fe3…`）全部 2,915 个窗口逐窗 `get(window_id)` 一次，只读 `center_gt_trajs`、`center_gt_trajs_mask`。
- 用途：CL169 派发要求包装脚本先用种子 2 的输入运行、核对结果与 CL155、CL158 的原交付相同（测试 1），并把一个对账目标改错、核对报错退出（测试 2）。真值只交给原样的 `ego_scorer.multimodal_metrics`，逐动作得到 Top-1 ADE、逐模态 ADE、minADE@6 与概率加权 ADE，存为 241 上的 `/home/thsxw/cl131/cl169_posthoc_s3/store/store_s2.npz`（`b229a8cd…`，1,688,922 个动作；不含真值坐标，只含 30 帧掩码）。测试 1、测试 2 的四次运行都从这份存储读逐动作指标，没有再打开 H5。没有调用预测器，没有拟合或评估任何策略。
- 查看的内容：测试 1 只比较输出文件的 SHA 与 `RUN_CHECKS.json` 中取值不同的键名（只有 `started`、`finished`）；测试 2 只看包装脚本的退出码与 `reconcile` 中不通过的项名。这些种子 2 取值都已在第 4、5 条的查看范围内。

## 第 13 条（CL169，种子 3 的两批事后探索分析）

- 读取路径：同第 12 条的 `cl169_store.py`，在测试 1、2 都通过之后运行一次（ssh_log #140 启动的同一个 `run.sh`；2026-11-14 09:51:57 – 09:54:40 +08:00）→ `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（解锁文件 `861dbfbb…`）→ 种子 3 账本（`formal_s20261008/ledger`，`HEADER.json` `9657d50f…`，checkpoint `2fc343be…`）全部 2,915 个窗口逐窗 `get(window_id)` 一次，只读这两个字段。逐动作指标存为 `/home/thsxw/cl131/cl169_posthoc_s3/store/store_s3.npz`（`75d2963f…`），留在 241。
- 用途：CL169 派发"真值"一节——为 CL155 分析四、CL158 分析丙的逐动作概率加权 ADE，两个脚本共用，只读一次。随后原样的 `cl155_posthoc.py`（读法甲、乙）与 `cl158_posthoc2.py`（读法甲、乙）共四次运行都经包装脚本从这份存储读逐动作指标，逐动作核对重算的 Top-1 ADE、minADE 与种子 3 `actions.csv`（`1852e475…`）一致（最大差 0.0 mm）。没有调用预测器，没有拟合或评估任何策略。
- **查看种子 3 的事后探索结果**（2026-11-14 约 10:05，对账全部通过之后）：CL155 六张表与 CL158 三张表（两种读法各一份）、四份 `RUN_CHECKS.json`、包装脚本记录。没有读种子 2 的任何结果用于比较。

## 第 14 条（CL172，种子 2 与种子 3 的 B7 可加性与 B8 廉价估计器）

- 性质：**没有读取真值**，没有解锁，没有打开 H5，没有调用预测器。输入只有 CL169 留在 241 的逐动作指标存储 `store_s2.npz`（`b229a8cd…`）、`store_s3.npz`（`75d2963f…`），以及两颗种子的窗口表（CL152 `window_quantities.csv` `bb77c1e1…`、CL167 `window_quantities.csv` `31e802aa…`）。这些都是由 dev 标签算出的量，所以记作一次对 dev 标签的查看。
- 顺序：抽样器（`cl172_sampler.py` `e4afc1bb…`）在打开任何存储之前写定、测试并以 SHA 绑定（`SAMPLER_BINDING.md`，2026-11-14 11:01）。之前只读了窗口表的 `window_id`、`L_w`、`n_occ`、`vehicle_day`、`recording_id` 几列来计数。
- 运行：`cl172_run.py` 每颗种子运行两次（ssh_log #152 启动，11:40–11:56 +08:00），两次的结果文件逐字节相同；对账全部通过。
- **查看种子 2、种子 3 的 B7、B8 结果**（2026-11-14 约 12:00，对账通过之后）：`SUMMARY_s2.csv`、`SUMMARY_s3.csv`、`RUN_CHECKS_*.json`；逐窗口文件 `PER_WINDOW_B7_*.csv`、`PER_WINDOW_B8_*.csv` 取回以记录 SHA。

## 第 15 条（CL176，补充说明 5：两颗种子之间换出、换入效应的一致性与迁移收益的可加拆分）

- 性质：**没有读取真值**，没有解锁，没有打开 H5，没有调用预测器。输入只有 CL169 的逐动作指标存储 `store_s2.npz`（`b229a8cd…`）、`store_s3.npz`（`75d2963f…`），两颗种子的窗口表（`bb77c1e1…`、`31e802aa…`），CL172 的 `PER_WINDOW_B7_s2.csv`（`816586c3…`）、`PER_WINDOW_B7_s3.csv`（`a40228d9…`），以及 CL168 的 `T3_oracle_transfer.csv`（`44e693ac…`）。这些都是由 dev 标签算出的量，所以记作一次查看。依据：补充说明 5（`ee328110…`）。
- 顺序：代码（`cl176_cross.py` `20dabc5a…`）在打开任何存储之前写定，在合成表上测试通过，并以 SHA 绑定（`CODE_BINDING.md`，2026-11-14 14:21）。
- 运行：并行运行两次（ssh_log #162 启动，14:21 +08:00），两次的结果文件逐字节相同；对账全部通过。
- **查看结果**（2026-11-14 约 14:25，对账通过之后）：`T1_effect_agreement.csv`、`T2_transfer_split.csv`、`T3_checks.csv`、`RUN_CHECKS.json`、`BANDS.json`；逐窗口文件 `PER_WINDOW_CL176.csv` 取回以记录 SHA。

## 第 16 条（CL178，登记 B6：ego 与非 ego 的基线 ADE，种子 2 与种子 3）

- 用途：**B6**（冻结稿 `9bc95cf8…` 乙部 B6）。解锁用途 `scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，解锁文件 `/home/thsxw/cl131/cl178_b6/unlock_scoring.json`（`861dbfbb…`，与 CL167 的解锁文件内容相同；`registration_path` 指向 `formal_s20261008/gate/` 的冻结稿副本，重算 SHA 一致）。
- 读取路径：`cl178_b6.py run`（`ad152d17…`，工具包 `914a27ae…`）。先只读白名单输入字段完成全部前向，然后 `check_split('dev', 'scoring', unlock)`，通过后再打开 H5，按组名读取 `center_gt_trajs`、`center_gt_trajs_mask` 两个字段（ssh_log #166 启动，2026-11-14 约 15:01–15:20 +08:00）。
- 范围：新 dev H5（`ab698b23…34fa`）全部 33,678 条记录——ego 2,915 条（其中的真值此前已由 CL149/CL151/CL167 读过）与**非 ego 的 VEHICLE 目标 30,763 条（首次读取）**。每颗种子运行两次（种子 2 在 GPU0、种子 3 在 GPU1，并行），共四次读取；两次的结果文件逐字节相同。
- 只用于 ego_scorer 计算 S0 的 Top-1 ADE 与 minADE@6；没有计算任何动作的损失或收益，没有运行 `cl131.predictor_quality`，没有拟合或评估任何策略。
- **查看结果**（2026-11-14 约 15:22，ego 对账通过之后）：两颗种子的 `SUMMARY.json`（B6 的日等权均值、ego 的名义带、计数、对账与掩码计数）和 `PREFLIGHT.json`。逐记录文件 `records.csv` 留在 241，只记录 SHA，没有另作查看或分析。

## 第 17 条（补记：审查方 2026-11-14 17:4x 在本机重算 L_w ≥ 32 的三个均值，种子 2 与种子 3）

- 性质：**没有读取真值**，没有解锁，没有打开 H5，没有调用预测器。由 CL189（派发 `96b2d49b…` §5，补充 01 `ea890acb…`）补记。
- 读取：审查方在本机读 CL152 `results/out/window_quantities.csv`（`bb77c1e1…`，种子 2）与 CL167 `results/out/window_quantities.csv`（`31e802aa…`，种子 3），在 L_w ≥ 32 的 1,445 个窗口上重算 `Hdel_top1`、`H_top1`、`H_same` 的三级聚合均值：种子 2 为 36.6317 / 78.9971 / 68.5028 mm，种子 3 为 33.8237 / 83.5433 / 68.1783 mm。
- 用途：论文 §6.2 选项数对齐比较的数值溯源。
- 时间：2026-11-14 17:4x（+08:00，审查方）；本条于同日 CL189 执行时追加。

## 第 18 条（CL189，包装脚本验收：种子 2 与种子 3 的回放与角色互换）

- 性质：**没有读取真值**，没有解锁，没有打开 H5，没有调用预测器。依据：CL189 派发（`96b2d49b…`）§5 与补充 01（`ea890acb…`）。
- 读取路径：`cl189_real_tests.py`，经 `wrap_cl168.py` 调用原样的 `cl168_cross.py`（`ed64ad2a…`），经 `wrap_cl176.py` 调用原样的 `cl176_cross.py`（`20dabc5a…`），共六次运行（ssh_log #173 启动，2026-11-14 19:12 +08:00）。输入：
  - 种子 2、3 的 `actions.csv`（`c7aebaa9…`、`1852e475…`）与 `windows.csv`（`01cc14ac…`、`7681e70a…`）；
  - CL169 的 `store_s2.npz`、`store_s3.npz`（`b229a8cd…`、`75d2963f…`）；
  - 两颗种子的 `window_quantities.csv`（`bb77c1e1…`、`31e802aa…`）；
  - CL172 的 B7 逐窗表（`816586c3…`、`a40228d9…`）；
  - CL168 的 T3、T4，CL152、CL167 的 `T1_B1.csv`（对账目标）。
- 用途：包装脚本验收，包括回放（与 CL168、CL176 原交付逐字节比较）、改错对账目标、两个脚本的种子角色互换。比较逐项进行；表中的数都是由 dev 标签算出的量，所以记作一次查看。
- **查看结果**（2026-11-14 约 19:14）：`REAL_TESTS.json`（各项比较的通过与否、不一致行数、被排除的字段名、`read_t3` 的等价与差异），以及各次运行的 `WRAPPER_VALUES.json`。没有对表中数值另作分析。
