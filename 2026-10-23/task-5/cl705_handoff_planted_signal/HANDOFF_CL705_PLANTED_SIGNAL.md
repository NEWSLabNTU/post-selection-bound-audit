# CL705 交接：植入信号灵敏度对照的问询线，与本审查会话的其余欠项

级别 1 - 写错的代价是新会话按错的状态把关或重写问询包，损失一轮；恢复途径是回到台账与本文件所列的原文件重读。
Action: none
写于 2026-11-28 12:45，审查方（接手 r8 设计页线的那个会话），skills 发布 `T5\cl635_skills_release_active`。收件：新的审查会话。输入：下面点名的文件与台账。写入目标：无。下游：新会话把关 Claude Code 与 Codex 的交付。花费：无。

## 0 先做什么

1. 调用 research-core；读假设与推理台账末尾自 2026-11-28 08:5x 起的各条，再读本文件。
2. 读负责人今天的两份裁定原文 [C01][C02] 与这条线的把关记录 [C03]。
3. 不要打开编号 701 的那个文件夹（名字里带封存一词的英文），直到 Fable 与 Codex 两份答复都已交付并各自把关完。那里是上一会话的封存判断，摘要前缀 c058de8c，全长摘要在台账 11:46 那一条与上一会话给负责人的回复里。答复回来之前若还要重写问询包，写包的人不能看过它。`T5\cl700_planted_signal_design\` 的设计页同样先不读：它写于读完来源之前，含上一会话的设计倾向。

## 1 这条线现在的状态

- 负责人 11:39 的第 3 条意见：灵敏度不能只靠收益空间和带的半宽；先查记录里有没有策略管线的植入信号对照，没有就写一页设计，档位和信号形式送 Codex 和 Fable 问询后再定 [C02]。
- 问询包现行版是 r7 [C04]，回执 [C05]。r1–r6 全部作废。r2、r3 各被发送前审查判了一次 REVISE，两次都成立。
- 已交给负责人、等他发出的两份派发：发送前审查加一次 Fable 调用 [C06]；Codex 作答 [C07]，后者要等审查结论 CLEAN 才发。发没发以负责人为准。
- 没有任何 API 调用发出过（执行方两次自述；上一会话列过目录，没有 fable 开头的文件）。

## 2 你接下来会收到什么、怎么办

- **Claude Code 的发送前审查交付**（`PRE_SEND_REVIEW_CL703_r7.md`、`REPORT_CL703_R7_PRESEND.md`，在 `T5\cl703_planted_signal_consultation\`）。逐条对照来源核。结论 REVISE 时：先把审查所引的来源和问询包第 8 节的十三个来源读完，再改；改包用同目录的生成脚本 [C08]、摘录清单 [C09] 与正文稿 `body_packet_cl703_r7.md`，换新文件名，不要手抄任何来源文字。负责人今天的原话是把所有东西核对完、精读完再修改。
- **Fable 的答复**（`fable_response.md`）与 **Codex 的答复**（`T5\cl702_planted_signal_codex_answer\ANSWER_CL702_CODEX_R7.md`）。按 research-gatekeeping-discipline 第 1 节逐条过六问，可以反驳。两份都把关完之后才打开封存判断，写四栏对照，再给负责人四段式的决定。

## 3 上一会话读完来源后得到的、把关答复时要带着的事实（都已核实，出处见把关记录 [C03] 与问询包）

- 真实标签上已登记并跑过两个标签变体诊断（可加标签、排除本系统的跨种子平均标签），只换训练目标。
- 策略阶段登记为真实标签上运行一次，重跑须记录原因；真实标签入口由解锁文件限定为一次运行。在真实收益上植入若被采纳，要有新的补充说明与披露。
- 记录版协议判读表有对应首轮结果的一行。
- 真实标签的整套运行用了 8 小时 43 分；设计页按合成运行估的成本偏低。
- 推断，未经问询：第二轮的选择臂在同一开发集上比校准参照多兑现约 7.6 mm，信号不在首轮的 111 列特征里；植入对照能支持的句子是“信号在特征里时这条管线认得出”，要与“特征里有没有信号”分开。

## 4 本会话的其余欠项（负责人今天已裁、尚未做）

- 设计页 r9 [C10] 之后的 r10：第 1 节那句话按四个成分重写（三个成分加机制）；第 8.6 节补第二轮与噪声对照的结果区间，动笔前先读噪声对照登记的读法分支；删去“分量很轻”。第 1 节现用的改弱句子负责人还没有确认。
- Wayformer 修订 02：草稿 r3 [C11] 未登记、未签。最后候选稿要加入 U 的位置句、收益空间位置句、四成分的跨模型句，以及灵敏度对照（等这条问询线定下来）；再送 Codex 审一次，负责人对确切字节签字，推送时间戳。在那之前不做 Wayformer 的开发集打分；有没有哪份 Wayformer 派发会自动启动开发集打分，上一会话没有查。
- 仍等负责人一句话：MTR 的并列规则（取最小的 query 编号）；64 个 query 上的概率加权 ADE。
- 更早的欠项：AutoBot 批内位置方向核对的问询与派发（要在 7b 绑定留出账本分批之前有结果）；试运行与 WOMD 试建的派发；MTR 上噪声对照的前向数；研究日志与记忆里今天这一段没有写。
- 交接文件原有的约束照旧：不打开名字里带 sealed 的目录；不读受保护的标签与分数；不连服务器；T5 根目录不做递归检索；取文件夹编号前先列目录；第三个模型的方案要在 AutoBot 留出集揭盲之前锁定，负责人先提揭盲时要提醒。

## 5 上一会话在这条线上犯的错（别重复）

- 两次在没读完来源的情况下写包、改包并交给负责人发出。
- 把自己设计里的选择（在真实收益上植入）写成了问询包的约束。
- 记录搜索只看了合成标签测试，漏了真实标签上的标签变体诊断。
- 凭印象写了三句没有出处的话；把审查的十六个编号数成十四条。

```claims
C01 | sha | T5\cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md | 04cdb06e96026fb6424541e8decca83586b084dc12c2ad7e00a13f45b0ad0253
C02 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
C03 | sha | T5\cl703_planted_signal_consultation\GATE_CL703_R3_PRESEND_REVIEW_r2.md | 9e8439116ffef4dcd5ec25fe0ddd51962501c0d3cbae705688acf9d514a89774
C04 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
C05 | sha | T5\cl703_planted_signal_consultation\CLAIMS_PACKET_PLANTED_SIGNAL_r7.txt | 37082544effa355d42cfe86ee5e0827068c9ce4894f70636308444dda8c11015
C06 | sha | T5\cl703_planted_signal_consultation\DISPATCH_CL703_R7_PRESEND_REVIEW_AND_FABLE_CALL.md | b8496fb5df301d06b9392fcc8c48f79cf7413812209bdde325ce8c8ca8d554b0
C07 | sha | T5\cl702_planted_signal_codex_answer\DISPATCH_CL702_R7b_CODEX_ANSWER_PLANTED_PACKET.md | 6c65e4c0dad0fb768e4f79fdf36855911a2bb3e0ed6b5df550ca2c00b9faecab
C08 | sha | T5\cl703_planted_signal_consultation\build_packet_cl703_r7.py | c2f87ef9dcb3721ad93871976708f5b1d73174d8c2bc388a9f2c7b5f6dbe9072
C09 | sha | T5\cl703_planted_signal_consultation\excerpts_cl703_r6.tsv | 3b2c0ef91f3b20df6a3b9643e48e8b9523118785d20739fec826e17b5347614a
C10 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C11 | sha | T5\cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r3.md | e45ab812dbf2e40458c657afeb77360fb85a91047d3e630c29604de46cb880a7
```
