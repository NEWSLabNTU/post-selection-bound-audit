# CL689 把关记录：问询包 r2 的发送前审查（结论 REVISE，未发送），与问询包 r4

级别 1 - 写错的代价是按不成立的审查意见改包，或漏改成立的意见，问询答复不能用，损失一轮；恢复途径是换新文件名重写重审。
Action: none
写于 2026-11-28 09:36，审查方，skills 发布 `T5\cl635_skills_release_active`。输入：审查文件 [C01]、报告 [C02]、被审的问询包 r2 [C03]、它们所引的源文件。写入目标：本文件、问询包 r4 [C04]。下游：r4 的发送前审查与发送。可能的花费：无。

## 1 交付的核对

| 项 | 依据 | 结果 |
|---|---|---|
| 审查文件与报告的摘要 | 本机重算 [C01][C02] | 与执行方所报相同 |
| 摘要清单 46 项 | 在本目录下运行校验 | 46 项全部相符 |
| 未发送 | 本目录没有 fable 开头的输出文件（本机列目录） | 属实 |
| 缺的事实 1：登记版计划读法一节的其余各行 | 计划原文 [C05][C06][C07] | 属实。第一轮保留草稿五行并写明不设数值新线；第二轮有逐系统报告的点读数一行与两带位置各行 |
| 缺的事实 2：留出登记的报告单位 | 留出登记原文 [C08][C09][C10] | 属实。先按系统配对；两句主句同时列三系统平均与各系统的值 |
| 缺的事实 3：带的形状 | 存下的脚本输出 [C11][C12] | 属实。q 最小 2.534，最大 8.397 |
| 缺的事实 4：启封前补办登记一项 | 计划原文 [C13] | 属实 |
| 倾向 1 至 3 | 问询包 r2 第 3、6、7 节原文（通读） | 属实，程度同审查文件所述 |
| 执行方自己的一次修正（审查草稿行号数错） | 报告第 4 节；保存的草稿与差异文件在 records 目录 | 属其自有工具范围；草稿保留，结论与条目未变。差异文件我没有打开 |

## 2 对每条意见的判断

| 意见 | 对研究问题有什么用 | 是否必要 | 立场 | 没选的做法 |
|---|---|---|---|---|
| 缺 1 | 回答者要知道登记计划里第二轮本来就按带的位置、逐系统读，才能答第 1、3 问 | 必要 | 采纳：补 8 条摘录，第 3 节重写为两轮结构 | 照发 r2；回答者会把方向当成与带无关的一层 |
| 缺 2 | 第 3 问问的就是按三系统平均还是逐系统 | 必要 | 采纳：补 3 条摘录，第 5 节加一句 | 同上 |
| 缺 3 | 第 2 问要粗略概率；q 远离正态值时按半宽折算会偏 | 有用，代价小 | 采纳：表里加 se 与 q 两列，写明半宽等于 q 乘 se | 不加，让回答者自述假设；概率不可比 |
| 缺 4 | 与第 5 问有关 | 次要 | 采纳：补 1 条摘录，放进时点一节 | 不加 |
| 倾向 1 | 同缺 1 | 必要 | 采纳：改第 3 节第一句 | 无 |
| 倾向 2 | 只列一格的后果会推向更难触发它的判据 | 必要 | 改写后采纳：各格能写的话并列放进第 3 节，时点一节删去那一条 | 保留原句并补另三格；仍放在时点一节，位置不对 |
| 倾向 3 | 条件出自登记原文，应让回答者看到出处 | 必要 | 采纳：第 3 问引 [C05] 对应的摘录 | 无 |
| 摘录 C33 不是整行 | 无 | 说明即可 | 采纳：第 9 节标题注明 | 无 |

这些意见都是补事实与去倾向，没有一条削弱或改变所问的问题；我没有可反驳的。

## 3 我的差错

- 问询包 r2 只摘了登记计划读法一节里的三行。这一节我在本会话读过全部各行，写包时只取了与“方向”二字直接相关的三行，没有从“第 1、3 问要回答者用哪些登记要素”倒推该摘哪些。属于既有规则已覆盖的失误（问询包从所问的量出发追溯依赖），不加新规则。
- 我对负责人说两份派发可以同时发。Codex 已按 r2 作答 [C14]，现在两位回答方手里的文本不同，要补一轮。该说的是等发送前审查过了再发 Codex。

## 4 处置

- 问询包 r4 [C04] 取代 r2；同目录的 r3 是被提交门拒绝的中间稿，不用。
- r4 仍须发送前审查，由交付报告 [C02] 的会话做，派发另写。
- Codex 的答复 [C14] 我没有打开，r4 写完并审过之前不打开；审过之后给 Codex 一份补充派发，请它对照 r4 说明各题答复有无改变。

```claims
C01 | sha | T5\cl689_direction_reading_consultation\PRE_SEND_REVIEW_CL689.md | 93279cebc5db05cd763b786523ad2765553cd15399f547ef1342737769fdd896
C02 | sha | T5\cl689_direction_reading_consultation\REPORT_CL689_PRESEND.md | dab128374e59140a9dc4b44fd1d97f67e5c9a709c8734e6fbd3bbe4b717cf984
C03 | sha | T5\cl689_direction_reading_consultation\PACKET_DIRECTION_READING_r2.md | 2736327b94286bf766cf6dc2211d15e074a417d60b5d99412a566c5c441b63de
C04 | sha | T5\cl689_direction_reading_consultation\PACKET_DIRECTION_READING_r4.md | 368fbaa310355aaeb87ebfd19a6c105fd2ac44d1b8e167dec491769952be6118
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 375 | contains "均不设数值新线"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 384 | contains "分别报告每系统，均值不选优"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 387 | contains "在两带内"
C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "先按系统配对"
C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 78 | contains "the mean of three separately trained systems"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 80 | contains "systems {a}, {b}, {c} mm"
C11 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex q=8\.397 | exactly 1
C12 | output | T5\cl686_design_r8\theta_bands_cl686_run2.txt | regex q=2\.534 | exactly 1
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 340 | contains "启封前须补办的登记及办理情况"
C14 | sha | T5\cl690_direction_reading_codex_answer\ANSWER_CL690_CODEX.md | e477de8748d132eee9691207eb5270a6c15e5852b813ce972ba29e6906208955
```
