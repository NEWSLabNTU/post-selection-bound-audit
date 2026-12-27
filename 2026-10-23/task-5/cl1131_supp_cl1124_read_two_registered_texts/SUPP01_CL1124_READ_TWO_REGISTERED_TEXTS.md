# 补充 01（CL1124 乙节）：读取线可以读两份已签字的登记文本；另更正 CL1130 里一处收件会话的写法

Tier 1 - 判错的代价：读取线答“顺序对照要不要证书孪生”时缺原文或读错版本，答案晚一轮；恢复途径：本件只加四个本机只读文件，不放行任何运行、读真值或连服务器，读错了重读即可 [N01]。
Action: read-only

写于 2026-12-13 23:06，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：做 CL1124 乙节的读取线会话 [C01]。本件是 CL1124 的补充，只加访问范围，CL1124 其余各节不动 [C01]。

## 0 起因与我的决定

- 读取线问：附录 W 讲装批与双算范围的那一条把范围引到 MTR 设计页第 10 节和修订 03 的 5A 节，这两份不在 CL1124 的访问块里，能不能只读 [C02][N01]。这个问题由主聊天转来，转述不是负责人的话 [N01]。
- **可以读，现在就读** [N01]。CL1124 的访问块是我写的约束，不是负责人的裁定；漏掉这两份是我的疏漏：我在乙节第 2 问里自己写了“我读不出”，却没有把附录所引的原文放进访问块 [C03][N01]。
- 这两份是已签字的登记文本，附录 W 自己按摘要绑着它们；读它们不涉及数据、真值、服务器 [C04][C05][C06][C07][N01]。所以不需要负责人另行裁定；负责人如另有话，以他的话为准 [N01]。

## 1 加进访问范围的四个文件（本机，只读）

| 文件 | 用途 |
|---|---|
| MTR 设计页 r10（文件名带 _r7）[C04] | 第 10 节装批条款，含 10.1 到 10.4 [C08][C09] |
| Wayformer 修订 03 r10 [C05] | 5A 节，双算覆盖哪些读数 [C10] |
| MTR 设计页的签字记录 [C06] | 只用来确认上面那份是签字的字节 |
| 修订 03 的签字记录 [C07] | 同上 |

这两个文件夹里的其他文件（各轮草稿、复审、把关记录）不在范围内，不要打开 [N01]。两份文本都有多个版本并存，读之前先重算摘要，与上表所绑的相同才读；不同就停下报告 [C04][C05][N01]。

## 2 对答案的要求（性质，不是结论）

我不预设答案 [N01]。交付里要有 [N01]：

1. 读了哪几个文件、各自的摘要 [N01]。
2. 结论引的每一句原文都给文件与行号 [N01]。
3. 结论三选一并说明依据：顺序对照在双算范围内；不在；原文没有写到 [N01]。第三种不要替原文补意思，照实写“没有写到”，由我决定是否提请负责人裁定 [N01]。
4. 附录 W 那一条里有一句说噪声与非自车的单独账本不在双算之内 [C02]。顺序对照算不算这一类，同样只按原文回答 [N01]。

必须失败的情形：结论没有行号；或引的是草稿版本而不是上表的字节 [N01]。

## 3 更正 CL1130 的一处写法

- CL1130 第 2 节把 CL1118 乙节的目标会话写成了一个会话名 [C11]。那个名字没有文件来源，是我写错的 [N01]。
- 正确的认法在 CL1118 里：交付过 NDPNet 确定性探查报告的那个会话 [C12][C13]。主聊天说它是在 243 上跑 NDPNet 08 主账本的 Codex 会话；这一点我没有文件可核，未核实 [N01]。
- CL1130 其余内容不变 [N01]。

## 4 转发状态（主聊天所述，我无从核实）

CL1121 已发给 AutoBot 多对象 WOMD 执行会话；CL1124 与 CL1123 的甲节已发给 MTR WOMD（241）会话；CL1129 已发给 MTR nuPlan 执行会话 [N01]。CL1118 乙节是否已发，主聊天没有说 [N01]。

## 5 读了什么，没读什么

- 读了：附录 W 讲导入条款的那几条；两份签字记录全文；两份登记文本的摘要与章节标题；CL1124 的访问块与乙节；CL1118 的收件说明；NDPNet 确定性探查报告的开头 [N01]。
- 没读：MTR 设计页第 10 节与修订 03 的 5A 节的正文 [N01]。这正是派给读取线回答的问题；它的答案回来后我对照原文逐行核 [N01]。

```access
READ | pc | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md
READ | pc | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md
READ | pc | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md
READ | pc | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md
READ | pc | T5\cl1131_supp_cl1124_read_two_registered_texts
```

```claims
C01 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "Noise and non-ego separate ledgers remain outside dual scoring"
C03 | line | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | 66 | contains "顺序对照要不要像主账本那样另算一本单动作的证书账本"
C04 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C05 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C06 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C07 | sha | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md | f2dd26e597e79203137666ad1dbd42e22b918b61ef6ba938b73c63de90e7b39d
C08 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 275 | contains "## 10 MTR 评估装批条款"
C09 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 300 | contains "### 10.4 Outside these clauses"
C10 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 55 | contains "## 5A. Exact comparison under both packings (development)"
C11 | line | T5\cl1130_six_blocks_push_sheet_to_1214\PUSH_SHEET_CL1130_SIX_BLOCKS_TO_1214.md | 91 | contains "CL1118 的 NDPNet 一节"
C12 | line | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | 10 | contains "REPORT_CL1073_NDP_DETERMINISM.md"
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
N01 | nocode | 统筹的决定、要求、更正、转述与未核说明
```
