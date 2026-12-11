# 用户裁定原文：2026-11-08 00:30（UTC+08:00），评估侧三项

- 背景：跨家族复审 v6（`cl108_cross_review\cross_review_06\response.md`，`1360a2c7…`）Q5 的建议为 (a) ADD、(b) DO NOT ADD、(c) ADD；审查方建议相同。
  - (a) 按复审 V1 的措辞，逐 vehicle-day 报告最坏可得损失 L_d，与 oracle headroom H_d 并列，并报告二者的 Spearman 相关；只作描述，不进入任何门槛。
  - (b) G_direct 的学习曲线（20/30/40 个 vehicle-day）。
  - (c) 按复审 V3 的措辞，把 G_direct 的 dev OOF 分组单位定为 vehicle-day。
- 用户原文（逐字）：

我决定(a) 加、(b) 不加、(c) 加。

- 效力：(a) 和 (c) 以 `EVAL_SIDE_REGISTRATION_ADDENDUM` 的定稿措辞为准，按 F2 须在正式训练启动前冻结（写定 SHA），且不得在看到 D2/dev 结果后修改；(b) 不加入。
