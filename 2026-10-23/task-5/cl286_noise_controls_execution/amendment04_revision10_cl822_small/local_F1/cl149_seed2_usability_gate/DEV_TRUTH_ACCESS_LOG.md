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

## 第 19 条（CL181 最低可用性门，种子 1）

- 用途：`minimum_usability_gate`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，复制到 241 `formal_s20261006/gate/` 后重算一致），解锁文件 `/home/thsxw/cl131/formal_s20261006/gate/unlock_minimum_usability_gate.json`（`8189fe2c…`）。
- 时间：2026-11-16 05:20:43 – 05:20:56（+08:00，241 服务器时钟；门运行，用时 0:13），ssh_log #202。
- 读取路径：`cl149_gate.py gate`（`32331495…`，未改；工具包 `914a27ae…`），运行一次 → `cl131.scoring.H5Truth('dev', h5, cache_v2, 'minimum_usability_gate', unlock)`，构造函数先调用 `check_split`，通过后才打开 H5；之后逐窗 `get(window_id)` 读这两个字段。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段；795 个窗口（development matched 的 40 条 recording；评估身份列表 SHA `e20e418b…`，与 CL149、CL166 相同）。
- 模型输出是种子 1 的账本（`formal_s20261006/ledger`，`HEADER.json` `7feb17bc…`，checkpoint `84e51bcd…`），每窗只读 S0 行。真值只交给 `ego_scorer.score` 计算 S0 各量和最低可用性门；没有计算任何动作的损失或收益。
- 这是种子 1 第一次接触 dev 未来真值。查看的内容只限 CL149 派发 §5 允许的门结果与 S0 汇总（`GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv`）。由 CL221 无人值守链执行（用户补充 01 `9b26e358…` 允许追加本记录）。

## 第 20 条（CL182 打分，种子 1）

- 用途：`scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，CL181 复制到 241 `formal_s20261006/gate/` 的副本，重算一致），解锁文件 `/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json`（`a9b85f65…`）。
- 时间：2026-11-16 05:26:50 – 05:34:55（+08:00，241 服务器时钟；打分运行，用时 8:05），ssh_log #204 启动。
- 读取路径：`cl131.scoring`（工具包 `914a27ae…`，参数同 CL151 / CL167），运行一次 → `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → 逐窗 `get(window_id)`。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段；2,915 个窗口（dev 全部）。
- 模型输出是种子 1 的账本（`formal_s20261006/ledger`，`HEADER.json` `7feb17bc…`，checkpoint `84e51bcd…`）。输出 `actions.csv`（`016a2ac9…`）、`windows.csv`（`e4bf7669…`）、`SUMMARY.json`（`62b05549…`）留在 241。
- 查看的内容：计数（窗口、动作、逐窗动作数）与 `cl167_consistency.py` 对 CL181 门结果的一致性核对（795 窗）。由 CL221 无人值守链执行。

## 第 21 条（CL182 描述量，种子 1）

- 用途：`scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，解锁文件 `/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json`（`a9b85f65…`，同第 20 条）。
- 时间：2026-11-16 05:41:16 – 05:59:22（+08:00，241 服务器时钟；描述量运行，用时 18:05），ssh_log #214 启动。
- 读取路径：`cl167_wrap.py`（`cb7b0d38…`）→ 原样的 `cl152_desc.py run`（`072fa085…`）→ `cl131.scoring.H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，先 `check_split` 再打开 H5 → 逐窗 `get(window_id)`。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段；2,915 个窗口。
- 输入：种子 1 账本（`HEADER.json` `7feb17bc…`）与第 20 条的打分输出（`actions.csv` `016a2ac9…`、`windows.csv` `e4bf7669…`、`SUMMARY.json` `62b05549…`）。
- 查看的内容：`RUN_CHECKS.json` 的对账（H̄、S0 Top-1 ADE、S0 minADE@6、H_w > 0 的窗口数，四项相同）与五张表、`BANDS.json`、`PREFLIGHT.json`；`window_quantities.csv`（`a76776ad…`）留在 241，取回以记录 SHA。由 CL221 无人值守链执行。

## 第 22 条（CL182 逐动作存储，种子 1）

- 用途：`scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，解锁文件 `/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json`（`a9b85f65…`）。
- 时间：2026-11-16 06:03:40 – 06:11:52（+08:00，241 服务器时钟；存储运行，用时约 8:12），ssh_log #215 启动的 `posthoc/run.sh` 第 2 阶段。
- 读取路径：`cl169_store.py`（`cfdd44d3…`，工具包 `914a27ae…`），运行一次 → `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`，构造函数先 `check_split`，通过后才打开 H5 → 种子 1 账本（`HEADER.json` `7feb17bc…`）全部 2,915 个窗口逐窗 `get` 一次。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段。真值只交给原样的 `ego_scorer.multimodal_metrics`；存下逐动作 Top-1 ADE、概率加权 ADE、minADE@6、Top-1 模态、逐模态 ADE 与参数指纹，逐窗 30 帧掩码，不存真值坐标。
- 输出 `store_s1.npz`（`f9cf770e…`）留在 241 `/home/thsxw/cl131/formal_s20261006/cl182/posthoc/store/`。不能与第 20 条共用（`cl131.scoring` 是单独的进程，不保存逐模态 ADE），按 CL169 另读一次。
- 查看的内容：`cl182_store_check.py` 的核对结果（与 `actions.csv` 逐值相等、动作身份与顺序与账本一致）。由 CL221 无人值守链执行。

## 第 23 条（CL182 B6 第 1 次运行，种子 1）

- 用途：**B6**（冻结稿 `9bc95cf8…` 乙部 B6）；解锁用途 `scoring`，登记 SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`，解锁文件 `/home/thsxw/cl131/formal_s20261006/cl182/unlock_scoring.json`（`a9b85f65…`）。
- 时间：2026-11-16 06:01:09 – 06:09:29（+08:00，241 服务器时钟；run1，用时 8:20），ssh_log #233 启动。
- 读取路径：`cl178_b6.py run`（`ad152d17…`，原样）。先只读白名单输入字段完成全部前向，然后 `check_split('dev', 'scoring', unlock)`，通过后再打开 H5，读 `center_gt_trajs`、`center_gt_trajs_mask` 两个字段。
- 范围：新 dev H5（`ab698b23…34fa`）全部 33,678 条记录（ego 2,915 条与非 ego 的 VEHICLE 目标 30,763 条）；模型为种子 1 checkpoint `84e51bcd…`；ego 对账目标为种子 1 的 `window_quantities.csv`（`a76776ad…`）。
- 只用于 ego_scorer 计算 S0 的 Top-1 ADE 与 minADE@6；没有计算任何动作的损失或收益。

## 第 24 条（CL182 B6 第 2 次运行，种子 1）

- 同第 23 条，第二次独立运行：2026-11-16 06:09:29 – 06:18:20（run2，用时 8:51），同一解锁文件、同一输入，再读一次全部 33,678 条记录的两个字段。
- 两次运行的 `records.csv`（`efa91ff7…`）与 `SUMMARY.json`（`f3bac5ae…`）逐字节相同（`cmp_rc=0`）。
- **查看结果**（2026-11-16 约 06:20，两次比较之后）：`SUMMARY.json`（B6 的日等权均值、ego 名义带、计数、对账与掩码计数）与 `PREFLIGHT.json`。`records.csv` 留在 241，只记录 SHA。

## 第 25 条（CL182 第 2b 节：CL155、CL158 事后分析在种子 1 上的重复，及包装脚本回放测试）

- 性质：**没有读取真值**，没有打开 H5（包装脚本的 `StoredTruth` 只调用 `check_split`，`get` 返回存储值）。
- 包装脚本测试（补充说明 7 第 4 项，2026-11-16 约 05:44–06:03）：用 CL169 留在 241 的 `store_s2.npz`（`b229a8cd…`）、`store_s3.npz`（`75d2963f…`）回放种子 2、种子 3（读法甲、乙），与 CL155、CL158、CL169 原交付比较字节；种子 2 的对账目标故意改错一个，看退出码。查看的内容只限比较结果（SHA 是否相同、`RUN_CHECKS.json` 中取值不同的键名）与退出码。
- 种子 1 运行（06:13:46 – 06:15:57）：经 `cl169_wrap155.py`、`cl169_wrap158.py` 从第 22 条的 `store_s1.npz` 回放，原样的 `cl155_posthoc.py`、`cl158_posthoc2.py` 各按读法甲、乙运行一次。
- **查看结果**（2026-11-16 约 06:20，对账全部通过之后）：种子 1 的 CL155 六张表、CL158 三张表（两种读法）与四份 `RUN_CHECKS.json`；三颗种子并列汇总表只并列 CL155、CL158、CL169 已交付的表与本次种子 1 的表，不计算差异。由 CL221 无人值守链执行。

## 第 26 条（CL231 R-own：策略阶段真实标签运行，主结果）

- 用途：**策略阶段真实标签运行**（派发 `PROMPT_CL231_policy_stage_real_run.md` `2778cfc7…d016`；策略阶段登记 v1.0 `3e59ed99…`、补充说明 01–04、代码冻结记录 v1.2 `3d809ffc…`）。
- 读取对象：真实标签表 241 `/home/thsxw/cl131/cl183_seed1/table_real/`，表头 `HEADER.json` SHA **`851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149`**（D `120beefd…`、Gdel `a0503572…`、JS0 `b1c858d7…`、switch `19273799…`）。这张表由 dev 真值算出；本次**没有读真值 H5，没有调用 `check_split`**。
- 解锁文件：`/home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json`，SHA **`ca2992dbcd681d4cf53576b54c542bdf33e08bfea0835597b97250a9d8f29342`**（审查方签发，原样复制，复制后核对）；经环境变量 `CL162_REAL_LABEL_UNLOCK` 传入 v1.2（tar `50755975…`）。
- 时间：2026-11-16 13:36:29 – 22:19:19（+08:00，241 服务器时钟；用时 8:42:49），ssh_log #265 启动；`own_rc=0`。
- 命令：`--label-variant` 不传（own），不限策略，`--delta 3.1852250056378315`，输出 `/home/thsxw/cl131/policy_real_cl231/runs/own/`。

## 第 27 条（CL231 R-add：G_direct 标签变体诊断 V-add）

- 用途：策略阶段真实标签运行（补充说明 04 的 V-add 诊断；主结果不取本次）。表头 SHA `851b774a…0149`，解锁文件 SHA `ca2992db…9342`（同第 26 条）。不读真值 H5，不调用 `check_split`。
- 时间：2026-11-16 22:19:19 – 2026-11-17 03:34:06（+08:00，241 时钟；用时 5:14:46），由第 26 条同一驱动脚本在 own 完成且 rc = 0 后启动；`add_rc=0`。
- 命令：`--label-variant additive --policies G_direct --out runs/add_main --diag-out runs/diag_additive`；主 G_direct 6 个文件与 own 逐字节相同。

## 第 28 条（CL231 R-loso：G_direct 标签变体诊断 V-loso）

- 用途：同第 27 条（V-loso）。表头 SHA `851b774a…0149`，解锁文件 SHA `ca2992db…9342`。不读真值 H5，不调用 `check_split`。
- 时间：2026-11-17 03:34:10 – 08:28:23（+08:00，241 时钟；用时 4:54:13）；`loso_rc=0`。
- 命令：`--label-variant loso_mean --policies G_direct --out runs/loso_main --diag-out runs/diag_loso_mean`；主 G_direct 6 个文件与 own 逐字节相同。

## 第 29 条（CL231：第一次查看策略收益）

- 时间：**2026-11-17 09:16（+08:00，本机时钟）**。三次运行全部结束、取回文件并核对 SHA 及第 2 节 CONFIG、6 个文件逐字节相同之后，第一次打开 `report_P7.json`（阳性对照 `status` 等）。此前运行期间只看过运行日志的进度行（步骤名、用时、内存）与驱动脚本状态，没有看任何收益数值。
- 查看的内容：R-own 的 `report_P7.json`、`report_P8.json`、`selection/`；两个 `--diag-out` 的 `report_diag.json`、`paired_diff_days.csv`。由 CL231 报告 `T5\cl231_policy_stage_real_run\REPORT_CL231.md` 照登记清单列出。

## 第 30 条（CL240 AC：账面核对，未读真值）

- 性质：**没有读取真值 H5，没有调用 `check_split`**。用途：安慰剂真值检验，规格 `dea61bbb8651bafcfbd70d1942a4f6f17f48302bc1ed96b3b47114dc02502cb7` 第 5 节 AC（派发 `PROMPT_CL240_placebo_truth_and_accounting.md` `e0a5a7ba…6964`）。
- 读取对象：真实标签表 241 `/home/thsxw/cl131/cl183_seed1/table_real/`（表头 `851b774a…0149`），经冻结的 v1.2 入口 `cl162.labels.open_label_table` 与现有解锁文件 `policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json`（`ca2992db…9342`，原处只读，未复制、未修改）；CL231 `runs/own/` 的动作文件、`Esel_scores_s*.npy`、`report_P7.json`、`report_P8.json`、`selection/`；三颗种子的账本索引与窗口表（只用于动作计数）。
- 时间：2026-11-17 11:21:01 – 11:23:39（+08:00，241 时钟；含合成测试与干跑），ssh_log #311 启动。同一阶段的干跑用真实账本 + 合成替身真值（每 25 个窗口取 1 个），不构造 H5Truth、不调用 `check_split`。
- 查看的内容：AC 五项结果（`AC.json`）与干跑的过程检查（不含任何真值量）。

## 第 31 条（CL240 PT-1 至 PT-5：安慰剂真值检验，三颗种子各一次 dev 真值读取）

- 用途：**安慰剂真值检验，规格 `dea61bbb8651bafcfbd70d1942a4f6f17f48302bc1ed96b3b47114dc02502cb7`**（派发 `PROMPT_CL240_placebo_truth_and_accounting.md` `e0a5a7ba…6964`）。代码在读取前冻结（`T5\cl240_placebo_truth_and_round2\CODE_FREEZE_CL240.md`；`cl240_run.py` `59f038e0…`、`cl240_core.py` `00ddbf73…`、`config_real.json` `bdbf3f86…`、tar `8553bea2…`）。
- 读取路径：`cl240_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`——构造函数先 `check_split`，通过后才打开 H5——再按排序后的窗口顺序逐窗 `get` 一次。照现行规则使用各种子已有的解锁文件（用途 `scoring`，登记 SHA `9bc95cf8…90fd`）：种子 1 `formal_s20261006/cl182/unlock_scoring.json`（`a9b85f65…`）、种子 2 `cl151_scoring/unlock_scoring.json`（`b41769c9…`）、种子 3 `formal_s20261008/cl167/unlock_scoring.json`（`861dbfbb…`）。没有新建解锁文件或登记绑定。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段；三颗种子的账本（`7feb17bc…`、`26583fe3…`、`9657d50f…`）。
- 真值坐标与误差场 e 只在 241 的同一进程内存中参与计算，不写入任何文件、不取回本机；输出只含规格列出的聚合量与逐窗标量。
- 时间与查看：见下方补记。
- 补记（第 31 条）：时间 2026-11-17 11:26:05 – 11:55:41（+08:00，241 服务器时钟；用时 29:36），ssh_log #314 启动 `cl240_placebo/real/run2.sh`，rc = 0。每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。运行内对账全部通过（重算 J(S0)、H、W、H^del 与已交付窗口表逐窗最大差 ≤ 1.2e-12 mm；PT-4 全窗口迁移比与 CL168 相差 ≤ 1e-16）。
- **查看结果**（2026-11-17 约 11:57，本机时钟，取回文件并核对 SHA 与 `RUN_CHECKS.json` 之后）：`SUMMARY.json`、`RUN_CHECKS.json`、逐窗标量文件。由 `T5\cl240_placebo_truth_and_round2\REPORT_CL240.md` 列出。

## 第 32 条（CL243：速度层误差先验的插值选择，三颗种子各一次 dev 真值读取）

- 用途：**速度层误差先验的插值选择，规格 `12523913cdda32bdc0fa28ac09a0eea1d57da9f6d98bdfcee3000e06e574020a`**（派发 `PROMPT_CL243_stratum_prior_lower_bound.md` `dffa2774…aae4`）。代码在读取前冻结（`T5\cl243_stratum_prior_lower_bound\CODE_FREEZE_CL243.md`；`cl243_run.py` `deae4c14…`、`cl243_core.py` `5ed1a8ce…`、`cl240_core.py` `00ddbf73…`、`config_real.json` `005b8e8f…`、tar `7feaa746…`）。
- 读取路径：`cl243_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240 所用的各种子评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 同一进程还经冻结的 v1.2 入口 `open_label_table` 读真实标签表（`851b774a…`，CL231 解锁文件 `ca2992db…` 原处只读），用于实现收益、U、带与 P6 选择，并与本次由真值重算的收益逐值核对。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。真值坐标与误差场 e 只在 241 进程内存中，不写入任何文件；输出含速度层的平均误差曲线（规格第 3 节要求的先验，聚合量）。
- 先于本条：同一目录的干跑（ssh_log #319，2026-11-17 12:16–12:29），合成替身真值，不构造 H5Truth、不调用 `check_split`。
- 时间与查看：见下方补记。
- 补记（第 32 条）：时间 2026-11-17 12:32:01 – 13:00:26（+08:00，241 服务器时钟；用时 28:26），ssh_log #322 启动 `cl243_prior/real/run2.sh`，rc = 0。每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口）；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。运行内核对全部通过：由本次真值重算的收益与标签表 D / Gdel / JS0 逐值最大差 ≤ 2.7e-12 mm；ē = e 时"D̂ > 0"版本的 U 与 H̄ 相差 0.0。
- **查看结果**（2026-11-17 约 14:01，本机时钟；运行结束时用户离线，期间无人查看）：取回文件并逐个核对 SHA 之后，查看 `SUMMARY.json`、`RUN_CHECKS.json`、逐窗动作文件。由 `T5\cl243_stratum_prior_lower_bound\REPORT_CL243.md` 列出。

## 第 33 条（CL244：直接修正与便宜版插值选择，三颗种子各一次 dev 真值读取）

- 用途：**直接修正与便宜版插值选择，规格 `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef`**（派发 `PROMPT_CL244_correction_cheap_spi_ensemble.md` `7e91b058…892f`；裁定 `RULING_CL244_STOP_01_by_reviewer.md` `36e82f8b…7419`）。代码在读取前冻结（`T5\cl244_correction_cheap_spi_ensemble\CODE_FREEZE_CL244.md`；`cl244_run.py` `667a4efa…`、`cl244_core.py` `97c93bf4…`、tar `3e700920…`）。
- 读取路径：`cl244_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240 / CL243 所用的评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。三种子集成在同一进程内用三颗种子的 S0 输出与同一份 ego 真值完成。
- 同一进程还经 v1.2 `open_label_table` 读真实标签表（`851b774a…`，CL231 解锁文件 `ca2992db…` 原处只读），并读 CL243 的输出用于逐值复现核对。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。真值坐标与误差场 e 只在 241 进程内存中，不写入任何文件；输出只含聚合量、逐窗标量与每折选出的 λ、α。
- 先于本条：ssh_log #327 的合成测试、CL243 回放（不读真值）与干跑（合成替身真值，不构造 H5Truth、不调用 `check_split`）。
- 时间与查看：见下方补记。
- 补记（第 33 条）：时间 2026-11-17 15:29:14 – 16:19:34（+08:00，241 服务器时钟；用时 50:21），ssh_log #332 启动 `cl244_corr/real/run2.sh`，rc = 0。每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。运行内核对全部通过：重算收益与标签表 D 最大差 ≤ 2.7e-12 mm；复算的 CL243 S-PI 动作逐窗相同，C-mean 与 CL243 C-PI 收益最大差 ≤ 1.1e-12 mm。
- **查看结果**（2026-11-17 约 16:20，本机时钟；取回文件并逐个核对 SHA 之后）：`SUMMARY.json`、`RUN_CHECKS.json`、逐窗文件。由 `T5\cl244_correction_cheap_spi_ensemble\REPORT_CL244.md` 列出。

## 第 34 条（CL245：修正后的选择，三颗种子各一次 dev 真值读取）

- 用途：**修正后的选择，规格 `097348a29e994a90f1d1739c153f27b9274ec7e0f818d85b4475344e9c933e0e`**（派发 `PROMPT_CL245_selection_after_correction.md` `fa7f1045…733d`）。代码在读取前冻结（`T5\cl245_selection_after_correction\CODE_FREEZE_CL245.md`；`cl245_run.py` `8619be90…`、`cl245_core.py` `d41f915f…`、tar `18d29fab…`）。
- 读取路径：`cl245_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240 / CL243 / CL244 所用的评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 同一进程还读真实标签表（经 v1.2 `open_label_table`，CL231 解锁文件 `ca2992db…` 原处只读，仅用于逐值核对），以及 CL240、CL244 的输出（逐值复现核对）。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。e、r 与真值坐标只在 241 进程内存中，不写入任何文件；输出只含聚合量、逐窗标量与每折选出的 λ、α、τ*。
- 先于本条：ssh_log #337 的合成测试、CL244 回放（不读真值）与干跑（合成替身真值，不构造 H5Truth、不调用 `check_split`）。
- 时间与查看：见下方补记。
- 补记（第 34 条）：时间 2026-11-17 17:38:06 – 19:03:56（+08:00，241 服务器时钟；用时 1:25:50），ssh_log #346 启动 `cl245_corr2/real/run2.sh`，rc = 0。每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。运行内核对全部通过：基线与 CL244 C-med P10 逐位相同；ẽ = 0 的 A 节与 CL240 交付的汇总和逐窗文件逐位相同；重算收益与标签表 D 最大差 ≤ 2.7e-12 mm。
- **查看结果**（2026-11-17 约 19:05，本机时钟；取回文件并逐个核对 SHA 之后）：`SUMMARY.json`、`RUN_CHECKS.json`、逐窗文件。由 `T5\cl245_selection_after_correction\REPORT_CL245.md` 列出。

## 第 35 条（CL247：偏差来源与原生重排序，三颗种子各一次 dev 真值读取）

- 用途：**偏差来源与原生重排序，规格 `310613e7…`**（`SPEC_CL247_v1_0.md` `310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f`；派发 `PROMPT_CL247_bias_audit_native_rerank.md` `681aec79…84d2`）。代码在读取前冻结（`T5\cl247_bias_audit_native_rerank\CODE_FREEZE_CL247.md`；`cl247_run.py` `5ecfe8d7…`、`cl247_core.py` `4234d407…`、`config_real.json` `391d9aff…`、tar `2a0031d5…`）。
- 读取路径：`cl247_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240 / CL243 / CL244 所用的评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 同一进程还经 v1.2 `open_label_table` 读真实标签表（`851b774a…`，CL231 解锁文件 `ca2992db…` 原处只读），用于 S-PI 各版本的实现收益与逐值核对；读 CL244 的输出用于逐值复现核对；读 cache_v2 的 ego 观测历史（不含未来）。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本（S0 行的 6 个模态与概率、全部替换动作）。e、真值坐标与 CV 预测只在 241 进程内存中，不写入任何文件；输出只含聚合量、第 3 节剖面（聚合曲线）、逐窗标量与每折选出的 τ*。
- 先于本条：ssh_log #348 / #354 / #376 的合成测试、CL244 回放（不读真值）与干跑（合成替身真值，不构造 H5Truth、不调用 `check_split`）。
- 时间与查看：见下方补记。
- 补记（第 35 条）：时间 2026-11-17 19:57:44 – 21:40:48（+08:00，241 服务器时钟；用时 1:43:03），ssh_log #379 启动 `cl247_bias/real/run2.sh`，rc = 0。每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。运行内核对全部通过：重算收益与标签表 D 最大差 ≤ 2.7e-12 mm；Dsw + Din 与 D(a) 最大差 ≤ 5.7e-14 mm（与标签表 ≤ 1.4e-12）；复算的 CL244 S-PI P10 动作逐窗相同，C-med(P10) 收益最大差 0.0，二者 U 与配对差 1 逐位相同；通用网格与 v1.2 候选表最大差 0.0。
- **查看结果**（2026-11-17 约 21:45，本机时钟；取回文件并逐个核对 SHA 之后，ssh_log #395）：`SUMMARY.json`、`PROFILES.json`、`RUN_CHECKS.json`、逐窗文件。由 `T5\cl247_bias_audit_native_rerank\REPORT_CL247.md` 列出。

## 第 36 条（CL248：前向信息增量，三颗种子各一次 dev 真值读取）

- 用途：**前向信息增量，规格 `f976be46a4aae18aa88855a4c33496df87d236a35ab180ee9af567c65bae9a47`**（按修订 01 升级为 v1.1 `c9493dc0c99b7f191237a95c8c70b8bba306663e6947d2b25d258519e8254db5` 执行；修订 `a9df00a6…f9db`；派发 `PROMPT_CL248_forward_information.md` `d0cb4b0b…fabc`）。代码在读取前冻结（`T5\cl248_forward_information\CODE_FREEZE_CL248.md`；`cl248_run.py` `c599b5e1…`、`cl248_core.py` `2257ac4f…`、tar `0f416067…`）。
- 读取路径：`cl248_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240 / CL243 / CL244 / CL245 所用的评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 同一进程还读真实标签表（经 v1.2 `open_label_table`，CL231 解锁文件 `ca2992db…` 原处只读，只用于逐值核对），以及 CL244、CL245 的输出（逐值复现核对）。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。e、r 与真值坐标只在 241 进程内存中，不写入任何文件；输出只含聚合量、逐窗标量与每折选出的 λ、α、τ。
- 先于本条：241 `cl248_fwdinfo/v1/`（规格 v1.0，作废）与 `v2/`（v1.1）的合成测试与干跑，都用合成替身真值，不构造 H5Truth、不调用 `check_split`。
- 时间与查看：见下方补记。
- 补记（第 36 条）：时间 2026-11-17 22:13:01 – 2026-11-18 00:03:27（+08:00，241 服务器时钟；用时 1:50:25），ssh_log #397 启动 `cl248_fwdinfo/real/run2.sh`（代码为 `v2/`，规格 v1.1），rc = 0。
  - 每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。
  - 运行内核对全部通过：基线与 CL244 C-med P10 逐位相同；F0 耦合调参臂与 CL245 真实输出 22 / 22 逐位相同；重算收益与标签表 D 最大差 ≤ 2.7e-12 mm。
  - 本条原编为第 35 条；并行会话已为 CL247 追加第 35 条，故改编为第 36 条，内容未改。
- **查看结果**（2026-11-18 约 00:05，本机时钟；取回文件并逐个核对 SHA 之后）：`SUMMARY.json`、`RUN_CHECKS.json`、逐窗文件。由 `T5\cl248_forward_information\REPORT_CL248.md` 列出。

## 第 37 条（CL248 补充 02：事后配对差，只读已存的逐窗总收益；未读真值，未打开标签表）

- 用途：CL248 补充 02：事后配对差（派发 `PROMPT_CL248_SUPPLEMENT_02_posthoc_pairs.md` `35ec3ac5…ab0e`）。**没有读取真值**：没有构造 `H5Truth`，没有调用 `check_split`，没有打开 dev H5；**没有打开标签表**（`Reporter` 以全零替代数组构造，理由见报告第 3 节）。
- 读取对象：CL248 真实运行留在 241 的 `cl248_fwdinfo/real/out/PER_WINDOW_TOTALS_s{20261006,20261007,20261008}.csv`（`14f7ec3e…` / `08a18f67…` / `c2734c4f…`）与 `SUMMARY.json`（`63dd90e6…`，只用于自检）。这些逐窗总收益是由 dev 真值算出的量，所以记作一次查看。
- 时间：2026-11-18 00:20–00:23（+08:00，241 时钟），ssh_log #401（部署、运行、取回同一次调用），rc = 0。
- 查看的内容（2026-11-18 约 00:25，本机时钟）：`SUPP02.json`（13 组配对差与集中度聚合量）、`SUPP02_CHECKS.json`（自检 8 / 8 逐位一致）。由 `T5\cl248_forward_information\REPORT_CL248_SUPP02.md` 列出。


## 第 38 条（CL253：换对象前向三种使用方式、CG(F1) 检验、H̄_nat 安慰剂，三颗种子各一次 dev 真值读取）

- 用途：**换对象前向三种使用方式、CG(F1) 检验、H̄_nat 安慰剂，规格 `722f9ac2`**（`SPEC_CL253_v1_1.md` `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154`；派发 `PROMPT_CL253_v1_1.md` `fe739683…ad2ac`）。代码在读取前冻结（`T5\cl253_swap_information_final_and_cg_f1\CODE_FREEZE_CL253.md`；`cl253_run.py` `d3890ade…`、`cl253_core.py` `e04ffb3f…`、`config_real.json` `b5aa3431…`、tar `a7d63bb1…`）。
- 读取路径：`cl253_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240 / CL243 / CL244 / CL245 / CL247 / CL248 所用的评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 同一进程还读真实标签表（经 v1.2 `open_label_table`，CL231 解锁文件 `ca2992db…` 原处只读，只用于逐值核对），以及 CL240、CL244、CL247、CL248 的输出（逐值复现核对与配对差的参照）。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。e、r 与真值坐标只在 241 进程内存中，不写入任何文件；输出只含聚合量、每折选出的参数与逐窗标量（分数、票数、是否出手、增量）。
- 先于本条：241 `cl253_swapinfo/v1/` 的合成测试与三系统干跑（ssh_log #410，合成替身真值，不构造 H5Truth、不调用 `check_split`）。
- 时间与查看：见下方补记。
- 补记（第 38 条）：时间 2026-11-18 04:11:38 – 05:35:28（+08:00，241 服务器时钟；用时 1:23:50），ssh_log #431 启动 `cl253_swapinfo/real/run2.sh`（代码为 `v1/`），rc = 0。只运行了这一次。
  - 每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。
  - 运行内核对全部通过：规格第 1 节回归核对（`C|F1`、`CG|F1`、`S|F1`、`CGc|F0`、`Sc|F0` 逐窗总收益对 CL248 真实输出、G_c 对 CL244 `gain|C-med|P10`）三个系统逐位相同；重算收益与标签表 D 最大差 ≤ 2.8e-12 mm；H̄_nat 对 CL247 `SUMMARY.json` 8 / 8 逐位相同；用 CL240 供体重算的换对象供体安慰剂上界对 CL240 的汇总与逐窗文件逐位相同。
- **查看结果**（2026-11-18 约 05:37，本机时钟；ssh_log #434 取回文件并逐个核对 SHA 之后）：`SUMMARY.json`（`0824270f…`）、`RUN_CHECKS.json`（`4c8c53c1…`）、逐窗文件。由 `T5\cl253_swap_information_final_and_cg_f1\REPORT_CL253.md` 列出。


## 第 39 条（CL254：训练集偏差表与位移分布，三颗种子各一次 dev 真值读取）

- 用途：**训练集偏差表与位移分布，规格 `a3828752`**（`SPEC_CL254_v1_1.md` `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`；派发 `PROMPT_CL254_v1_1.md` `fd7ce72c…c828`；审查方补充 01、补充 02）。代码在读取前冻结（`T5\cl254_training_split_bias\CODE_FREEZE_CL254.md`；`cl254_dev.py` `9459086a…`、`cl254_core.py` `e1457b22…`、`config_real.json` `5ded0a4c…`、tar `95d04754…`）。
- 读取路径：`cl254_dev.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240–CL248 所用的评分解锁文件（用途 `scoring`）：`formal_s20261006/cl182/unlock_scoring.json`、`cl151_scoring/unlock_scoring.json`、`formal_s20261008/cl167/unlock_scoring.json`。没有新建解锁文件或登记绑定。没有打开标签表。
- 同一进程还读：三颗种子的账本（只取 S0 行，不做前向）、缓存 `cache_v2`（无标签的历史量）、`a3_783.csv`、CL244 的逐窗输出（`gain|C-med|P10`，逐位核对）、从 243 传来的训练集偏差表 `TR_TABLES.json`（`562e0370…`，只含每层 30 × 2 个中位数、切点与层内条数）。
- 读取对象：新 dev H5 ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`。e、u 与真值坐标只在 241 进程内存中，不写入任何文件；输出只含聚合量与 dev 拟合的 P10 偏差表（每层中位数与切点）。
- 先于本条：241 `cl254_trainbias/v2/dry` 的空跑（2026-11-18 02:37–03:21，替身真值，不构造 H5Truth、不调用 `check_split`）；`cl254_pack.py` 取 200 条 dev 记录的无标签输入与账本 S0 输出（不含任何未来字段）。
- 本条编号：任务书写的是"下一个编号（上一条是 37）"；并行会话已为 CL253 追加第 38 条，故编为第 39 条。
- 时间与查看：见下方补记。
- 补记（第 39 条）：时间 2026-11-18 10:50:49 – 11:12:14（+08:00，241 服务器时钟；用时 21:25），ssh_log #445 启动 `cl254_trainbias/real/run_real.sh`（代码为 `v2/`，冻结版），rc = 0。只运行了这一次。
  - 每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。解锁文件 SHA：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。
  - 运行内核对全部通过：G_dev10 与 CL244 的 `gain|C-med|P10` 三个系统逐位相同；重算的 v0 与特征表最大差 0.0；DEV-exempt 783、DEV-pass 2,132；6 格之和与总量之差 ≤ 3.6e-15 mm。
  - 输出：`SUMMARY_DEV.json`（`bc9d6301…`，聚合量）、`RUN_CHECKS.json`（`ddcc0748…`）、`DEV_TABLE.json`（`ed36c633…`，dev 一次拟合的 P10 表：每层 30 × 2 个中位数、切点与条数）。`DEV_TABLE.json` 经本机传到 243 的 `cl254_trainbias/real/out/DEV_TABLE_IN.json`（ssh_log #448），用于把该表用到训练集（规格第 4 节"反向"）。没有逐窗文件。
- **查看结果**（2026-11-18 约 11:15，本机时钟；ssh_log #447 取回文件并逐个核对 SHA 之后）：上述三个文件。由 `T5\cl254_training_split_bias\REPORT_CL254.md` 列出。
- 补记二（第 39 条，2026-11-18 约 11:40，本机时钟）：`SUMMARY_DEV.json` 是聚合量，但 T1 里有四个窗口数 ≤ 4 的格子（DEV-exempt 中速 2 个窗口、DEV-exempt 中速 × 加速同样的 2 个、DEV-pass 静止 × 加速 4 个、DEV-all 静止 × 加速同样的 4 个），这几格的 q10 / q25 / q75 / q90 足以反解出每个窗口在 t = 10、20、30 的 u_x（u = y − ŷ_CV，即真值 x 坐标相对无标签外推的差）。文件在 241 的 `cl254_trainbias/real/out/` 与本机 `T5\cl254_training_split_bias\results\dev\`，没有改动或删除；`REPORT_CL254.md` 的表里这四格的分位数没有列出。是否需要从文件中去掉，待审查方裁定。
- 补记三（第 39 条，2026-11-18 约 12:00，本机时钟）：用户答复"去掉"。用 `T5\cl254_training_split_bias\strip_small_cells.py` 就地删去 `SUMMARY_DEV.json` 中上述四格在 t = 10、20、30 的 `q10`、`q25`、`q75`、`q90`、`hsm`（脚本先核对输入 SHA `bc9d6301…`，并确认读入再写出与原文件逐字节相同；其余内容未变）。241 `cl254_trainbias/real/out/`（ssh_log #449，241 时钟 11:23:25）与本机 `results\dev\` 各执行一次，结果同为 `ee94bc83…`。本机 `remote\waitdev.out` 里未删版本的 base64 一行已替换为说明。没有读真值，没有构造 `H5Truth`。
  - 尚存一份未删的副本：`T5\cl131_post_seed2_tools\phase_b\ssh_log\0447_10.4.42.241\stdout.txt`（`ssh_log.py` 自动保存，带哈希的审计日志，在任务目录之外），没有改动，待裁定。
- 补记四（第 39 条，2026-11-18 11:28，本机时钟）：按用户指示处理补记三所列的那份副本。`phase_b\ssh_log\0447_10.4.42.241\stdout.txt` 中未删版本 `SUMMARY_DEV.json` 的 gzip + base64 一行已替换为一行说明（`d3810131…` → `8dabdaf1…`）；同目录 `meta.json` 保留原 `stdout_sha256`，另加 `stdout_redaction`（新 SHA、修改时间、原因）；`index.jsonl` 未改。工具 `T5\cl254_training_split_bias\redact_ssh_log_0447.py`。至此已知的未删副本都已处理。


## 第 40 条（CL259：方向先验选择的一次前向对照，三颗种子各一次 dev 真值读取）

- 用途：**方向先验选择的一次前向对照，规格 `bcb272bb`**（`SPEC_CL259_v1_2.md` `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`；派发 `PROMPT_CL259_v1_2.md` `c37bf5b6…1145`）。代码在读取前冻结（`T5\cl259_direction_prior_selection_controls\CODE_FREEZE_CL259.md`；`cl259_run.py` `f3b87a55…`、`cl259_core.py` `1a0ee935…`、`config_real.json` `392e1052…`、tar `57f46afa…`）。
- 读取路径：`cl259_run.py` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（先 `check_split`），逐窗 `get` 一次。沿用 CL240–CL253 所用的评分解锁文件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 同一进程还读真实标签表（经 v1.2 `open_label_table`，CL231 解锁文件 `ca2992db…` 原处只读，只用于逐值核对），以及 CL244、CL253 的逐窗输出（回归核对的参照）。
- 读取对象：新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。e、r 与真值坐标只在 241 进程内存中，不写入任何文件；输出只含聚合量、每折选出的参数与逐窗标量（门槛分数、是否出手、总收益、配对用的窗口序号）。
- 先于本条：241 `cl259_dirprior/v1/` 的合成测试与三系统干跑（ssh_log #451，11:39:39 – 13:04:05，合成替身真值，不构造 H5Truth、不调用 `check_split`）。
- 本条编号：上一条是第 39 条（CL254）。
- 时间与查看：见下方补记。
- 补记（第 40 条）：时间 2026-11-18 13:06:37 – 14:37:19（+08:00，241 服务器时钟；用时 1:30:42），ssh_log #461 启动 `cl259_dirprior/real/run2.sh`（代码为 `v1/`），rc = 0。只运行了这一次。
  - 每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次（全部 2,915 个窗口），三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。
  - 运行内核对全部通过：规格第 1 节回归核对（`B|total|baseline`、`B|total|C|F0`、`B|total|CG|F0`、`B|total|S|F0` 四列逐窗总收益对 CL253 真实输出、G_c 对 CL244 `gain|C-med|P10`）三个系统逐位相同；重算收益与标签表 D 最大差 ≤ 2.8e-12 mm。
- **查看结果**（2026-11-18 约 14:38，本机时钟；ssh_log #464 取回文件并逐个核对 SHA 之后）：`SUMMARY.json`（`937d3004…`）、`RUN_CHECKS.json`（`f3bd5593…`）、逐窗文件。由 `T5\cl259_direction_prior_selection_controls\REPORT_CL259.md` 列出。

## 第 41 条（CL279：WOMD 分析代码移植的 nuPlan 回测，三颗种子各一次 dev 真值读取）

- 本条编号：上一条是第 40 条（CL259）。编号由审查方于 2026-11-18 16:08（UTC+08:00）核定并追加；执行方交付的条目文件按派发保留文件名 `T5\cl279_womd_analysis_port\access_entry_40.md`（`cf5c6f61ed84a1301aaadc472a31245f6da9fa4af83ba0106ec908cac32d746a`），派发写「第 40 条」时 CL259 尚未占用该编号。以下为该文件正文原样，未改动。
- 先后：CL259 的读取为 13:06:37 – 14:37:19，本条为 14:23:53 – 15:18:47，两者在 241 上有 13 分钟重叠，是两个独立的只读进程。
- 查看结果：审查方 2026-11-18 16:07 读 `REPORT_CL279.md`（`a4f7502ac9e4169bd1f96a0159868a0c5bc46f88a1d639563f47c76ec93fc142`）；其中由 dev 真值算出的量只有回测的逐列最大差与不一致窗口数，没有任何收益数值。

- 用途：核对移植后的代码逐窗重现 CL253 已交付的结果（规格 v1.1 `cc7bb5639572b36140b1dd0602b940d95e26069f270a3d2dbe8988b9457556b7` §3，派发 `e5177a25d2e14ae52e2576ea805c1b91865f4d45a019e412e2f112903162aaaf`）。派发载明用户于 2026-11-18 13:35（UTC+08:00）同意本次读取。
- 读取路径：241 上 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5` 的 dev ego 组，仅经绑定的 `H5Truth` 读取 `center_gt_trajs`、`center_gt_trajs_mask`。先以 `check_split("dev", "scoring", unlock)` 核对，每颗种子构造一次读取器，对每个回测窗口调用一次 `get`。评分解锁文件沿用 CL253 的三份原件，SHA-256 分别以 `a9b85f65`、`b41769c9`、`861dbfbb` 开头。
- 同一回测使用 CL253 绑定的 dev 缓存、账本、窗口特征与用于原样构造 `Reporter` 的标签表。逐窗核对只比较指定八列和各外折的参数。坐标、误差与残差只驻留 241 进程内存。
- 读取前草案已在 241 部署，SHA-256 为 `28195477e97224d18fd27131f828ee87826dc86cd995e71e8ef1016f5231d658`。按派发保留文件名 `access_entry_40.md`。主日志第 40 条已由 CL259 使用，追加编号由审查方核定。

实际执行于 2026-11-18。下表为每颗种子一份读取器的开放区间（UTC+08:00）。

| 种子 | 开放区间 | H5Truth 实例 | 逐窗读取数 |
|---|---|---:|---:|
| 20261006 | 14:23:53–14:37:29 | 1 | 2,915 |
| 20261007 | 14:37:29–14:57:41 | 1 | 2,915 |
| 20261008 | 14:57:41–15:18:47 | 1 | 2,915 |

三个种子的评分门均返回 `split=dev`、`purpose=scoring`、`unlocked=true`，登记 SHA-256 为 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。三颗种子的八个逐窗列与五个外折参数均通过回测。

## 第 42 条（CL290 第 0 部分：N6 与 S − N6 的集中度，只读 CL259 已存的逐窗总收益；未读真值，未打开标签表）

- 本条编号：上一条是第 41 条（CL279）。编号由审查方于 2026-11-18 17:07（UTC+08:00）核定并追加；以下为执行方条目文件 `T5\cl290_own_swap_override\part0\access_entry_part0.md`（`6d172b8517a0c3afb972a265fd17d0a582588030e5593381d29c87fac5cd1101`）的正文原样。
- 查看结果：审查方 2026-11-18 17:06 读 `PART0_SUMMARY.json`（`f24a1bfdc7b74146d27700b61cdb9e84b74ff947539396e9e3db071768a53831`），其中含由开发集标签算出的日级均值（40 个）与十分位贡献（10 个），不含逐窗值。

- 时间：2026-11-18 16:41–16:50（UTC+08:00）
- 执行方：Claude Code
- 用途：只读 CL259 已存的逐窗总收益（`total|N6|F0`、`total|baseline`、`total|S|F0` 三列，三颗种子），算 N6 − C-med 与 S − N6 的日级与速度十分位集中度（CL290 设计 v0.1 第 1 节）。未读真值（未构造 `H5Truth`，未打开任何 H5），未打开标签表，未连服务器。这些逐窗量由开发集标签算出，照第 37 条的先例记此一条。
- 读取的数据文件（读全部数据行）：
  - `cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261006.csv`（`c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15`）
  - `cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261007.csv`（`a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025`）
  - `cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s20261008.csv`（`9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5`）
  - `cl135_seed2_formal_labelfree/EGO_V0_BY_WINDOW.csv`（`334c7ccc8b9a73347eed7129903323f880e1b795c4852778228caf07b61f68cd`；无标签窗口表，取 window_id、vehicle_day、recording_id、ego_speed_t0_mps）
- 读取的说明与清单：`cl290_own_swap_override/PROMPT_CL290_PART0.md`、`DESIGN_CL290_v0_1.md`；`cl259_direction_prior_selection_controls/SHA256SUMS_CL259.txt`；`cl135_seed2_formal_labelfree/SHA256SUMS_CL135.txt`（一行）；`cl259_direction_prior_selection_controls/code/*.py` 中含 speed / v0 的行（grep，查 v0 的来源）。
- 寻找无标签窗口表时只看了表头（第一行列名，未看数据行）的文件：`task-5` 下五层以内、大于 50 KB、表头含 `v0` 或 `speed` 的 CSV，包括含标签列的 `cl152_seed2_oracle_descriptives/results/out/window_quantities.csv`、`cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv`、`cl151_seed2_dev_scoring/results/windows.csv`、`cl167_seed3_scoring_and_descriptives/results/scoring/out/windows.csv`、`cl182_seed1_scoring_store_b6/results/scoring/out/windows.csv`、`cl160_seed2_uncertainty_vs_headroom/results/out/window_uncertainty.csv`、`cl135_seed2_formal_labelfree/results/s3_cache_v2_windows.csv`、`cl81_dev_v1/evidence/IDENTITY_JOIN_783_DRAFT.csv` 及备份目录中 `EGO_V0_BY_WINDOW.csv` 的副本。
- 落盘：`cl290_own_swap_override/part0/` 下的 `part0.py`、`PART0_SUMMARY.json`、`REPORT_CL290_PART0.md`、本文件、`SHA256SUMS_PART0.txt`。无逐窗值落盘。

## 第 43 条（CL290 第 1 部分：本窗口的换对象前向在"N6 + 预存偏移库"之上的增量，三颗种子各一次 dev 真值读取）

- 用途：**CL290 第 1 部分**，规格 `SPEC_CL290_PART1_v0_1.md` `5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6`，补充 `SUPPLEMENT_01_CL290_PART1.md` `048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd`，派发 `PROMPT_CL290_PART1_DISPATCH.md` `ef31c8624d4bdcea3a76846536ca8a7bf2222a26d9ae100b38c5600411b604c2`；设计 `DESIGN_CL290_v0_1.md` `f05eb8a5…1665`（第 6 节：每颗种子构造一次 `H5Truth`、逐窗读一次，记一条）。代码在读取前冻结：`T5\cl290_own_swap_override\part1\CODE_FREEZE_CL290_PART1.md`（`0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3`）；`cl290_run.py` `d976dac9…`、`cl290_core.py` `55afd31a…`、`config_real.json` `29d625be…`、部署包 `deploy_cl290_p1_v2.tar` `cf15f2d5…0ab4`。
- 读取路径：241 `/home/thsxw/cl131/cl290_ownswap/real/`，`cl290_run.py run` 每颗种子构造一次 `H5Truth('dev', h5, cache_v2, 'scoring', unlock)`（构造器内 `check_split`），逐窗 `get` 一次（2,915 个窗口），核对前 30 帧掩码全真，取 ego 的 xy。种子 20261006 / 20261007 / 20261008；评分解锁沿用 CL240–CL259 的三份原件（用途 `scoring`，登记 `9bc95cf8…`）：`a9b85f65…` / `b41769c9…` / `861dbfbb…`。没有新建解锁文件或登记绑定。
- 读取对象：dev H5 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5`（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`；三颗种子的账本。同一进程还读：真实标签表（v1.2 `open_label_table`，CL231 解锁 `ca2992db…` 原处只读；用于构造 `Reporter` 与重算收益对 D 的逐值核对）；CL244 逐窗输出（G_c 核对）；CL259 真实输出的三份逐窗文件与 `SUMMARY.json`（`c8f7b5d6…` / `a6c09657…` / `9f40002e…` / `937d3004…`；回归核对的独立参照：四个总收益列、三个出手列与 N6 / S / S_donor 的逐折参数）。
- 范围：e、r、残差与真值坐标只在 241 进程内存中，不写任何文件；输出只含聚合量、每折选出的参数与逐窗标量（各臂总收益、各阶段开关）。不读留出集、封存集、非自车真值或 WOMD；不做新的前向。
- 先于本条（都不读真值）：本机合成测试；241 `cl290_ownswap/v1/` 合成测试与计时（ssh_log #467–#468，合成替身真值，不构造 `H5Truth`、不调用 `check_split`、不打开标签表）；`v2/` 冻结版合成测试（#471）。
- 预计：一次运行，三个 `H5Truth` 实例，`get` 共 8,745 次；估计墙钟约 5.7 小时。
- 本条编号：追加时上一条是第 42 条（CL290 第 0 部分）。追加前文件 SHA `044d53c85c70d4b467816c6a3b9f5f3968da479330d58bce209eca7d69d385fd`；只在文件末尾追加。
- 时间、计数、评分门、退出状态与查看：见下方补记。
- 补记（第 43 条）：时间 2026-11-18 18:14:41 – 20:48:32（+08:00，241 服务器时钟；墙钟 2:33:50），ssh_log #472 启动 `cl290_ownswap/real/run2.sh`（代码 `v2/`），rc = 0。只运行了这一次。
  - 三颗种子各构造一次 `H5Truth`，各逐窗 `get` 一次（每颗 2,915 次，共 8,745 次）；三颗读出的真值逐字节相同；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…'}`。各颗读取器的开放区间由运行日志的阶段用时推得，约为 18:14:41 – 18:19:30、19:12:58 – 19:20:40、19:59:29 – 20:07:41。
  - 运行内核对全部通过：七列（`total|baseline`、`total|N6|F0`、`total|S|F0`、`total|Sdonor|F0`、`act|N6|F0`、`act|S|F0`、`act|Sdonor|F0`）对 CL259 真实输出、N6 / S / S_donor 的逐折参数对 CL259 `SUMMARY.json`、两项单用模式 c、T1 全关 = N6、T2 全关 = 实际 T1，三个系统逐位相同；G_c 对 CL244 逐位相同；重算收益与标签表 D 最大差 ≤ 2.8e-12 mm。
  - 落盘：`real/out/` 的 `SUMMARY.json`（`bd0b169b501afcd085a3eda7a275b7b9ad2c83fc8b638585d6101ea54c0f9dab`）、`RUN_CHECKS.json`（`c80683525c7748be1b221a854e61baaba835596e5f08a41cbb887648d50538fb`）、三份逐窗文件（只含各臂总收益与各阶段开关）。没有写 e、r、残差、真值坐标或格子分位数。
- **查看结果**（2026-11-18 约 20:49，本机时钟；ssh_log #490 取回文件并逐个核对 SHA 之后）：执行方读 `SUMMARY.json`、`RUN_CHECKS.json`，由 `T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md`（`16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`）列出。

## 第 44 条（CL298 B：一次前向各臂移植到 WOMD 后的 nuPlan dev 精确回测，三颗种子各一次 dev 真值读取）

- 本条编号：追加时上一条是第 43 条（CL290 第 1 部分）。追加前文件 SHA `3d94fe71bf610b79047863c5cad2b42ab7159650fe191f04a415750638d40dfc`；只在文件末尾追加。以下正文与执行方条目文件 `T5\cl298_womd_one_forward_port\ACCESS_ENTRY_CL298_UNNUMBERED.md`（`0e0e98e37453bbac52759a5d89517d986861e48a67ed22f7769a325c46c83b7d`）第 2 行起相同。

- 执行方：Claude Code。预记写于 2026-11-19（UTC+08:00），先于打开任何真实参考数据行或 H5。
- 用途：只用于回测，核对 CL298 移植后的代码逐窗、逐折精确重现已交付的 CL259（N1–N6、S_donor）与 CL290（M1、M2）结果。规格 `SPEC_CL298_v0_2.md` `ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487`，简报 `PROMPT_CL298_v0_2.md` `eeb11bbb79468a5fafaa37df70a132cff1311daf58f04e6b737b4e2a64dd70fb`，派发 `PROMPT_CL298_DISPATCH.md` `9085cfd8321d3a2bd92bc9d149219b69b360a4566874c795b8991ecef3d73883`（审查方派发 2026-11-18 23:50，第 47 次推送之后执行；B 的真值只读一次，失败不改码重读）。
- 冻结件：`T5\cl298_womd_one_forward_port\CODE_FREEZE_CL298.md` `87d5b9e14594d50ecb3a60836a9a3420a487d9839d960cfb83dad64847139d6b`；部署包 `deploy_v1.tar` `33d7068fa25d098543771c9886c73425c08639e02e94f93693e3ff29fbcacd7a`；`cl298_b.py` `ccdf44dc…e7e1`、`cl298_core.py` `a197e7db…2fc6`、`config_b_real.json` `aa750271…9f4b`。
- 读取路径：241 `/home/thsxw/cl131/cl298_womd_port/real_b/`，`cl298_b.py real`。每颗种子先 `check_split("dev", "scoring", unlock)`，再至多构造一次 `H5Truth("dev", h5, cache_v2, "scoring", unlock)`，对每个 dev ego 的唯一 window_id 只调用一次 `get`，取前 30 帧：mask 必须恰为 (30,) 且全真，float64 xy 恰为 (30, 2) 且有限；读完即关闭读取器。构造、调用、完成、失败均写入逐种子审计文件。
- 读取对象：dev H5 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5` 的 ego 组 `center_gt_trajs`、`center_gt_trajs_mask`；缓存 `/home/thsxw/cl131/formal_s20261007/cache_v2`（HEADER `b3beef9b…`）；三颗种子的账本（`formal_s20261006/07/08/ledger`）。评分解锁沿用 CL240–CL290 的三份原件（用途 `scoring`）：`a9b85f65…`（20261006）、`b41769c9…`（20261007）、`861dbfbb…`（20261008）；没有新建解锁或登记绑定。
- 独立参照（同一进程只读，整件摘要先核）：CL259 真实输出 `PER_WINDOW_s20261006/07/08.csv`（`c8f7b5d6…` / `a6c09657…` / `9f40002e…`）与 `SUMMARY.json`（`937d3004…`）；CL290 真实输出三份逐窗表（`0fe2a20c…` / `a646a76e…` / `4bdc91a9…`）与 `SUMMARY.json`（`bd0b169b…`）。用于核对窗口身份、fold、replaceable，以及九对总收益/开关与逐折 chosen。
- 不打开：dev 标签表（不调用 `R244.load_env`）、其他 split、非 ego、留出集、封存集、任何 WOMD 评估真值。e、r、残差与真值坐标只在 241 进程内存；落盘只有逐窗总收益与开关、逐折选择、核对结论和审计计数，无真值坐标、逐帧误差或残差、窗口数 ≤ 4 的组分位数。N6-1se 在 B 中不计算。
- 先于本条（都不读真值）：本机合成测试；241 `cl298_womd_port/v1/` 闭集测试 11 项（ssh_log #502）、B 计时（#502–#503，合成替身真值）、C 计时（#504）、B 合成预演（#506），都不构造 `H5Truth`、不调用 `check_split`、不打开标签表或参照表体。
- 预计：一次运行，三颗种子各一个 `H5Truth` 实例，每颗 `get` 2,915 次（共 8,745 次）；B 墙钟估计约 1.5 小时。服务器上放本条的未编号副本 `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_UNNUMBERED.md` 供开门；每颗种子独占创建启动标记 `DEV_TRUTH_STARTED_s<seed>.json`。
- 时间、计数、评分门、退出状态与查看：见补记。
- 补记（第 44 条，执行方 2026-11-19 01:15，本机时钟）：运行在读真值之前停止，**未读任何 dev 真值**。
  - 时间：241 时钟 2026-11-19 00:57:21 – 01:11:48（+08:00），ssh_log #507 启动 `cl298_womd_port/real.sh`（代码 `v1/`，部署包 `33d7068f…cd7a`），`cl298_b.py real` 退出码 1；#508、#509 只读查看停止状态。只运行了这一次。
  - 停止位置：种子 20261006 的 `read_truth_audited` 第一步（核对服务器上的未编号条目副本）。执行方代码缺陷：`config_b_real.json` 只按路径传入 `access_entry_copy`，代码仍按 (路径, 摘要) 二元组解包，抛 `ValueError: too many values to unpack`。此时尚未调用 `check_split`，未构造 `H5Truth`，`get` 0 次；逐种子审计文件 `real_b/DEV_TRUTH_AUDIT_s20261006.json` 记录 `stage=entry_copy`、构造尝试 0、成功 0、失败 0、get 尝试 0、完成 0、gate 为空；启动标记 `DEV_TRUTH_STARTED_s20261006.json` 未创建。种子 20261007、20261008 未开始。C（WOMD STAND-IN）按冻结记录未启动。
  - 已打开的参照：两份 `SUMMARY.json`（CL259 `937d3004…`、CL290 `bd0b169b…`，整件解析）；种子 20261006 的 CL259 `PER_WINDOW_s20261006.csv`（`c8f7b5d6…`）与 CL290 `PER_WINDOW_s20261006.csv`（`0fe2a20c…`）全部数据行被解析，只用于窗口身份、fold、replaceable 核对：三方各 2,915 行、ID 唯一、集合相同，两份参照的 fold、replaceable 与 dev 逐窗相同。没有比较、也没有落盘任何收益列；执行方没有查看这些文件的收益值。
  - 落盘（241 `real_b/`）：`RUN_B_META.json`（文件摘要与无标签计数）、`B_REF_IDENTITY_s20261006.json`（上述身份核对的布尔值与行数）、`DEV_TRUTH_AUDIT_s20261006.json`。没有写 e、r、残差、真值坐标或任何收益。
  - 是否修正代码后再运行 B（真值从未读过），由用户/审查方决定；执行方未改码、未重跑。

## 第 45 条（CL298 B v2：一次前向各臂移植到 WOMD 数据布局后的 nuPlan dev 精确回测，修正一行后的唯一一次运行，三颗种子各一次 dev 真值读取）

- 本条编号：追加时上一条是第 44 条（CL298 B v1，读真值前停止）。追加前文件 SHA `f5a4feeab013b818bab61141525ebf1acf703161e7cc5fded2bd68f9a09ffb5c`；只在文件末尾追加；第 44 条未改动。以下正文与执行方条目文件 `T5\cl298_womd_one_forward_port\ACCESS_ENTRY_CL298_V2_UNNUMBERED.md`（`c8bb8b97da9ec86d200963208ea3496da8028dddcbe3175898c6fc2a38cb5275`）第 2 行起相同。

- 执行方：Claude Code。预记写于 2026-11-19（UTC+08:00），先于本次运行打开任何参照数据行、调用评分门或打开 H5。
- 缘由：第 44 条的运行在读真值前因执行方代码缺陷停止（`cl298_b.py:119` 解包错误；未调用评分门、未构造 `H5Truth`、`get` 0 次，见第 44 条补记与 `REPORT_CL298_STOP_01.md` `b3c91ce5b4c4bfee73e83d5a1baac6b8186d17d6b6b27fc35b395b863e0ddc49`）。用户 2026-11-19 裁定：只修这一行，冻结为 v2，B 只跑一次，B 通过后跑 C；第 44 条保持原样，本次另起新条；任何真值读取之后不改码、不重跑。
- 用途：只用于回测，核对 CL298 移植后的代码逐窗、逐折精确重现已交付的 CL259（N1–N6、S_donor）与 CL290（M1、M2）结果。规格 `SPEC_CL298_v0_2.md` `ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487`，简报 `PROMPT_CL298_v0_2.md` `eeb11bbb79468a5fafaa37df70a132cff1311daf58f04e6b737b4e2a64dd70fb`，派发 `PROMPT_CL298_DISPATCH.md` `9085cfd8321d3a2bd92bc9d149219b69b360a4566874c795b8991ecef3d73883`。
- 冻结件：`T5\cl298_womd_one_forward_port\CODE_FREEZE_CL298_v2.md` `39240ade80b3a78df72e8ca180946cbbd3049e093f1917639d85edd16d0c395d`；部署包 `deploy_v2.tar` `17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35`；`cl298_b.py` `65bcd016…5d8e`、`cl298_core.py` `a197e7db…2fc6`、`cl298_c.py` `c8140c8c…d1af`、`config_b_real.json` `1d864b2c…edd3`、`config_c.json` `d2ce0ec6…81a7`。
- 读取路径：241 `/home/thsxw/cl131/cl298_womd_port/real_b_v2/`，`v2/cl298_b.py real`。每颗种子先由 B 调用 `check_split("dev", "scoring", unlock)` 并独占创建启动标记 `DEV_TRUTH_STARTED_s<seed>.json`，再至多构造一次 `H5Truth("dev", h5, cache_v2, "scoring", unlock)`（构造器内部会再调用一次 `check_split`，该函数只核对解锁与登记文件摘要，无副作用），对每个 dev ego 的唯一 window_id 只调用一次 `get`，取前 30 帧：mask 必须恰为 (30,) 且全真，float64 xy 恰为 (30, 2) 且有限；读完即关闭读取器。条目副本路径与实际摘要、评分门、构造、调用、完成、失败均写入逐种子审计文件。
- 读取对象：dev H5 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5` 的 ego 组 `center_gt_trajs`、`center_gt_trajs_mask`；缓存 `/home/thsxw/cl131/formal_s20261007/cache_v2`（HEADER `b3beef9b…`）；三颗种子的账本（`formal_s20261006/07/08/ledger`）。评分解锁沿用 CL240–CL290 的三份原件（用途 `scoring`）：`a9b85f65…`（20261006）、`b41769c9…`（20261007）、`861dbfbb…`（20261008）；没有新建解锁或登记绑定。
- 独立参照（同一进程只读，整件摘要先核）：CL259 真实输出 `PER_WINDOW_s20261006/07/08.csv`（`c8f7b5d6…` / `a6c09657…` / `9f40002e…`）与 `SUMMARY.json`（`937d3004…`）；CL290 真实输出三份逐窗表（`0fe2a20c…` / `a646a76e…` / `4bdc91a9…`）与 `SUMMARY.json`（`bd0b169b…`）。用于核对窗口身份、fold、replaceable，以及九对总收益/开关与逐折 chosen。其中两份 SUMMARY 与种子 20261006 的两份逐窗表已在第 44 条的运行中整件解析，只用于身份核对，收益值未比较、未查看。
- 不打开：dev 标签表（不调用 `R244.load_env`）、其他 split、非 ego、留出集、封存集、任何 WOMD 评估真值。e、r、残差与真值坐标只在 241 进程内存；落盘只有逐窗总收益与开关、逐折选择、核对结论和审计计数，无真值坐标、逐帧误差或残差、窗口数 ≤ 4 的组分位数。N6-1se 在 B 中不计算。
- 先于本条（都不读真值）：第 44 条所列各项（ssh_log #502–#506）与第 44 条的停止运行（#507）；v2：241 `cl298_womd_port/v2/` 闭集测试 11 项（#510）、B 合成预演三颗种子（`v2stub/phase1_s*`）、桩替代的真实模式预演（`v2stub/`，#510–#519；`v2stub_guard/`，#520–#522）。预演用桩代替 `check_split` 与 `H5Truth`，参照为合成表，不调用真实 `check_split`、不构造 `H5Truth`、不打开标签表或任何参照数据行。
- 预计：一次运行，三颗种子各一个 `H5Truth` 实例，每颗 `get` 2,915 次（共 8,745 次）；B 墙钟估计约 1.7 小时，B 通过后 C（WOMD STAND-IN，不涉及 nuPlan 真值）约 1.1 小时。服务器上放本条的未编号副本 `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md` 供开门。
- 时间、计数、评分门、退出状态与查看：见补记。
- 补记（第 45 条，执行方 2026-11-19 04:32，本机时钟）：B v2 运行完成并通过，三颗种子各读一次 dev 真值。
  - 时间：241 时钟 2026-11-19 03:26:30 – 04:28:01（+08:00；`real_b_v2.started` / `real_b_v2.done`；`/usr/bin/time` 墙钟 1:01:30，最大常驻 1.42 GB（1,491,796 kB））。ssh_log #524 启动 `cl298_womd_port/real_v2.sh`（代码 `v2/`，部署包 `17ef27da…a35`；启动前核对 v2 各文件摘要、v1 条目副本未变 `0e0e98e3…`、v2 条目副本 `c8bb8b97…5275`），`cl298_b.py real` 退出码 0。#525–#527、#530 只读等待，#531 只读取回输出；其间的 #528、#529 是另一任务（CL286）的调用，与本条无关。只运行了这一次，没有改码。
  - 逐种子（241 时钟，取自审计文件与启动标记）：20261006 评分门与启动标记 03:39:43，读取器 03:39:43 – 03:40:08；20261007 04:00:16，04:00:16 – 04:00:35；20261008 04:18:19，04:18:19 – 04:18:33。每颗：条目副本路径 `/home/thsxw/cl131/cl298_womd_port/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md`、实测摘要 `c8bb8b97…5275`；`check_split` 返回 `{'split': 'dev', 'purpose': 'scoring', 'unlocked': True, 'registration_sha256': '9bc95cf8…90fd'}`；`H5Truth` 构造尝试 1、成功 1、失败 0；`get` 尝试 2,915、完成 2,915（预期 2,915）；`failure` 为空，`stage=done`。三颗共 3 个实例、8,745 次 `get`；mask (30,) 全真、xy (30, 2) 有限的检查没有触发失败。
  - 运行内核对：三颗种子都通过（`B_VERDICT.json` `9f5c17f2…c049`，`passed=true`）。九对（N1–N6、S_donor 对 CL259；M1、M2 对 CL290）逐窗总收益 `array_equal`（等值而位型不同 0 个）、逐窗开关相同；N1–N6 与 S_donor 逐折 chosen 五折全相同；M1/M2 继承的 N6 逐折 chosen 与 CL290 `SUMMARY.json` 五折相同；诊断列 baseline、C、CG、S 也相同。窗口身份：三方各 2,915 行、ID 唯一、集合相同，fold 与 replaceable 相同（replaceable 2,455）；ego 特征与特征表最大差 0.0。
  - 已打开的参照：CL259 三份逐窗表与 `SUMMARY.json`、CL290 三份逐窗表与 `SUMMARY.json`（整件摘要先核，均与冻结配置一致）。没有打开 dev 标签表、其他 split、非 ego、留出集、封存集或任何 WOMD 评估真值。
  - 落盘（241 `real_b_v2/` 20 个文件，另有 `real_b_v2.{started,done,rc,time,stdout,stderr}`；26 个摘要已取回逐个核对）：`RUN_B_META.json`、`B_REF_IDENTITY_s*`、`DEV_TRUTH_STARTED_s*`、`DEV_TRUTH_AUDIT_s*`、`PARAMS_B_s*`（逐折选择）、`PER_WINDOW_B_s*.csv`（只含各臂逐窗总收益与开关）、`B_CHECK_s*`、`B_VERDICT.json`。没有写 e、r、残差、真值坐标或格子分位数。
  - B 通过后，`real_v2.sh` 于 04:28:01 按链式条件启动 C（WOMD STAND-IN，不涉及 nuPlan 真值）。
- **查看结果**（2026-11-19 04:29 起，本机时钟；ssh_log #531 取回 26 个文件并逐个核对 SHA 之后）：执行方读 `B_VERDICT.json`、`B_CHECK_s*`、`DEV_TRUTH_AUDIT_s*`、`DEV_TRUTH_STARTED_s*`、`RUN_B_META.json`、`B_REF_IDENTITY_s*` 与 `PARAMS_B_s20261006.json` 的部分逐折选择；`PER_WINDOW_B_s*.csv` 只经本机复核脚本（`exec/supp/recheck_b_v2_local.py`）与本机已交付的 CL259/CL290 文件逐位比较（三颗种子九对与逐折选择全部相等），执行方未逐值查看。由 `T5\cl298_womd_one_forward_port\REPORT_CL298.md`（`46840b96428fcbaf8f0035d64522a3c3c6b5c7225afe8f90f4e328fa7cd2e9b6`）列出。同链的 C（WOMD STAND-IN，不涉及 nuPlan 真值）于 04:38:55 因执行方代码缺陷（`cl298_c.py:154`，`KeyError: 'M1'`）停止，未改码、未重跑。

## 第 46 条（审查方两次只读本机已存的逐窗标量；未读真值，未打开标签表，未连服务器）

- 本条编号：追加时上一条是第 45 条（CL298 B v2）。追加前文件 SHA `a68b40ec261196a757322a1b2b1c21a5236904360b56fc0a7c4cf15618f4f409`；只在文件末尾追加。由审查方于 2026-11-19 11:24（UTC+08:00）追加，照第 37、42 条的先例：这些逐窗量由开发集标签算出，读它们记一条。
- 第一次（2026-11-19 约 10:19，事后补记）：审查方在本机用一段临时脚本复核 CL298 B v2 的结论。读了 `cl298_womd_one_forward_port/exec/b_v2_fetch/real_b_v2/PER_WINDOW_B_s20261006/07/08.csv` 与本机已交付的 CL259、CL290 逐窗表（`cl259_direction_prior_selection_controls/results/real/out/PER_WINDOW_s*.csv`、`cl290_own_swap_override/part1/results/real/out/PER_WINDOW_s*.csv`）的全部数据行，只做逐列是否相等的比较（每颗种子 36 列，零差异）；没有输出任何逐窗值，没有落盘。
- 第二次（2026-11-19 11:23–11:24）：区间类型的覆盖率核对（`cl314_interval_coverage_check/coverage_check.py` `d72dc7ee2cacfd1ad5ed4ee2135cd6a1e82d4f9fd1941109850c42e4aaad2aac`）。读 CL259 三份逐窗表的 `total|baseline`、`total|N6|F0`、`total|S|F0` 三列（`c8f7b5d6…` / `a6c09657…` / `9f40002e…`），取三颗种子平均的逐窗对比，作为经验总体做重抽模拟。判据写于运行之前（假设与推理台账，11:23）。输出 `COVERAGE_CHECK.json`（`4a4efa4f673d07d102cb4be6eb9342f55ad8e6597d3b3630d917cfc0782b0b10`）只含聚合量：三个对比的窗口等权均值、标准差、偏度、最大 3% 窗口的占比、覆盖率与两侧尾部比例。不含逐窗值、真值坐标或任何格子的分位数。
- 用途：第一次是交付核对；第二次是 WOMD 补充说明 04 冻结前选定区间类型（百分位或 BCa）。两次都不是新的选择实验，不改任何臂、终点或读法。

## CL474 首次正式运行（补充 01、02）

- 任务 CL474，种子 20261006，北京时间 11/22/2026 01:16:10 至 11/22/2026 01:32:36。241 工作目录 /home/thsxw/cl474/supp02，命令 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u code/cl474_run.py real，返回码 1。
- 本种子构造 H5Truth('dev', …, 'scoring', unlock) 一次，通过 check_split；按序读取 2,915 个窗口，每窗一次。2,455 个可替换窗口的 Pearson 最大绝对差为 0，配置错误导致进程在 Spearman 核对前退出。另两颗种子尚未启动，本条只计一次真值访问。

### CL474 补充 03 · 种子 20261006

- 2026-11-22T10:36:20+08:00 至 2026-11-22T10:46:06+08:00，任务 CL474，种子 20261006，因参照值录错补读。241 目录 `/home/thsxw/cl474/corrected01`，命令 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u code/cl474_run.py real`。H5Truth 经 check_split 打开开发集真值一次，种子分支返回码 0。

### CL474 补充 03 · 种子 20261007

- 2026-11-22T10:46:07+08:00 至 2026-11-22T11:09:08+08:00，任务 CL474，种子 20261007，本种子首次正式读取。241 目录 `/home/thsxw/cl474/corrected01`，命令 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u code/cl474_run.py real`。H5Truth 经 check_split 打开开发集真值一次，种子分支返回码 0。

### CL474 补充 03 · 种子 20261008

- 2026-11-22T11:09:09+08:00 至 2026-11-22T11:26:29+08:00，任务 CL474，种子 20261008，本种子首次正式读取。241 目录 `/home/thsxw/cl474/corrected01`，命令 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u code/cl474_run.py real`。H5Truth 经 check_split 打开开发集真值一次，种子分支返回码 0。

- 2026-11-22T15:35:33+08:00，任务 CL490，种子 20261006，打开前登记。目的：CL490 anchor step 2, frozen v0.10。读取方：241 的 run_anchor.py real → cl474_run.get_truth → H5Truth(dev, scoring) / check_split。
- 2026-11-22T15:45:57+08:00，任务 CL490，种子 20261006，本次开发集读取完成，A 与 B 通过，种子分支返回码 0。

- 2026-11-22T15:45:58+08:00，任务 CL490，种子 20261007，打开前登记。目的：CL490 anchor step 2, frozen v0.10。读取方：241 的 run_anchor.py real → cl474_run.get_truth → H5Truth(dev, scoring) / check_split。
- 2026-11-22T15:56:31+08:00，任务 CL490，种子 20261007，本次开发集读取完成，A 与 B 通过，种子分支返回码 0。

- 2026-11-22T15:56:32+08:00，任务 CL490，种子 20261008，打开前登记。目的：CL490 anchor step 2, frozen v0.10。读取方：241 的 run_anchor.py real → cl474_run.get_truth → H5Truth(dev, scoring) / check_split。
- 2026-11-22T16:05:09+08:00，任务 CL490，种子 20261008，本次开发集读取完成，A 与 B 通过，种子分支返回码 0。

- 2026-11-22T17:30:43+08:00，任务 CL447 补充 14，"Wayformer 开发集 H5 构建，非读取"，主机 241，开始前登记。依据：派发 `PROMPT_CL447_SUPPLEMENT_14_build_dev_h5_on_241.md`（`f7f97c3d16f6ab210d438ba560b92ec936c55d7621c056b893f94036eae00df0`）科学约束第 4 条。范围：建前比较脚本在 AutoBot 开发集 H5 对它自己上的预跑、241 上一次构建、建后验收；相等比较只输出相同／不同的条数，不输出未来字段的任何数值、分布或摘要统计。

## 补记（2026-11-29 23:20，CL417 审查会话；负责人 23:19 同意）：第 1、7、19 条三次最低可用性门读取 dev 场景的披露

- 范围：第 1 条（CL149，种子 2）、第 7 条（CL166，种子 3）、第 19 条（CL181，种子 1）。只追加本段，不改上面任何条目。
- 事实：`cl149_gate.py`（`32331495…`）的主函数在分模式之前调用组装步骤（第 252–253 行），所以 A1 预演与 A2 门运行每次都会按 cache_v2 绑定的场景映射（`31a32838…`）反序列化 development matched 40 条录制的 dev 场景 pickle；pickle 内含未来位置，入口只取用 `metadata.sdc_id`、ego 的 `type` 与 `state.valid[0:51]`（第 81–90 行），不取用位置值。
- 其中 `state.valid` 的第 21–50 帧是未来帧的有效位；CL149 实测由它算出的 30 帧评分掩码与 H5 的 `center_gt_trajs_mask` 在 795/795 个窗口相同（`REPORT_CL149.md` 第 55 行），即与登记为真值的掩码字段信息相同。
- 当时按 CL149 派发（`d0117138…`，第 25、27、42–53、58 行）的口径，场景读取记为“不读真值”，未入本日志。现补记披露；三次读到的场景信息与模型无关、彼此相同，不另计访问次数，三次门的判定与任何已报数字都不受影响。
- 今后：CL417 两臂 F3 的条目按负责人 2026-11-29 23:17 的确认，各加一行同样的披露（`T5\cl770_cl417_eval_implementation\RULING_CL770_B7_SYNTHETIC_SCENES_20261129_ADDENDUM_01.md`）。
- 2026-11-30T11:06:40+08:00 | CL788-Rehearsal-R2-20261130/rehearsal | build, not a read | start | before opening on 241. Registration r2 SHA-256 bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63. Signature SHA-256 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4. Build log SHA-256 227c47ca8f6ff5b8c23b38e979349696bf57924e3d4aa080f7a639c96785fe47. H5 SHA-256 b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560.
- 2026-11-30T11:08:08.147+08:00 | CL788-Rehearsal-R2-20261130/rehearsal | build, not a read | end | after child exit, rc=0. Registration r2 SHA-256 bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63. Signature SHA-256 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4. Build log SHA-256 227c47ca8f6ff5b8c23b38e979349696bf57924e3d4aa080f7a639c96785fe47. Cache receipt SHA-256 e41f42880f6be10db871e26aa194754bb95326207cbb408cc826126ae359aee1.

## CL800：植入信号对照真实运行（v1.3 final2；补充说明 05、07）——开始前登记

- 时间：2026-11-30T11:21:37+08:00（本机时钟，登记时读取）。任务 CL800，派发 `T5\cl800_cl739_real_run_dispatch\PROMPT_CL800_CL739_REAL_RUN_r2.md`（`3428ad0d7f126164df68eff4739f80cd349966e7344759fb0410a74e74066951`）。
- 读取方：`cl162.run_planted`（经 `cl162.driver_planted`），final2 包（`4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a`）；主机 241。
- 运行根目录：`/home/thsxw/cl131/planted_signal_cl739/real_v13/run`。
- 读取对象：真实标签表 `/home/thsxw/cl131/cl183_seed1/table_real/`，表头 `HEADER.json` SHA `851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149`（第 1 步在 241 上重算相符，ssh_log #3305）。
- 解锁文件：`real_v13/UNLOCK_CL739_PLANTED_v1.json`，SHA `30222c6c1f6d15d7956aa50f985ef2fc5bf89ec179814b90d9e5550ad1105ac8`（审查方签发，原样复制，复制后在 241 上核对，ssh_log #3306）。
- 驱动配置：`real_v13/driver_real.json`，SHA `4ef0201a5e6a91bab793d1dc8d81ff94a8f6ec7ac32ec9eecefc1967e2897985`。
- 目的：植入信号对照真实运行（补充说明 05、07）。
- 计数：每一组的每一次尝试各经解锁读一次真实表；各次尝试在运行中按“读后登记”逐行记入本条之下。
- 状态：部署完成，尚未启动；启动要负责人在执行会话里回“开始”。
- 2026-11-30T12:19:15+08:00 | CL788-Rehearsal-R2-20261130/full | build, not a read | start | before opening on 241. Registration r2 SHA-256 bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63. Signature SHA-256 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4. Build log SHA-256 b52e4ae9e3884c0ce230120a0867e57f92f937aee2a96ec9684c6e6bc0ed2d3d. H5 SHA-256 b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560.
- 2026-11-30T12:44:28+08:00 | CL800 读后登记 | 组 `F1_d00_P_del_del_k00` 尝试 `try01` | 开始 2026-11-30T11:37:16+08:00，结束 2026-11-30T12:44:19+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 1 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3375
- 2026-11-30T13:07:13.318+08:00 | CL788-Rehearsal-R2-20261130/full | build, not a read | end | after child exit, rc=0. Registration r2 SHA-256 bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63. Signature SHA-256 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4. Build log SHA-256 b52e4ae9e3884c0ce230120a0867e57f92f937aee2a96ec9684c6e6bc0ed2d3d. Cache receipt SHA-256 fc79c54a1eea157e50e8e06c99300587b7ca81697ff474714f5db49f463e8d9c.
- 2026-11-30T14:34:12+08:00 | CL800 读后登记 | 组 `F1_d00_G_direct_main_k00` 尝试 `try01` | 开始 2026-11-30T11:36:55+08:00，结束 2026-11-30T14:34:00+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 1 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3498
- 2026-11-30T16:04:10+08:00 | CL800 读后登记 | 组 `F1_d01_G_direct_main_k00` 尝试 `try01` | 开始 2026-11-30T12:44:19+08:00，结束 2026-11-30T16:02:08+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 1 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3511
- 2026-11-30T21:34:03+08:00 | CL800 读后登记 | 组 `F1_d01_G_direct_main_k02` 尝试 `try01` | 开始 2026-11-30T14:34:01+08:00，结束 2026-11-30T21:14:04+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 1 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3536
- 2026-11-30T22:03:58+08:00 | CL800 读后登记 | 组 `F1_d01_G_direct_main_k04` 尝试 `try01` | 开始 2026-11-30T16:02:08+08:00，结束 2026-11-30T21:54:02+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 0 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3538
- 2026-12-01T01:10:45+08:00 | CL800 读后登记 | 组 `F1_d01_G_direct_main_k08` 尝试 `try01` | 开始 2026-11-30T21:14:04+08:00，结束 2026-12-01T00:43:27+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 1 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3826
- 2026-12-01T01:10:45+08:00 | CL800 读后登记 | 组 `F1_d01_G_direct_main_k16` 尝试 `try01` | 开始 2026-11-30T21:54:02+08:00，结束 2026-12-01T01:05:51+08:00（241 时钟，取自 STATUS.json） | outcome `complete` | 显卡 1 | 本次尝试经解锁读真实表一次 | 轮询 ssh_log #3826

## 第 47 条（CL286 修订 04，A1，20261006）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/A1

上条 46，追加前 SHA-256 6d62e8a0a1bdb402610b12a03a2575d78e59ffb2a2efe3a521a51c363663143c。

控制端追加时间：2026-12-01T01:35:47+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 6 窗；实际打开 1 次、尝试 get 6 次、成功唯一窗口 6、关闭 1 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：未写成；原因：OSError: [Errno 28] P14 injected after partial bytes were persisted
产物处置：A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only；清点错误：无。
开始：2026-12-01T01:35:16+08:00；结束：2026-12-01T01:35:16+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "child_exitcode": 1, "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:35:16+08:00", "epsilon": null, "epsilon_index": null, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 6, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/0/INDEX.jsonl": "962c352ad1f31bdbb43a1616524e8ea76d3a2203ca2b04179ef18e70f9e553fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/1/INDEX.jsonl": "f95c9766959cd3033a8aacb1548f02385893e1be76a13c2c7de43ce695e236fc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/2/INDEX.jsonl": "3c38acdd56f8a5316cd4a34907321e36fef3a09382937813d331b16870bd37f9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261006/3/INDEX.jsonl": "8e1d83e457abb37d13015796d9170e3550afa321c68a9069cfc85fa7d89c92bf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/0/INDEX.jsonl": "b326e0c7a86bb94a8b0bb1cb48848b30228f23a91774cb030377caa927c937f5", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/1/INDEX.jsonl": "fcbf97a8ff66c469c1051f678e22639e1ef002ee4e6d91c5dc2fe71c4a0423cb", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/2/INDEX.jsonl": "e50b826edbd6fa5228a7202a7ebc9dcfbd350285f4a36dfa21cd6b5fb384687a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261006/3/INDEX.jsonl": "4635b058f5374fb433c2b20a674156a95c8f94633a0bd5fd4c57a3b0da61dba1", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}, "kind": "合成，不是结果", "last_window": "w5", "observed_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "opened_at": "2026-12-01T01:35:16+08:00", "opens": 1, "planned_windows": 6, "product_disposition": "A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only", "products": {}, "purpose": "scoring", "raw_gains": {"reason": "OSError: [Errno 28] P14 injected after partial bytes were persisted", "status": "not_written"}, "resume_result_sha256": "5dc4607f477fb92ffb384a1acd95b128102712244df43f74810a6f19dd97eb98", "role": "A1", "seed": "20261006", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:35:16+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 6, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 48 条（CL286 修订 04，A2，20261007）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/A2

上条 47，追加前 SHA-256 7440dcf06b8d6954c899fc0ba3ea4af133a9b2598b1aa6c576f6425609e3b211。

控制端追加时间：2026-12-01T01:36:48+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/0/INDEX.jsonl": "2c36dd020bd5f75c098a8e575dfd262d5aaaf891932cd221ab1e26d0f0a84621", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/1/INDEX.jsonl": "96abea6e2be97864152b87224085ad65abc5650429f717b0da09c2b57e42790f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/2/INDEX.jsonl": "85db5ee67a4d40e5251fbbafe1ea06077866d4f212ecc1421a8d7c1d831951c7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/3/INDEX.jsonl": "163115d275caccc7093ae3e8f38962a5d5597506a19bd0cb782a5c637a774ae9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/0/INDEX.jsonl": "690f1ae93678cd5135805a36d1fe0ba44da4815b779c061e82e4754450af9fd4", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/1/INDEX.jsonl": "19b31584009f1143a2faa154d24a721ee943eb962ab3bc400852cfe9830b6d73", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/2/INDEX.jsonl": "6017f20934f80dea8b85c11c1784098ad12b39bc1d33bd782765a96dabd8cf51", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/3/INDEX.jsonl": "5dcc869550e3d226d9adf1f7756fe94eae30af7d870de23982b2d15360349622", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 6 窗；实际打开 1 次、尝试 get 6 次、成功唯一窗口 6、关闭 1 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：未写成；原因：MemoryError: P14 injected writer concatenate failure
产物处置：A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only；清点错误：无。
开始：2026-12-01T01:36:17+08:00；结束：2026-12-01T01:36:18+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:36:18+08:00", "epsilon": null, "epsilon_index": null, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 6, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/0/INDEX.jsonl": "2c36dd020bd5f75c098a8e575dfd262d5aaaf891932cd221ab1e26d0f0a84621", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/1/INDEX.jsonl": "96abea6e2be97864152b87224085ad65abc5650429f717b0da09c2b57e42790f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/2/INDEX.jsonl": "85db5ee67a4d40e5251fbbafe1ea06077866d4f212ecc1421a8d7c1d831951c7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261007/3/INDEX.jsonl": "163115d275caccc7093ae3e8f38962a5d5597506a19bd0cb782a5c637a774ae9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/0/INDEX.jsonl": "690f1ae93678cd5135805a36d1fe0ba44da4815b779c061e82e4754450af9fd4", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/1/INDEX.jsonl": "19b31584009f1143a2faa154d24a721ee943eb962ab3bc400852cfe9830b6d73", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/2/INDEX.jsonl": "6017f20934f80dea8b85c11c1784098ad12b39bc1d33bd782765a96dabd8cf51", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261007/3/INDEX.jsonl": "5dcc869550e3d226d9adf1f7756fe94eae30af7d870de23982b2d15360349622", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}, "kind": "合成，不是结果", "last_window": "w5", "opened_at": "2026-12-01T01:36:17+08:00", "opens": 1, "planned_windows": 6, "product_disposition": "A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only", "products": {}, "purpose": "scoring", "raw_gains": {"reason": "MemoryError: P14 injected writer concatenate failure", "status": "not_written"}, "resume_result_sha256": "19f38927609f38f40de9fa2c2aae6c37cdc970ee43443636313375a0ccd0c714", "role": "A2", "seed": "20261007", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:36:17+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 6, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 49 条（CL286 修订 04，A3，20261008）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/A3

上条 48，追加前 SHA-256 9339e5f9ac21e14a74fb6feebddc778940c3ac7f8ffa072154f81c87f650433a。

控制端追加时间：2026-12-01T01:37:20+08:00

范围：N1+N1b 四幅度共读。用途：N1/N1b 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/0/INDEX.jsonl": "2dcae7cee656dd79a2afa43dd796d0b8a8bc6bd550d20120f81bb606c74f1119", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/1/INDEX.jsonl": "42142829345073c4d37babc5ae970e3d881835634653e7ce0bb12c20130b67f1", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/2/INDEX.jsonl": "151361e25a0ce4d9de5b36183ccb2af685445edb268ec729dcd6767dd70944aa", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/3/INDEX.jsonl": "c0cf0ffd0418b13f242700b577846d677ace334c7240d44aac0f3dec8dc3f529", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/0/INDEX.jsonl": "fafc6ee6d2d625a88eb4d469a5d39239f8d291280b371751235a075b7eeae3a6", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/1/INDEX.jsonl": "96b82f83dc1065e22ee35c719b1c07006c81b23e0af5d05bc22862921b11c3f4", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/2/INDEX.jsonl": "bdbe3d6a3b54c2acb76c99b79518508f2c03753218b97af8731fa470d2ce7c68", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/3/INDEX.jsonl": "52c1f8fc7adc7adc1ed840600220faf8ff6d24af6aa6efc7a87e6911e44882f0", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 6 窗；实际打开 1 次、尝试 get 6 次、成功唯一窗口 6、关闭 1 次。
产物：约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：未写成；原因：OSError: [Errno 5] P14 injected raw rename failure
产物处置：A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only；清点错误：无。
开始：2026-12-01T01:37:18+08:00；结束：2026-12-01T01:37:19+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:37:19+08:00", "epsilon": null, "epsilon_index": null, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 6, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/0/INDEX.jsonl": "2dcae7cee656dd79a2afa43dd796d0b8a8bc6bd550d20120f81bb606c74f1119", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/1/INDEX.jsonl": "42142829345073c4d37babc5ae970e3d881835634653e7ce0bb12c20130b67f1", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/2/INDEX.jsonl": "151361e25a0ce4d9de5b36183ccb2af685445edb268ec729dcd6767dd70944aa", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1/20261008/3/INDEX.jsonl": "c0cf0ffd0418b13f242700b577846d677ace334c7240d44aac0f3dec8dc3f529", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/0/INDEX.jsonl": "fafc6ee6d2d625a88eb4d469a5d39239f8d291280b371751235a075b7eeae3a6", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/1/INDEX.jsonl": "96b82f83dc1065e22ee35c719b1c07006c81b23e0af5d05bc22862921b11c3f4", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/2/INDEX.jsonl": "bdbe3d6a3b54c2acb76c99b79518508f2c03753218b97af8731fa470d2ce7c68", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N1b/20261008/3/INDEX.jsonl": "52c1f8fc7adc7adc1ed840600220faf8ff6d24af6aa6efc7a87e6911e44882f0", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}, "kind": "合成，不是结果", "last_window": "w5", "opened_at": "2026-12-01T01:37:18+08:00", "opens": 1, "planned_windows": 6, "product_disposition": "A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only", "products": {}, "purpose": "scoring", "raw_gains": {"reason": "OSError: [Errno 5] P14 injected raw rename failure", "status": "not_written"}, "resume_result_sha256": "c753ac1501f675ce0ffece0c29b26b00498848db6fc4e61869e2f35b5a5639a8", "role": "A3", "seed": "20261008", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:37:18+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 6, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 50 条（CL286 修订 04，B1，20261006）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/B1

上条 49，追加前 SHA-256 c3702b1237b5e64fa47e18e6ada630c327e1a01cc054d01789258e786b4f648f。

控制端追加时间：2026-12-01T01:37:52+08:00

范围：N2 打分（ε = 0.01 m，幅度序号 0）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/scoring/actions.csv": "684ed99c876010d1ac11e75f6544481cb361295a2a3d06cb20a95fba03a2d2ed", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:37:49+08:00；结束：2026-12-01T01:37:50+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:37:50+08:00", "epsilon": 0.01, "epsilon_index": 0, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:37:50+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/scoring/actions.csv": "684ed99c876010d1ac11e75f6544481cb361295a2a3d06cb20a95fba03a2d2ed", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}, "purpose": "scoring", "resume_result_sha256": "5774f6138dcfcde629f0a5af3131a45e75fa9c4a8cd38dd6275aac69c4333eb0", "role": "B1", "seed": "20261006", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:37:49+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 51 条（CL286 修订 04，C1，20261006）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/C1

上条 50，追加前 SHA-256 33f11d3e061beee088417d37c877989c1a73d8e27942592d9f1da9eb5d58fe4c。

控制端追加时间：2026-12-01T01:38:24+08:00

范围：N2 描述（ε = 0.01 m，幅度序号 0）。用途：CL152 完整描述表；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/RUN_CHECKS.json": "fe28b89a677cadc6d805209fdb5da3d62e75786ee718bcc9577f69cc188444a5", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:38:22+08:00；结束：2026-12-01T01:38:22+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:38:22+08:00", "epsilon": 0.01, "epsilon_index": 0, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:38:22+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/RUN_CHECKS.json": "fe28b89a677cadc6d805209fdb5da3d62e75786ee718bcc9577f69cc188444a5", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/0/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}, "purpose": "scoring", "resume_result_sha256": "d3acc23e2b1c5826307c0675863be2ec177f89c269d0afce130ba51b8f0fc03b", "role": "C1", "seed": "20261006", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:38:22+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 52 条（CL286 修订 04，B2，20261006）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/B2

上条 51，追加前 SHA-256 4f57c8a51316e39d3bebdaf8979c4719e19db8d4b9912eabe7869294e0049bc7。

控制端追加时间：2026-12-01T01:38:56+08:00

范围：N2 打分（ε = 0.1 m，幅度序号 1）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/scoring/actions.csv": "684ed99c876010d1ac11e75f6544481cb361295a2a3d06cb20a95fba03a2d2ed", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:38:54+08:00；结束：2026-12-01T01:38:55+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:38:55+08:00", "epsilon": 0.1, "epsilon_index": 1, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:38:54+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/scoring/actions.csv": "684ed99c876010d1ac11e75f6544481cb361295a2a3d06cb20a95fba03a2d2ed", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}, "purpose": "scoring", "resume_result_sha256": "c595565471c5a3c4b515d6681233a0887c89f9706efd92fced0cf0f93ec42ee9", "role": "B2", "seed": "20261006", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:38:54+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 53 条（CL286 修订 04，C2，20261006）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/C2

上条 52，追加前 SHA-256 4565bd09775d5e9c4e34bd16f2039f4e86dfa149707709e0657b1abfb62c2fdb。

控制端追加时间：2026-12-01T01:39:27+08:00

范围：N2 描述（ε = 0.1 m，幅度序号 1）。用途：CL152 完整描述表；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/RUN_CHECKS.json": "af3ddc29a02ff58416626e3455b648be2e5f28a99f2d3e6f57f31e465944520d", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:39:26+08:00；结束：2026-12-01T01:39:26+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:39:26+08:00", "epsilon": 0.1, "epsilon_index": 1, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/ledger/LEDGER.jsonl": "f1e04e9a0bda4809c7b2d85dc668e3da4bc959ecefd8a1cc90417aaf32089ed9", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/ledger/LEDGER.jsonl": "d639489574e6ec194adc317fc04b4ebb30834a8f835e46c309be80e6ecc2698e"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:39:26+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/RUN_CHECKS.json": "af3ddc29a02ff58416626e3455b648be2e5f28a99f2d3e6f57f31e465944520d", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261006/1/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}, "purpose": "scoring", "resume_result_sha256": "8f1b486a040241bfa1b7582162e0db26e51b81ad6dfb4529ad7b69132a843049", "role": "C2", "seed": "20261006", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:39:26+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261006/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 54 条（CL286 修订 04，B3，20261007）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/B3

上条 53，追加前 SHA-256 eba14916af2fbc98d0275369f186b685c9edb70e9cd8c9d2ddcc5c886153e2dc。

控制端追加时间：2026-12-01T01:40:30+08:00

范围：N2 打分（ε = 0.01 m，幅度序号 0）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/scoring/actions.csv": "2d885e8f22a3f40e19327d716805792ebb3f5c5f6728dd43713738944c708004", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:39:58+08:00；结束：2026-12-01T01:39:58+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:39:58+08:00", "epsilon": 0.01, "epsilon_index": 0, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:39:58+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/scoring/actions.csv": "2d885e8f22a3f40e19327d716805792ebb3f5c5f6728dd43713738944c708004", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}, "purpose": "scoring", "resume_result_sha256": "c18455dc48ab5fda5f6150e10d85394483b0bb9d6e1d8fedbc1a1c9952337015", "role": "B3", "seed": "20261007", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:39:58+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 55 条（CL286 修订 04，C3，20261007）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/C3

上条 54，追加前 SHA-256 5ee03d757ad1c6ece8cf98e55817d75c67bea5999f34f92656329aec80c1c6ba。

控制端追加时间：2026-12-01T01:41:01+08:00

范围：N2 描述（ε = 0.01 m，幅度序号 0）。用途：CL152 完整描述表；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/RUN_CHECKS.json": "ab38ecbc3bc70e53c88ad529770689c894629a17b3e759e180145c022cf7baba", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:41:00+08:00；结束：2026-12-01T01:41:00+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:41:00+08:00", "epsilon": 0.01, "epsilon_index": 0, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:41:00+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/RUN_CHECKS.json": "ab38ecbc3bc70e53c88ad529770689c894629a17b3e759e180145c022cf7baba", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/0/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}, "purpose": "scoring", "resume_result_sha256": "a356ccaccab7c5b8a815acbab70ba03a6962f8a58d71a217a9aa43e7e19fb491", "role": "C3", "seed": "20261007", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:41:00+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 56 条（CL286 修订 04，B4，20261007）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/B4

上条 55，追加前 SHA-256 0b1a5e74c661e9c8f83178895abc35f006a4f8b5f8cfbde8a70327e8e88507af。

控制端追加时间：2026-12-01T01:42:04+08:00

范围：N2 打分（ε = 0.1 m，幅度序号 1）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/scoring/actions.csv": "2d885e8f22a3f40e19327d716805792ebb3f5c5f6728dd43713738944c708004", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:41:32+08:00；结束：2026-12-01T01:41:32+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:41:32+08:00", "epsilon": 0.1, "epsilon_index": 1, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:41:32+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/scoring/actions.csv": "2d885e8f22a3f40e19327d716805792ebb3f5c5f6728dd43713738944c708004", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}, "purpose": "scoring", "resume_result_sha256": "ca8ea2c626edcec58910208d797c1f7887515c2bf67e66d228225dd2de83d517", "role": "B4", "seed": "20261007", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:41:32+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 57 条（CL286 修订 04，C4，20261007）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/C4

上条 56，追加前 SHA-256 51d5824ff5023598fa860dc542a07ca34f695119691dccf7a3bef98d98a5a9b4。

控制端追加时间：2026-12-01T01:42:36+08:00

范围：N2 描述（ε = 0.1 m，幅度序号 1）。用途：CL152 完整描述表；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/RUN_CHECKS.json": "5c4c32119921cf24219d147e4f96fff4b1314c433a97a8d76597f44d087030b8", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:42:33+08:00；结束：2026-12-01T01:42:34+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:42:34+08:00", "epsilon": 0.1, "epsilon_index": 1, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/ledger/LEDGER.jsonl": "91276653703001b0fa7f0dc0e8679a335c9affc46201c2db7e4c9cd950294ba3", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/ledger/LEDGER.jsonl": "69f489efb790ff41eb28c3005039928b09b2d27d86b129a19187679df2a6b897"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:42:33+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/RUN_CHECKS.json": "5c4c32119921cf24219d147e4f96fff4b1314c433a97a8d76597f44d087030b8", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261007/1/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}, "purpose": "scoring", "resume_result_sha256": "4b9a234d6e0417e1123a33d446ada15fdd54f04e2fa3dca69de605bc0682c940", "role": "C4", "seed": "20261007", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:42:33+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261007/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 58 条（CL286 修订 04，B5，20261008）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/B5

上条 57，追加前 SHA-256 fa391dac42a84f0ea74ec02d1eb5de1d432fcae03dd12d30757de11de27ef243。

控制端追加时间：2026-12-01T01:43:09+08:00

范围：N2 打分（ε = 0.01 m，幅度序号 0）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/scoring/actions.csv": "c1e07ac2f9edc34893e0f782022639620bc6e1556f7e49584be67cfb3bd6006a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:43:05+08:00；结束：2026-12-01T01:43:06+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:43:06+08:00", "epsilon": 0.01, "epsilon_index": 0, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:43:05+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/scoring/actions.csv": "c1e07ac2f9edc34893e0f782022639620bc6e1556f7e49584be67cfb3bd6006a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}, "purpose": "scoring", "resume_result_sha256": "8b381f92bcef585290950bdac6928e29f069d095811789b19080da2d4072e32c", "role": "B5", "seed": "20261008", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:43:05+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 59 条（CL286 修订 04，C5，20261008）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/C5

上条 58，追加前 SHA-256 217a8d8e88f9e599ddb7669ccec4b57e259d3495af5f49ee6aba30e1f02f7474。

控制端追加时间：2026-12-01T01:43:41+08:00

范围：N2 描述（ε = 0.01 m，幅度序号 0）。用途：CL152 完整描述表；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/RUN_CHECKS.json": "820e7ed7769a28563bb65ec07399107e0aed1a712d661cc30846027b99376b02", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:43:37+08:00；结束：2026-12-01T01:43:37+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:43:37+08:00", "epsilon": 0.01, "epsilon_index": 0, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:43:37+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/RUN_CHECKS.json": "820e7ed7769a28563bb65ec07399107e0aed1a712d661cc30846027b99376b02", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/0/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}, "purpose": "scoring", "resume_result_sha256": "a114327d38d81f15835f71b2201dae217db9d9bc57792a970e05e9c993a3515b", "role": "C5", "seed": "20261008", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:43:37+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 60 条（CL286 修订 04，B6，20261008）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/B6

上条 59，追加前 SHA-256 3efaef3603e06f9f507745bf681656b1b32e476af44d9377a91ebc6f1c723503。

控制端追加时间：2026-12-01T01:44:14+08:00

范围：N2 打分（ε = 0.1 m，幅度序号 1）。用途：N2 相对自身 S0′ 打分；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/scoring/actions.csv": "c1e07ac2f9edc34893e0f782022639620bc6e1556f7e49584be67cfb3bd6006a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:44:09+08:00；结束：2026-12-01T01:44:10+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:44:10+08:00", "epsilon": 0.1, "epsilon_index": 1, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:44:09+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/scoring/SUMMARY.json": "630515b9430b4c1dffa80ad0af5a3f66d8cc180916ed992c0c1ca82e15bd5693", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/scoring/actions.csv": "c1e07ac2f9edc34893e0f782022639620bc6e1556f7e49584be67cfb3bd6006a", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/scoring/windows.csv": "f59b4abd5707b4a7ad131906a733e6314c5315811b859e9426091ac9045d28d7"}, "purpose": "scoring", "resume_result_sha256": "aeccdd3c62d0324d0eca075a157913d8094ed2f78be4f29ad12652df16012976", "role": "B6", "seed": "20261008", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:44:09+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}

## 第 61 条（CL286 修订 04，C6，20261008）

CL286-amendment04/e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5/C6

上条 60，追加前 SHA-256 06d8bc2df07f7f1f32c3902f80e6639871492b8c41cca6baecd827ada4a0ab81。

控制端追加时间：2026-12-01T01:44:46+08:00

范围：N2 描述（ε = 0.1 m，幅度序号 1）。用途：CL152 完整描述表；解锁用途 scoring。
依据：

- 修订 04 冻结：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md；SHA-256 e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5；签署时间 synthetic / see signed record。
读取路径：241，/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py；驱动 SHA-256 3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb。
H5Truth('synthetic', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY', '/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache', 'scoring', unlock)。
unlock：/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json；SHA-256 44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a。check_split 返回：{"purpose": "scoring", "split": "synthetic", "unlocked": false}。
H5 期望 SHA-256：3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f；实测：本角色不重复核验；以 A1 为准或尚未取得。
本角色输入路径与 SHA：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}；绑定文件 SHA-256 e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8。
读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。
计划打开 1 次、逐窗 get 一次，共 7 窗；实际打开 1 次、尝试 get 7 次、成功唯一窗口 7、关闭 1 次。
产物：{"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/RUN_CHECKS.json": "77e164ea35102d045fcd12d11c26b419805038549c9ff7d5257b6117167b844f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}
产物处置：complete, subject to later reconciliation；清点错误：无。
开始：2026-12-01T01:44:41+08:00；结束：2026-12-01T01:44:41+08:00；服务器时钟并注明时区：241 server local clock, explicit UTC offset。
状态：completed；错误：无；读取状态：见实际计数。
其余数据集未访问。追加时汇总尚未查看。

JSON 回执原文：
{"authorities": [], "cache": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/cache", "clock": "241 server local clock, explicit UTC offset", "closes": 1, "development_gets": 0, "development_h5_opens": 0, "driver_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/amendment04/cl286_truth.py", "driver_sha256": "3cf057ef9babd6505ec01b9449839346844b87e9ea6dd6baace1ff770ddd4dbb", "end": "2026-12-01T01:44:41+08:00", "epsilon": 0.1, "epsilon_index": 1, "expected_h5_sha256": "3eda745116191496e1db226b6b95f4259f5113ca0b8c3db7767bd400d8d6620f", "freeze_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/CODE_FREEZE_CL286_AMENDMENT_04.md", "freeze_sha256": "e96622be08df23bfeab66c1a8fbf62425328953093139a8dfc1a51a2739764e5", "freeze_signed_at": "synthetic / see signed record", "gets": 7, "h5_path": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/common/MEMORY_ONLY", "identity_scope": "synthetic stand-in; no measured development H5 identity", "inputs": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/ledger/LEDGER.jsonl": "00390681810ac6c71b2a24f21e289dadd1a65d016a1f8e4d139f1dd76ea91dcc", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/HEADER.json": "319c98c653d4ef72705fd967050b580b27f09a45af5f3c1782ede25ae1d91a48", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/ledger/LEDGER.jsonl": "3bb45bb1204b276800ed06e27f6cc26dc47e7b3333f75514267fd71fb10f21d6"}, "kind": "合成，不是结果", "last_window": "w6", "opened_at": "2026-12-01T01:44:41+08:00", "opens": 1, "planned_windows": 7, "product_disposition": "complete, subject to later reconciliation", "products": {"/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/BANDS.json": "6d46e0e95fbe6b215700783858725e32c7c1c7b2568c0335f2cfaaa806a7e321", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/RUN_CHECKS.json": "77e164ea35102d045fcd12d11c26b419805038549c9ff7d5257b6117167b844f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T1_B1.csv": "b761c4e69725e838d870278c1fad64321eea1c2ca7ac0d4da052709b0621be5f", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T2_B2.csv": "e84aa7165ef6fd5ef2076599332da7e2770b97036770ce4339e5ba350cf05baf", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T3_B4.csv": "f9da003951748390bda1dd8492d72570a6f78180d371a545d63cedfc7b28b172", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T4_B5.csv": "8ddb38f180136aabdfc72e8c5292cdb157a85da0e47506a55b1409a33c1bcb2b", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/T5_B9.csv": "92202a5c78509e8877bcd696d1ae113ce199d72a66587ba19e94c0c8e22332b7", "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/data/N2/20261008/1/desc/window_quantities.csv": "665cfd5f2d8a19a918411da7c6eedb227f9478131fb9cd73438b2f3cd4f26f31"}, "purpose": "scoring", "resume_result_sha256": "b7255f8921cec7b754473fb1dbf1a96acb643e2a395afae7e46216fb68656fa2", "role": "C6", "seed": "20261008", "source_sha256": "e7c07e702a2522474498f419fad3741726e5eb45389ad69c0ed7a057515fa7a8", "split": "synthetic", "start": "2026-12-01T01:44:41+08:00", "status": "completed", "truth_gate": {"purpose": "scoring", "split": "synthetic", "unlocked": false}, "unique_windows": 7, "unlock": "/home/thsxw/cl131/cl286_noise_controls_execution/cl822_child_exit_small_01/cases/F1/inputs/orig/20261008/unlock.json", "unlock_sha256": "44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a"}
