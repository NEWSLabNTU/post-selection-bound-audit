# dev 真值访问记录

| # | 时间（+08:00，241 服务器时钟） | 任务 | 用途（解锁 purpose） | 读取的字段 | 窗口数 | 解锁所用登记 SHA | 解锁文件 |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-13 11:46:52 – 11:49:36 | CL149 | `minimum_usability_gate` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 795（development matched 的 40 条 recording 的全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0；241 上的副本重算 SHA 一致） | `/home/thsxw/cl131/cl149_gate/unlock_minimum_usability_gate.json`（`fe690129…`） |
| 2 | 2026-11-13 11:58:43 – 12:08:44（打分运行，用时 10:01） | CL151 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（冻结稿 v1.0，即 CL149 复制到 241 的副本，重算 SHA 一致） | `/home/thsxw/cl131/cl151_scoring/unlock_scoring.json`（`b41769c9…`） |
| 3 | 2026-11-13 14:05:03 – 14:12:27（后处理运行，用时 7:24） | CL152 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（同第 2 条） | `/home/thsxw/cl131/cl152_desc/unlock_scoring.json`（`b41769c9…`，CL151 解锁文件的逐字节副本） |
| 4 | 2026-11-13 15:09:23 – 15:23:00（事后探索分析运行，用时 13:37） | CL155 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（同第 2 条） | `/home/thsxw/cl131/cl155_posthoc/unlock_scoring.json`（`b41769c9…`，CL151 解锁文件的逐字节副本） |
| 5 | 2026-11-13 16:55:27 – 17:05:11（第二批事后探索分析运行，用时 9:44） | CL158 | `scoring` | 新 dev H5（`ab698b23…34fa`）ego 组的 `center_gt_trajs`、`center_gt_trajs_mask`，只读这两个字段 | 2,915（dev 全部窗口） | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`（同第 2 条） | `/home/thsxw/cl131/cl158_posthoc2/unlock_scoring.json`（`b41769c9…`，CL151 解锁文件的逐字节副本） |
| 6 | 2026-11-13 18:38:28 – 18:44:53（事后探索分析运行，用时 6:26） | CL160 | 无（没有解锁，没有打开 H5） | 不读真值。连接的是已有的逐窗结果：CL152 `window_quantities.csv` 的 S0 Top-1 ADE（J）、H、W，以及 CL151 `actions.csv`（对账 1、4 用） | 2,915（dev 全部窗口） | 不适用 | 不适用 |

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
