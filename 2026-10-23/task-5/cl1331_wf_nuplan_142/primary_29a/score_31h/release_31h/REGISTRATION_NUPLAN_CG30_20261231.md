# nuPlan 留出读前预测 · Wayformer 与 MTR

Tier 3 - 事后改判会失去读前预测的意义。原文与本页一同保留，读数后不得改写 [N01]。
Action: none
Kind: registration
台北时间 2026-12-31 19:36。本页登记已生效的预测，供论文作探索性核对。不改变评分程序、读取权限或主终点 [N01]。沿用 research-core 核对纪律 v4 和文证 v6 [N01]。

## 原句

> 两个 nuPlan 留出格中，如果 CG(F0) 的收益不到事后上界的三成，则 S − CG(F0) 的点值为正。有一格相反，就写这条规律不成立。这是探索性预测，不替换原来的主终点。

来源为主线总表（二）会话 01a2920b-47dc-7981-b42b-9c08a501e3d5 的本人消息 01a2cbdc-4390-7453-8222-868e935fab8b 第六节 [N01]。

## 怎么判

逐模型判一次，使用未舍入点值。先判是否达到前提，再看预测的方向 [N02]。

- 前提沿用提出预测时的可替换窗口径。对本模型合格且可替换的同一批窗，G 为原生首选轨迹相对 CG(F0) 的误差差，即 J(原生) − J(CG(F0))。H 为原生菜单逐窗事后单换最优相对原生的改善，允许不换。先按原权重分别汇总 G 与 H，再算 G/H。不平均逐窗比，不扣校准，不换用校准菜单 [C01][C02][C03][N02]。
- 预测对象是已定的全体合格窗配对点值 D = J(CG(F0)) − J(S)，沿用录制内窗、车日内录制、车日和三颗系统逐层等权及原缺测规则。未出手沿用原处理。CG_S 只作同参诊断 [C03][C04][C05][N02]。
- H 须为正 [C02]。G/H 严格小于三成才触发，恰好三成不触发。触发后 D 严格为正才符合 [C03]，打平或为负均反驳本预测。任一格反驳，就写这条规律不成立。缺项不代填，无有效分母不判 [N02]。
- 逐格报触发及方向。只触发一格只说该格，两格都未触发就写没有检验到。未触发不作反向预测。点值命中不替代原区间判读。两格共用录制，不能算两批独立验证 [C06][N02]。

这条预测由既有观察提出。CG(F0) 同时出现在前提与差值中，单凭命中不能说明菜单可达性或误差可预测性是原因 [N02]。

```claims
C01 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 94 | contains "CG 相对原生 / H"
C02 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 98 | contains "原生输出可保留"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "正数表示误差下降"
C04 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 43 | contains "全体合格窗"
C05 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 33 | contains "它是同参对照"
C06 | line | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 75 | contains "用的是同一批录制"
N01 | nocode | 本会话本人消息第六节逐字引文、会话出处、登记范围与定级
N02 | nocode | 读前固定的严格不等号边界、计量解释与推论限制
```
