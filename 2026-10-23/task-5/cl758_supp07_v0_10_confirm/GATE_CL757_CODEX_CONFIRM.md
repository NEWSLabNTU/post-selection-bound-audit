# 把关记录：Codex CL757 差异确认（REVISE，两处）与负责人 00:26 第 2 条

级别 3 - 写错的代价是签字的 07 里留着一条有歧义的聚合规则、或一句没有依据的从置换表到真实表的推论；恢复途径是 CL758 差异确认与负责人签字前核对。
Action: none
写于 2026-11-29 00:32，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。对象：CONFIRM_CL757_CODEX.md [C01]；07 v0.9 [C02] → v0.10 [C03]；设计页 r4 [C04] → r5 [C05]；负责人 00:26 [C06]。

## 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| CL757 交付摘要 | 本机重算 [C01] | 一致；第一行 VERDICT: REVISE |
| v0.9、r4 摘要未变 | [C02][C04] | 一致 |
| 第 1 点：A 三个系统相同，聚合可先平均带符号 β | 05 第 30 行 [C07] | 成立：A 与 a_k 只由特征算，三个系统相同；Σ w·F² 也只由特征与权重算。Codex 的例子按 β 取 −3、+1、+1：均值 −1/3，反向大小 A(−F)/(3Δ)；只在负的系统里平均会得 3A(−F)/Δ。v0.9 第 39 行 [C12]“三个系统各算，再取平均”没说平均哪一个量，确有歧义 |
| 第 2 点：“只用于本量”与“同一批也用于第 8 项”矛盾 | v0.9 第 34 行 [C13]；r4 第 18 行 [C14] | 成立，两处同一句里自相矛盾 |
| 第 3、5、6、7、9 点已落实 | Codex 原文 | 与审查方 CL756 的核对一致，不再重核 |
| 第 8 点：Codex 同意不加禁令，理由是对齐读数不能确定恢复在真实表上如何变化 | Codex 原文 | 事实对（v0.9 第 39 行 [C12] 对齐只作描述，负责人 00:14 原意）；但它没处理“后半句的依据”这一层，见下 |
| 05 第 6 节第 1 条后半句是从置换表推到真实表 | 05 第 71 行 [C08] | 是：前半句是置换表上的恢复，后半句是“第一轮没兑现不是不灵敏”，第一轮在真实表上 |
| 登记里有检验这一推论前提的读数 | 05 第 51 行 [C09]、第 44 行 [C10]、第 74 行 [C11] | 有：真实运行对零档的 U 位置；“严格低于或严格高于全部零档”的划分在第 44 行 [C10] 已用于触发条件性后续，第 74 行 [C11] 已给范围内外的句子 |
| v0.10 改动行逐句复读 | `diff` v0.9 → v0.10 | 只改标题、写定行的沿革、第 3 节第 3、8 项、第 4 节“不能写”一处、第 5 节第 7 项、claims 四行 |

## 对三点的判断

1. **聚合（采纳）。** 作用：对齐句每个形式只有一句，必须有一个确定的三系统值。必要：v0.9 的写法允许两种算法，结果差到 9 倍。方向：不改论断，只消歧义。改为先平均带符号 β̄_F，再算 k̄_F 与分支；参照的每个置换同规则。否决的另一种：各系统分别按符号算再“同向的平均、反向的另报”——三个系统符号不一时一句话写不出来。
2. **措辞（采纳）。** 改为“供协方差与对齐两项共用”，设计页同改。
3. **第 8 点（照负责人改，审查方独立同意）。**
   - 审查方的错：CL756 给的理由“加了会与已签条文冲突”不成立，07 第 5 节本来就在逐句改已签条文。
   - 负责人的方案是写明依赖，不是加禁令。我独立核过：后半句的依据是“置换后的排布与真实排布对这条管线的产出没有可测的差别”，登记里的 U 位置正是检验它的读数；Codex 担心的机制（尾部重新分配改变选择与弃权）作用在管线产出上，U 的位置正好在这一层看得到。所以条件化把后半句从“无依据的推论”变成“前提已检验、未被否定的推论”，论断更站得住，没有变弱。
   - 我加的两处限定（记为审查方补充）：（a）只看对应策略的三系统平均 U，划分沿用第 44 行 [C10]，不加新量（负责人“此后不再加读数”）；（b）前提成立只到“未被否定”的层次（一个量、有效抽次的分辨率），“不能写”里加“两种排布下植入的恢复相同”。
   - 范围之外两侧都只写前半句：低于全部说明真实排布让管线更差，高于全部说明管线用上了排列结构；两种情形下置换表都不是真实表的可替代背景。
   - 否决的另一种：用对齐读数 k_F 作前提（例如 |k_F| 小于最低档才写后半句）——对齐只作描述（负责人 00:14），也不能说明恢复如何变化（Codex CL757 同此）。另一种：照 Codex 不改——后半句的依据仍不写出，审稿人追问时没有可指的读数。

## 产物

- 07 v0.10 [C03]；设计页 r5 [C05]（加“置换表到真实表”一条与两行结果；封存先验只给摘要前 16 位）；裁定记录 [C06]；CL758 派发（同目录）。

## 未核

- 无。本轮只读文件：Codex 原文全文、v0.9 全文、r4 全文、05 正文全文、v0.10 与 r5 的改动行。

```claims
C01 | sha | T5\cl757_supp07_v0_9_confirm\CONFIRM_CL757_CODEX.md | 5ea5efb4bbe43ba530a9676f665ecac292958f3b2eb1baaeb839ea51523a76ae
C02 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_9.md | 921aa8c9517cb4a16afd22ebcb0bd6d3e021452a65bd504bf02ca2ffc66ccb62
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_10.md | 096375bea196db7f81d266ada1edef77b8d49f1481851cf9c2b7c7e4b26894b8
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r4.md | 742dd7d5a43e293a294358c34b510fbbab57577cb6be64ce054ac9e02c175c39
C05 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r5.md | 09b4f6e13a0e4f92186d48c40ab0bfdf7f068c2593cd6b54558afe091ee1e680
C06 | sha | T5\cl758_supp07_v0_10_confirm\RULINGS_2026-11-29_0026.md | eaa7b8e97272e979845d3c7eca902f2520deb2a09f911b2b4b345c8eda892899
C07 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 30 | contains "A 与 a_k 只由特征算，三个系统相同"
C08 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 71 | contains "L* 存在时，写第一轮没兑现不是这条管线对这些形式"
C09 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 51 | contains "真实运行对零档，G_direct 与 P_del 各自"
C10 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 44 | contains "U 的真实值严格低于或严格高于全部 B 次第一族零档时"
C11 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 74 | contains "高于全部，写“用上了与排列有关的结构”"
C12 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_9.md | 39 | contains "三个系统各算，再取平均"
C13 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_9.md | 34 | contains "只用于本量"
C14 | line | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r4.md | 18 | contains "只用于本量"
```
