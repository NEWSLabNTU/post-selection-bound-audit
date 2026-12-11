# SEALED_PRIOR_CL992：Wayformer WOMD 登记读数的事前概率（审查方，封存）

写于 2026-12-06 13:57（读钟 13:57:51），会话「Wayformer 装批修订审查（6）」。设计页 `T5\cl992_wayformer_womd_training_package\DESIGN_WAYFORMER_WOMD_20261206.md` 只给本文件的 SHA-256；Wayformer WOMD 联合读数出来之前不打开、不改。读数出来后填观测值并在 CALIBRATION.md 记一行。

区域按模块 v0.4 第 88–96 行的 W 状态（甲：l>0 且 g≥Δ_W；乙：l>0，g<Δ_W，u≥Δ_W；丙：l>0 且 u<Δ_W；丁：l≤0 且 u<Δ_W；戊：l≤0 且 u≥Δ_W；NA：所需点或带缺失）。

| 终点 | 甲 | 乙 | 丙 | 丁 | 戊 | NA |
|---|---|---|---|---|---|---|
| W4（N6 − C-eval，主） | 0.70 | 0.08 | 0.05 | 0.07 | 0.03 | 0.07 |
| W2（S(F0) − N6，关键次要） | 0.10 | 0.10 | 0.10 | 0.45 | 0.20 | 0.05 |

依据（写时已知）：AutoBot WOMD 的 W4 为甲、W2 为丁（12-06 12:58 打开）；nuPlan dev 上 AutoBot 的 S(F0) − N6 为正；Wayformer 的任何策略收益仍锁定，未见。NA 主要来自过门不足三颗时 Δ_W 或合并量不可判。
