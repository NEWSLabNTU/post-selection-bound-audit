# CL703 把关记录：问询包 r3 的发送前审查（结论 REVISE），与问询包 r7

级别 1 - 写错的代价是带倾向或缺事实的问询包被发出，答复不能用，损失一轮；恢复途径是换新文件名重写。
Action: none
写于 2026-11-28 12:41，审查方，skills 发布 `T5\cl635_skills_release_active`。输入：审查文件 [C01]、报告 [C02]、问询包 r3 与它的来源。写入目标：本文件、问询包 r7 [C03]、发送脚本 [C04]。下游：负责人发出新的两份派发。花费：无。

## 1 结论

审查的一条决定性意见与四条可补意见都成立，全部采纳。没有任何调用发出（执行方自述；目录里没有 fable 开头的文件，已列目录确认）。问询包 r3 作废，由 r7 取代（r4 被提交检查拒绝，r5、r6 是中间稿，都不用）。

这一轮我按负责人的要求先把来源读完再改。读完之后，问题不止审查指出的那一条：r2、r3 两版都缺了与七个问题直接有关的登记条文与已有结果，根源是我写包之前只读了自己认定有关的行。

## 2 读了什么

- 全文读完：策略阶段登记冻结版及补充说明 01–04；第二阶段登记修订冻结版；策略流程代码的派发与报告；记录版协议 v0.70 的第 8–10 节；首轮结果公布后的裁定记录；占位真值结论记录；审查文件与执行方报告。
- 部分读：首轮结果报告的第 0–6 节全文、G_direct 表全部行、其余各策略表的 U 行与带行及所引的行、A.3–A.5、迁移表、诊断节的开头与两处 U 行，其余表未读；第二轮留出登记的第 0 节、第 2 节与第 3 节开头；第二轮两份 dev 报告只读了所引的表行与表头；种子 2 的 oracle 层报告只读了表 1 末尾与表 2。
- 登记修订的补充说明 1–7：2、3、4、6、7 读了全文或绝大部分，1 与 5 各读了开头约 2,600 字节。它们登记的是 oracle 层的事后探索分析与并列规则的更正，没有与七个问题有关而包里缺的条文。
- 未读：第二轮各规格文件。

## 3 核对表：审查意见

| 审查意见 | 来源 | 结果 | r7 的处理 |
|---|---|---|---|
| 2.1 第 5 节与问题 6 预设在真实收益上做 | 问询包 r3；负责人 11:39 的四条意见 | 成立。标签来源负责人没有定过，是我封存设计里的选择，被我写成了条件 | 第 6.4 节明写标签来源未定；第 6.3 节只列登记事实；问题 6 分两支问 |
| 3.1 登记的“不主张”与呈现规则 | [C05]、[C06] | 成立 | 第 6.1 节摘录 |
| 3.2 保守因子 c | [C07] | 成立 | 摘录并在第 1 节交代 |
| 3.3 参照尺度与删除侧 headroom | [C08]、[C09] | 成立；数值在种子 2 的 oracle 层报告里有 | 摘录定义、删除侧 headroom，并补种子 2 的五个参照值 |
| 3.4 P_del 的预测对实现 | [C10] | 成立 | 摘录 |

## 4 核对表：我读完来源后自己发现的缺漏（审查没有提）

| 缺漏 | 来源 | 为什么与问题有关 |
|---|---|---|
| 真实标签上已经登记并跑过两个标签变体诊断（可加标签、排除本系统的跨种子平均标签），只换训练目标 | [C11]、[C12] | 问题 1、5：已有的“换标签再跑同一条管线”的先例与它的读法边界 |
| 策略阶段登记为真实标签上运行一次，重跑须记录原因；真实标签入口由点名单张表的解锁文件限定为一次运行 | [C13]、[C14] | 问题 6 |
| 登记修订写明 dev 是开发数据 | [C15] | 问题 6 |
| 记录版协议的判读表里有对应本结果的一行 | [C16] | 问题 5 |
| 合成测试的第三套标签（重尾加稀疏大收益）的读数、强制出手诊断与排序版本的读数、分段耗时 | [C17] | 问题 1、3、4 |
| 真实结果里 G_direct 出手的窗口数、实现收益的分位数与集中度、分数与真实收益的窗内秩相关 | [C18]、[C19] | 问题 2、5 |
| 同一开发集上后来的第二轮结果（直接修正、一次前向规则、带先验的选择）与机制发现 | [C20]、[C21] | 问题 1、4、5：真实信号存在但不在首轮特征里 |
| 负责人已定的两条（校准参照不作灵敏度对照；灵敏度不能只靠收益空间和带的半宽） | 负责人 11:39 的意见 | 回答者需要知道哪些已定 |

## 5 审查方的错

- 我在 11:4x 回报“记录里有一项植入信号对照”时，没有读到标签变体诊断与“运行一次”的登记条文。设计页与封存判断都写于这之前。封存判断不改；设计页等答复回来后出下一版。
- r3 的派发写“十四条”，审查文件是十六个编号；数错了。
- 我此前两轮都在没读完来源的情况下改包并交给负责人发出。

## 6 未核

- 审查文件的引文我只核了上面两张表所列的来源行。
- 执行方的拒绝用例与第 0 步是它的自述。
- 第二轮“每个合法替换一次前向”与“在同一批开发日上从多个变体里选出”取自留出登记第 0.2 节与第二轮报告的表头，未逐条摘录。

```claims
C01 | sha | T5\cl703_planted_signal_consultation\PRE_SEND_REVIEW_CL703_r3.md | d91cfe504f3ddc396715e1074c136ad3163a832e5a87c387947e2ff0d3b95e53
C02 | sha | T5\cl703_planted_signal_consultation\REPORT_CL703_R3_PRESEND.md | 99b8c71440d8829024b6994768ab72813d58493593f2c2f6d8764343b180c259
C03 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
C04 | sha | T5\cl703_planted_signal_consultation\send_packet_cl703_r7_stream.py | ae94936a5f527afc81826ef5177f2697b43bf979c4b2a376a3f16e6122824477
C05 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 216 | contains "不说明 headroom 原则上不可学"
C06 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 200 | contains "不叫置信区间"
C07 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 194 | contains "c 没有用处"
C08 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 278 | contains "下面四个量与 H̄ 并列报告"
C09 | line | T5\cl152_seed2_oracle_descriptives\REPORT_CL152.md | 59 | contains "28.566"
C10 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 762 | contains "413.7596436908994"
C11 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 18 | contains "只在每次拟合的训练动作表上替换回归目标"
C12 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 117 | contains "0.21929432460236914"
C13 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 58 | contains "整个策略阶段运行一次"
C14 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md | 5 | contains "限定为一次运行"
C15 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 442 | contains "dev 是开发数据"
C16 | line | T5\cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md | 92 | contains "本策略族在该设定下不可兑现"
C17 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 111 | contains "heavy 标签上各策略的嵌套 U"
C18 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 212 | contains "acted 211, windows 2915"
C19 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 1082 | contains "0.009760650752063808"
C20 | line | T5\cl244_correction_cheap_spi_ensemble\REPORT_CL244.md | 30 | contains "13.656 [7.291, 20.022]"
C21 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 43 | contains "+7.620"
```
