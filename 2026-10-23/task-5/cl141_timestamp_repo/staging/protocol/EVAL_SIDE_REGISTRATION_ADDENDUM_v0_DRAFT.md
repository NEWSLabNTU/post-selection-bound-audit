# 评估侧登记补充 v0（草稿，2026-11-08）

**依据该裁定；措辞待定稿后写定 SHA，须在正式训练启动前冻结。**

- 裁定：`plan_2026-10-31_first_training/RULINGS_2026-11-08_0030_eval_side.md`，SHA-256 `bba0e6359c84243d2f8267942c06f31d729b06ce9da30040d4532d8588449f1d`。用户原文：「我决定(a) 加、(b) 不加、(c) 加。」
- 措辞来源：跨家族复审 v6 `cl108_cross_review/cross_review_06/response.md`（`1360a2c7840f119b01e0b6bb833b61376f1a802e0c7ae9c11703bd6c01ed20ef`）Q5 节。下面的 Minimal wording 原样收录，未改动。
- 效力按裁定：(a) 和 (c) 以本补充的定稿措辞为准，按 F2 须在正式训练启动前冻结（写定 SHA），并且不得在看到 D2/dev 结果之后修改；(b) 不加入。
- 本稿尚未定稿，也未冻结，因此还不是登记记录。

## (a) 最坏可得损失及其与 headroom 的相关 —— 加入（用户裁定）

**定位：** 只作描述性的敏感性诊断，不作为「headroom 只是对称敏感性」的证据，不进入任何门槛（复审 V1）。

Minimal wording（复审 V1 原文）：

> For each window, define worst loss as
> \(L_w=\max_{a\in\mathcal A_w\cup\{\mathrm{abstain}\}}[\ell_w(a)-\ell_w(S_0)]\),
> using the same admissible actions and loss metric as oracle headroom. Aggregate to \(L_d\) using the same window weighting as \(H_d\). Retain structural-zero windows/days. Report paired day-level \(H_d,L_d\), missingness and action-set coverage, and a prespecified Spearman correlation using average ranks for ties; report undefined correlation when either variable is constant. Failed/missing evaluations are not converted to zero. This analysis is descriptive only, with no gate, threshold or confirmatory use.

附加说明（复审 V1 原文）：

> If actions are searched incompletely, label the extrema as **observed over the evaluated action set**, not globally achievable oracle extrema.

## (b) G_direct 在 20/30/40 个 vehicle-day 上的学习曲线 —— 不加入

不加入（用户裁定，理由见复审 V2）。

## (c) G_direct 的 dev OOF 分组单位定为 vehicle-day —— 加入（用户裁定）

**定位：** vehicle-day 是相关 OOF 计算中明确的最小分组单位（复审 V3）。

Minimal wording（复审 V3 原文）：

> The OOF grouping unit is vehicle-day. All windows and all action rows from one vehicle-day belong to one fold; no action-level or window-level random split is permitted. Every required inner/outer split respects this grouping. OOF predictions for a day come from models and fitted preprocessing that excluded that day. Threshold selection, precision screening and positive-control calculations use the prespecified day-weighted OOF procedure and frozen fold assignment. Before use, validation must assert group disjointness and absence of held-out-day leakage.

附加说明（复审 V3）：保留协议原有的限定。vehicle-day 分组不能消除跨天共享的车辆和日期依赖。复审原文：

> Also preserve the protocol’s existing qualification: vehicle-day grouping does **not** remove shared vehicle/date dependence across days. Any coarser grouping must follow the predeclared dependence-handling procedure, not a post-result preference.

## 定稿与冻结

| 项 | 状态 |
|---|---|
| 定稿措辞 | 待定稿 |
| 定稿版 SHA-256 | 待定稿后写定 |
| 冻结时点 | 须在正式训练启动前 |
