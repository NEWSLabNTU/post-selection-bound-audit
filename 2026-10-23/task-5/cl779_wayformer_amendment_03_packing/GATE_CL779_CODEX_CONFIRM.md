# CL779 把关：Codex 对修订 03 r2 的差异确认（REVISE，三条 MUST）

Tier 3 - if this is wrong, a packing clause that misses a comparison, a bound that is not a bound, or a success sentence without an existing band goes into the Wayformer registration; recovered before the owner signs the exact bytes of r3.
Action: none
Written 2026-11-30 00:12 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Confirmation file [C01]; amendment r2 [C02]; amendment r3 [C03]. Nothing runs; writes: this file.

## 1 结论

三条 MUST 我逐条对原文与推导核过，都成立；SHOULD 七条也都采纳。没有反驳。复审同时确认了 r2 的严格范围公式、全部重抽的存在性判据、留出轮只限 θ 点值与日带、两维度写法与批 128 措辞（RESOLVED）。r3 只改这些地方。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | B10 有登记的改批测试，不只证书一对 | 计划第 72 行“固定置换与改批测试每颗末轮 checkpoint 均做”[C04]；交接 (a) 写“any registered changed-batch check”[C05] | 成立：r2 第 3 节只写了正式对证书一对 |
| 2 | 第 5.2 节前言“弃权与不可替换窗读数与界都取 0”与 H 行冲突 | r2 [C02] 第 5.2 节前言与 H 行 | 成立。反例：唯一替换正式收益 −0.1 mm、e(S0)=0、e(r)=0.2 mm，另一种装批收益可为 +0.1 mm，H 由 0 变 0.1，界却写 0 |
| 3 | 登记了带、但已存结果不可用时点值能过检查 | r2 第 5.8 节“没有已存带的读数只查点值”[C02]；带函数在城市有效天数为 1 时判不可用 [C06] | 成立：需分“只登记点值”与“必需的带不可用 / 缺文件” |
| 4 | 策略的主变体 | 计划第 36 行阳性对照“调阈 H_cv、G_direct、P_del（后三项嵌套 OOF）……全窗 U”[C07]；第 83 行另列固定 τ=0 与强制 G_direct | 成立，r3 写明主变体，其余变体列为不覆盖 |
| 5 | Δ_r 在 se*_r ≤ S*_r 时先除后判会出错 | r2 第 5.6 节 [C02] | 成立，r3 先判存在性再算 |
| 6 | 等号：区间缩成一点等于已存值时，严格同侧判不出“不变” | 推导 | 成立；r3 改为“登记判法（含等号约定）在整个区间上取值不变” |
| 7 | 留出轮的完整性与坐标检查不需要标签，可在接标签前做完 | 计划第 342–345 行 7b 顺序 [C08] | 成立，r3 前移 |

## 3 逐条：原判断、复审意见、现判断、理由

- **MUST 1（改批比较）。** 原：第 3 节只管正式对证书。复审：B10 改批测试的翻转会漏报。现：采纳。r3 定义“装批比较”包括正式对证书与 B10 改批测试，每一对都做完整性检查、计数与报告；证书与界只用正式对证书这一对。被否的做法：把 B10 改批测试也并入界的计算。理由：界的对象是正式账本的读数在两种装批之间的差，证书账本这一对就是它的定义；B10 测试是另一个登记检查，只需要它的翻转被计入并报告。
- **MUST 2（弃权零界）。** 原：前言一句概括。复审：H 在可替换窗、正式值为 0 时仍须取行界。现：采纳。r3 区分“拟合策略的弃权（选择固定）取 0”与“无合法替换的窗取 0”，H 在有替换的窗总取行界；迁移读数写成 A、B 两支，含 c = a* 与保持弃权取 0，无替换窗不进替换一支。
- **MUST 3（缺带）。** 原：无已存带就查点值。现：采纳。r3 先把每个读数归入四类之一：只登记点值；登记了带而已存结果按带函数的原因不可用；带文件缺失；带可用。前两类只证点值，第二类另报不可用及原因、不说带端；缺失与重现失败即停。
- **SHOULD 七条**（主变体命名；先判存在性再算 Δ_r；等号按登记判法；留出轮引用输入与只限日带、完整性前移；成功句写清 b 是点的界、端点给范围；失败种子不进三系统与迁移；控制用例补三个合成用例并写明 beta）：全部采纳，分别在 r3 第 5.1、5.6、5.8、7、6 节与设计页 r3 第 3 项。

## 4 我的错

- r2 第 5.2 节前言把“拟合策略弃权”与“oracle 弃权”混写成一句，与我自己表里的 H 行矛盾；写完没有拿前言逐行对表。TALLY +1（派发自身前后对照，规则已有）。
- 第 3 节只照证书一对写，没有回到交接 (a) 的原文范围。

## 5 下一步

r3 与设计页 r3 交同一 Codex 会话做第二次差异确认，然后请负责人对确切字节签字。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM_CL779_CODEX.md | 82e960a18215bb037ffc44249677d88edbacb758fbcac5e0e155415fe10dd17e
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r2.md | 175ed686f5fbcbf5c421600047ed044b18d87a57a2dcb2c375d3812d35b488bd
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r3.md | d2dd84b50845aef1a472f3d4a63e1c4101c962769db2c5cb64597b01644d39cb
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "固定置换与改批测试每颗末轮 checkpoint 均做"
C05 | line | T5\cl775_cl715_close_rulings_2213\HANDOFF_CL775_PACKING_CLAUSES_WAYFORMER_MTR.md | 14 | contains "any registered changed-batch check"
C06 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 206 | contains "a city has effective n=1"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 36 | contains "调阈 H_cv、G_direct、P_del（后三项嵌套 OOF）"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 345 | contains "无标签前向与账本"
```
