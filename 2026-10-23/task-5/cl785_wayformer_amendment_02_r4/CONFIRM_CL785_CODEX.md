REVISE

# CL785 · Amendment 02 r7 差异确认

确认对象为 r7，SHA-256 为 ab661a524f07ebed3fd1c58f6c15f4d7a73b90bbb46b4ec216b44e43ceb33103。派发摘要与来件一致，配套回执末行为 RESULT: PASS，六个绑定输入的摘要均相符。以下行号中，r7、登记、把关分别指本派发 C04、C06、C03；计划指 WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md。逐行比较的是 C05 r5 与 C04 r7。

| 原复审项 | 结论 | 依据与仍须处理之处 |
|---|---|---|
| MUST 1 · 四成分的参照 | PARTLY | r7:53、69、71 正确限定各项参照，第三项只含 N6 − C-med 和 S − N6，O11/O12 保留描述角色。但 r7:7 原样保留 “four components, each read for each model against its own Delta”。同一份修订因此既要求又禁止对第四项机制读 Δ。将第 7 行的总述改为 each read under its registered reference 即可。 |
| MUST 2 · 成分命题 | PARTLY | r7:55–61 已锁定三颗 H 带全部严格高于 Δ 的合取，Hdel、Hcomb 只作描述。r7:63、73 规定四个指定策略的三系统 U 带全部严格低于 Δ 才可成句，混合或必要输入缺失时不写命题。但新固定句 r7:67 写成 “every registered first-round policy”，超出了实际参与判断的四项，反例见下。 |
| MUST 3 · H 的指标与窗口域 | PARTLY | 接受把关:13 的纠正：全打分窗、结构零和日等权已由登记:259、269 规定；我在 r5 复审时漏查了这条。计划:13 确定主指标为三秒 Top-1 ADE，计划:43–45、136 支持 Wayformer 的 H 定义、删除域和 31 个非目标槽。r7:55 却在适用于两模型的段落把结构零条件统一写为 N ≤ 31，AutoBot 反例见下。 |
| MUST 4 · 缺数与失败出口 | RESOLVED | r7:73 对非有限点、不可用带及其原因、不能判定的位置、缺少必要输入、必需拟合失败均有处置；半宽比要求两个端点可用且 Δ > 0。登记:259、261 及计划:36、45、81、85 支持这些分支。修订 03 r10:44 的缺产物与复算失败仍按原条款处理。 |
| MUST 5 · 符号优先级 | RESOLVED | r7:25 先判任一点非有限，再判零，最后比符号。零与 NA 同行时只会输出 unavailable。 |
| NIT 1 · 带类别归属 | RESOLVED | r7:55 只把修订 03 r10:44 的 (a) 类归于三系统 H。Hdel、Hcomb 在此按同样格式作描述，没有扩大对历史带登记的断言。 |
| NIT 2 · 正式账本及发表规则 | RESOLVED | r7:53 明定固定句描述正式账本，覆盖量的发表仍遵循修订 03 r10 §§5、5A、6，包括精确比较、先验界的适用条件和完整性暂停。 |

## 差异中需要修订的两处新文字

1. **r7:55 的结构零须按模型自己的 K 判。** r7:53、55 将第一成分用于每个模型。登记:269 用 N ≤ K，登记:271 将原模型的槽数写为 14；计划:136 的 31 是 Wayformer 的模型替换。设 N=20，AutoBot 某合法替换的收益为 +4 mm，其余替换收益均不高于它。登记给 AutoBot 的 H 为 4 mm，若按 r7:55 的 N ≤ 31 则强制为 0。同窗 Wayformer 按自己的 K=31 取 0 正确。保留登记式 N ≤ K，并分别绑定 AutoBot 的 14 和 Wayformer 的 31，便可保留原窗口域和原数值。问题在常数的适用范围；第 136 行作为 Wayformer 槽数的出处准确。
2. **r7:67 的固定句须点明四项策略。** 计划:36 的阳性对照除 S0 后为 R_swap、调阈 H_cv、G_direct、P_del。计划:21–27、83 还登记了其他第一轮策略变体。例如这四项的三系统 U 带均低于 Δ，而强制出手 G_direct 的带含 Δ，r7:63 的条件仍满足，第 67 行却断言每个登记的第一轮策略都低于 Δ。可改为 “For each of the four non-S0 policies in the registered positive control, the three-system band of full-window realised gain lay below the model’s own Delta.”

另有一处由差异留下的内部冲突，即表中 MUST 1 的第 7 行与新第 53、71 行。以上三处均直接影响修订允许写出的结论。本次只新建本确认文件。
