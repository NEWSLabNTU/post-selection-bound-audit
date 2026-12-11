# CL703 把关记录：问询包 r2 的发送前审查（结论 REVISE），与问询包 r3

级别 1 - 写错的代价是带倾向或缺事实的问询包被发出，答复不能用，损失一轮；恢复途径是换新文件名重写。
Action: none
写于 2026-11-28 12:10，审查方，skills 发布 `T5\cl635_skills_release_active`。输入：审查文件 [C01]、报告 [C02]、问询包 r2 与它的五个来源。写入目标：本文件、问询包 r3 [C03]、发送脚本 [C04]。下游：负责人把新的两份派发发出。花费：无。

## 1 结论

审查的六条决定性意见与八条次要意见，我逐条对照来源核过，全部成立，全部采纳，没有反驳的。问询包 r2 作废，由 r3 取代。没有任何调用发出（执行方自述；目录里没有 fable 开头的文件，已列目录确认）。

审查方自己的错（r2 是我写的）：

- 标题替论文写了结论。
- 第 4 节只给三系统平均。12 条逐系统的带里有 3 条达到 Δ，这是我上午自己算出来并写进修订 02 的事实，写问询包时没有放进去。
- 运行耗时只抄了合成标签那一次的 3 小时 8 分。真实标签的运行是 8 小时 43 分 [C07]，当时报告的事前估计是 3 到 3.5 小时 [C08]。我在设计页里按前者估的成本（每个档位 1.6 小时、15 次运行约 24 小时）因此偏低，按实际耗时比例约为 2.8 倍，属推断，设计页下一版改。
- 三句没有出处的话是凭印象写的。

## 2 核对表

| 审查意见 | 来源 | 核对结果 | r3 的处理 |
|---|---|---|---|
| 1.1 标题先写了读法 | 问询包 r2 第 1 行 | 成立 | 标题改为不含判断；第 1 节用途段改为中性 |
| 1.2、2.1 只给三系统平均 | [C05]、[C06] | 成立：三条逐系统的带达到 Δ | 第 4 节表格改为逐系统加平均共 16 行，由脚本从报告生成，另出一行计数 |
| 2.2 真实运行耗时 | [C07] | 成立 | 摘录三次运行的行与事前估计 |
| 2.3 单个动作收益相对 Δ 的大小 | [C09] | 成立 | 摘录三行占比、出手窗口的 1% 分位 |
| 2.4 可替换窗口 2,455 个与零扩展 | [C10] | 成立 | 第 1 节写明并摘录三行 |
| 2.5 登记的报告量 | [C11] | 成立 | 摘录定义与真实值两行 |
| 2.6 植入测试的其余策略 | [C12] | 成立 | 摘录三行 |
| 1.3 问题 2 只点名两个尺度 | 问询包 r2 | 成立 | 问题 2 不再点名尺度，请回答者自己说用哪个 |
| 1.4 问题 4 问法不对称 | 问询包 r2 | 成立 | 两处都问“是否需要，需要的话是哪种” |
| 3.1 “smooth” 与公式不符 | [C13] | 成立：含带阈值的交互项 | 改为照公式描述 |
| 3.2 噪声 40 只对替换成立 | [C13] | 成立：删除标签为 30 | 写明两者 |
| 3.3 “operational reference” 无出处 | [C14] | 出处在第二阶段修订，r2 没列 | 加为来源并摘录 |
| 3.4 “中位数几百个” 无出处 | [C15] | 成立：来源只有总行数 | 改为总行数 |
| 3.5 K = 31 的两个预测器没交代 | 问询包 r2 | 成立 | 第 5 节写明，并在第 0 节说明无标签的句子是我们自己的描述 |
| 3.6 headroom 取的哪个系统 | [C16] | 成立 | 摘录整行（三个系统与平均） |

执行方的三处自述错误（审查文件改过两次并保留草稿、抬头时间写错、子代理被权限拦下）：不影响审查内容。审查文件的引文我没有逐条重核，只核了上表所列的来源行；属执行方自述，未核。

## 3 没有做的

- 没有改发送脚本说明文字里上一轮的字样，只换了钉住的摘要、文件名与输出目录。
- 给 Codex 的旧派发（钉 r2）作废，未发出过（按我上一轮的交代，它要等审查 CLEAN 才发）；是否确实未发，以负责人为准。

```claims
C01 | sha | T5\cl703_planted_signal_consultation\PRE_SEND_REVIEW_CL703.md | 9ab4ec242c8b280187227ff9ef85653a2bb83bfb02e51ad3cf4ac9401fb1eaaa
C02 | sha | T5\cl703_planted_signal_consultation\REPORT_CL703_PRESEND.md | 0cfd8d3036df7164a4cbdd59cb3e208c38bf9ed7611135bedad04a3532a33d64
C03 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r3.md | a5a18805504597570071f5503aa6c38bd03908ee5f45bdb1373ad05f2e726736
C04 | sha | T5\cl703_planted_signal_consultation\send_packet_cl703_r3_stream.py | 01e7fe32cda230cbea558c41f37ea35895856f1443638e3ce87e3153ea83543f
C05 | line | T5\cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt | 6 | contains "SYSTEM_BANDS_REACHING_DELTA total=3 of 12"
C06 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 457 | contains "1.6199088450400445"
C07 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 57 | contains "8:42:49"
C08 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 148 | contains "3–3.5"
C09 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 826 | contains "0.19499059511663913"
C10 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 14 | contains "2,455"
C11 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 188 | contains "预测均值对实现均值"
C12 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 139 | contains "−20.34"
C13 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 71 | contains "N(0, 30²)"
C14 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 73 | contains "操作性参考"
C15 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 34 | contains "1,647,996"
C16 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 215 | contains "63.89898100055541"
```
