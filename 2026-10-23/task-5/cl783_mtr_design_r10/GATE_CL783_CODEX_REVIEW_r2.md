# CL783 把关（r2；无 r2 的一份被提交检查拒绝，作废）：Codex 对 MTR 设计页 r10（_r5）的整页复审（REVISE，9 条 MUST、1 条 NIT）

Tier 3 - if this is wrong, the MTR page is signed with a false claim about packing effects or with contradictory acceptance rules; recovered before the owner signs.
Action: none
Written 2026-11-30 02:11 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Review [C01]; page reviewed [C02]. Nothing runs.

## 1 结论

十条我逐条对原文核过，全部成立，没有要反驳的。其中两条是实质问题：一是第 1 条，装批检查的两套判据并存；二是第 2 条，“装批造不出几十毫米的收益空间”这句是错的。其余是措辞、引用和时序，改字即可。修改后的文件是 `DESIGN_MTR_THIRD_MODEL_20261130_r10_r6.md`，请同一个 Codex 会话只核这次的差异。

## 2 核对表（项、来源、结果）

| # | 复审意见 | 原文 | 结果与处置 |
|---|---|---|---|
| 1 | 装批检查一套判据 | [C02] 第 131 行沿用两级线；偏离草稿 S4(b) 要求 Top-1 序号相同 [C03]；第 10 节计数翻转、不判失败 | 成立。第 6 节与条款第 3.6 条写明：装批比较里，S4(b) 的“Top-1 相同”由修订 03 第 3 节取代，调查线与坐标线照旧。这处改的是已裁条文，随签字生效 |
| 2 | 撤回“造不出几十毫米” | [C02] 第 156、181、183、211 行 | 成立，我验算了反例：S0 的 ADE 为 50 mm，替换的两个查询 ADE 分别为 0 与 100 mm，最高分互换后 H 从 50 变成 0，坐标差为 0。四处改为以实测为准；AutoBot 的数只是 AutoBot 的观测 |
| 3 | 并列时模型输出核对的判据 | 条款第 3.2 条；[C04] 第 28、46 行按排序取 | 成立。改为：最高分唯一时逐位相同；并列时模型返回的那条须是最大者之一，账本取最小序号 |
| 4 | 概率和的论证与压缩退路 | [C02] 第 167 行 | 成立，偏学究。其余 58 个合计不超过 1e-6 时，6 个也能过门，“只能”说过头了。改为以 64 个查询是模态总体为理由；删去逐路 ADE 的退路，因为它恢复不了逐查询坐标差 |
| 5 | 先判有无状态再说第 1 格 | [C02] 第 234 行；修订 02 第 2 节的无状态出口 | 成立。改为“凡两方都有状态的比较”；同时把对修订 02 的引用从 r2 换成 r5 |
| 6 | NIT：Delta_MTR 的出处 | [C02] 第 210 行 | 采纳，指向第 10 节第 2.1 条 |
| 7 | WOMD 主机与输入的旧描述 | [C02] 第 125、131、143 行 | 成立。第 143 行标为已被取代；第 125 行分清旧的 CL250 缓存与 MTR 的新输入，未来字段由适配器在内存里补；合成内容检查与换批检查分别判 |
| 8 | 检查点证据的时点 | [C02] 第 243 行与第 130 行矛盾 | 成立。启动前指定运行、安排保存；摘要与两机备份在发布时做 |
| 9 | 累积尾组 | [C02] 第 306 行 | 成立。改为“每个完整累积组 256 个”；尾组照训练器实际做法，由执行方记录；BatchNorm 一句改为在每个微批内计算 |
| 10 | 人行横道的出处 | [C05] 第 23 行 | 成立。改为“UniTraj 中 MTR 的切分规则”，与官方仓库是否相同没有核 |

## 3 我的错

r10 只把装批条款并进来，没有回头核 r9 里依赖“旧装批方案”的论断（第 8.2 节第 2 行、第 8.3 节第 1、3 层、第 6 节的两级线）[C02]。第 2 条那句话从 r7 起就在，换成实测之后它既不需要、也不成立。这属于“改一处要追到所有依赖它的句子”这条已有规则管的错，TALLY +1。

```claims
C01 | sha | T5\cl783_mtr_design_r10\REVIEW_CL783_CODEX.md | eb8fd6b176db0ee7d7231b1ac8bb09504da7757a733a8ba0cbdfa9c50684d864
C02 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r5.md | 0151912ba4abf4c6dec4c3750d6a3206b849e9352852428520133a01af480125
C03 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 38 | contains "通过条件是不超过 1 mm 且 Top-1 序号相同"
C04 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | 28 | contains "sorted_idxs = pred_scores.argsort(dim=-1, descending=True)"
C05 | line | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 23 | contains "核不到时写“UniTraj 中 MTR 的切分规则”"
```
