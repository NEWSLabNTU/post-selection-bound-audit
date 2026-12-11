# CL805：Codex 确认轮（REVISE，两项部分解决）核对，及 r5 的改动

Tier 1 - 写错的代价是修订 04 带着与冻结判读冲突的措辞去签字；签字前可改，未读任何标签。
Action: none
写于 2026-11-30 18:33，审查会话“Wayformer装批修订审查”（skills 发布 `T5\cl635_skills_release_active`）。确认答复 [C01]；修订 r5 [C02]（提交检查只因登记正文不带 Tier 行而拒收，33 条 claims 全部相符）；设计页 r5 [C03]。

| 项 | r3 的写法 | 意见 | 核对与判断 |
|---|---|---|---|
| M1 缺带时的判读 | 把“必需的带 NA”算作不可得，与只报数值分开 | 搜索判读缺一条带按冻结规则就是只报数值；重测判读里已有定义的负上端仍要输出见证 | 成立，我那句与冻结规则冲突 [C04][C05]。r5：两版各自交给冻结判读器、各按其优先次序读，单个量的可得性照登记保留；只把前提失败和零分母停读单列。 |
| M1 配对差 NA | 任一必需重抽无定义就整个差记 NA | 点存在时只应带 NA | 成立，与计划第 274 行“保留可用点”一致 [C06]。r5 照此写。 |
| M1 设计页结果表 | 仍按“分支相同/不同” | 应按句子集合，并补前提失败的行 | 成立，设计页与修订不一致。r5 表改为四行。 |
| M4 设计页 AutoBot | “两模型都在原生距离顺序的输入上读” | AutoBot 的实际输入是登记版，结构只保证输出等价 | 成立，是对输入性质的过宽说法。r5：Wayformer 读 S；AutoBot 读登记输入，按结构其输出与重排后相同，这是二者可比的理由。 |
| 负责人补充：目标的两个索引 | 写“target index”（单数） | 0 号是前置的目标副本，1 号是缓存第 0 槽的目标；诊断脚本两个都固定 | 成立，已核 diagnostic_i2_r5.py 第 18–21 行 [C07]。r5 第 1 节事实 1 和第 2 节第 1、3(c) 项都写明 0 号与 1 号。 |

这一轮两项都不是钻牛角尖：M1 的旧措辞到读数时会压掉冻结规则要求输出的见证；M4 是设计页对 AutoBot 输入说了没有证据的话。改动都照答复给出的补法，范围只限这几句。

```claims
C01 | sha | T5\cl805_wayformer_amendment_04\CONFIRM_CL805_CODEX.md | 4b628534a712496c001fa7561d71dd7df7ed2497d77bfcc1a86b0eda42c7eef5
C02 | sha | T5\cl805_wayformer_amendment_04\AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md | b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa
C03 | sha | T5\cl805_wayformer_amendment_04\DESIGN_WAYFORMER_AMENDMENT04_SLOT_ORDER_20261130_r5.md | 783a873d888979d69720146bdb85a13506f6df9793f3749effd1217b832a74c3
C04 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 11 | contains "六条所需带中任一缺失或为 NA，只报数值"
C05 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 43 | contains "另一颗或另一种带为 NA 不能否定已知的负上端"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 274 | contains "保留可用点及独立量"
C07 | line | T5\cl788_wayformer_ledger_stage_b\code\diagnostic_i2_r5.py | 20 | contains "Keep both representations of ego fixed"
```
