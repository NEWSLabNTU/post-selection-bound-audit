# 把关 CL1122：MTR WOMD 噪声账本齐备表接受；零幅两臂（闸 V、闸 R）是登记要的，补；更正我在 CL1117 里的一处错：噪声不是主读数的前置

Tier 1 - 判错的代价：把噪声排成主读数的前置而白等，或漏掉登记的零幅臂，到读了真值才发现重测读法的前提缺账本；恢复途径：本件不放行任何读取，零幅臂不读标签、可补算 [N01]。
Action: none

写于 2026-12-13 22:02，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md` 的会话（MTR WOMD 执行），并抄负责人与主聊天 [C01]。

## 0 统筹的错

我在 CL1117 里写“MTR 的附录没有这个分法”，并据此写“MTR 每颗的噪声账本要在该颗读取之前齐”“133、139 的噪声队列在 MTR WOMD 的路上” [C02][C03]。这是错的。当时我没有读科研（7）12-11 的裁定记录 CL1018；执行方在这次交付里指了出来 [C01][C04]。

CL1018 里有什么 [N01]：
- 负责人 12-11 19:27 的原话：噪声不拖主线读数，噪声和三条大幅度曲线都照做，调整的是先后 [C05]。
- 这句话回答的问题原文写明：MTR 那份要改已签的附录 W，需要签字 [C06]。
- 科研（7）据此记：这句话就是这次修改的签字；MTR 噪声部分改为每颗两次读取，主线一次，噪声一次 [C07][C08]。
- “分成两次读取”这几个字是科研（7）写的执行方式，不是负责人的原话，记录自己标明了 [C09]。

所以 [N01]：
- **“噪声不拖主线读数”是负责人的话，已经定了。** CL1117 第 3 节“照原文走”“要让主读数先走得再签一份修订”“现在没有要负责人定的”之前的推理作废；CL1117 其余部分（读取线两份交付的接受范围、没做的清单、DenseTNT 与 NDPNet 的日期）不变 [C02]。
- 中转据我那句错话推出“闸 V、闸 R 是 MTR 主读数的前置”。不是：它们是噪声读数的前置 [C10]。
- 这个错没有造成损失：没有据它停过或让过任何队列 [N01]。

## 1 交付的把关

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C01] | 与中转转来的相同 [N01] |
| 回执 | 回执文件 [C11] | PASS，回执里的摘要等于交付 [N01] |
| 每颗前向总数 | 已签文本 36,420,498 [C12]；执行方算式 [C13] | 我手算：8 个 N1 类臂加 2 个 N2 臂为 30,273,252，再加零幅两臂为 36,420,498，相同 [N01] |
| 正幅全部在算或已排 | 执行方的数 [C14][C15][C16] | 按报告接受；133、139 的原始读数我没有打开 [N01] |
| 零幅两臂没有排 | 交付第 12 到 16 行 [C01] | 按报告接受 [N01] |
| 证书三套 | 交付第 2 节 [C01] | 06、07 齐，08 在算；按报告接受 [N01] |

交付里所有结束时刻都是执行方的外推 [N01]。

## 2 闸 V、闸 R 是不是登记要的

是，两处登记都写了 [N01]：
- 闸 R：N1、N1b 在零幅下做全部抽取的前向，每一行与正式账本比，轨迹最大绝对差不超过 1e-3 m，Top-1 相同；超过 1e-4 m 要查明原因 [C17]。
- 闸 V：N2 零幅按正式账本的分批重做完整账本，每个动作逐位一致 [C18]。
- 登记自己算过代价：零幅核对每颗约两次账本量级的前向，并且写明不取抽样的做法 [C19]。
- 它们的用处：重测读法第 1 步的前提；前提不满足即停止判读 [C10]。MTR 已签文本同样要求零幅全账本重做 [C20]。

32 窗的零幅核对是起跑前的检查，占 0.37%，不能代替 [C01]。**决定：三颗都补，不带去问负责人**，这是照登记做，不是新增实验 [N01]。

## 3 排程

- 排在共用表 80 行之后，接着用 133、139 两张卡。执行方外推：两卡分摊 4.3 到 5.3 小时，12-14 18:48 到 22:54 之间算完 [C21][C22][C23]。
- 不插到正幅段之间：噪声读数排在主读数之后，零幅臂早几个小时换不来任何读数提前 [C05][N01]。
- K 键的往返登记了、还没单独做，不用卡，一起补 [C24]。
- 派发见 CL1123 [N01]。

## 4 MTR WOMD 最早读数

- **日期不变：12-18 到 12-20** [C02]。卡住它的是读取程序的真实输入阶段和放行件，不是噪声 [N01]。
- 噪声全部（含零幅两臂）按外推在 12-14 夜里齐，比读取程序早几天 [C16][C23]。
- 所以到读取那天有两种读法都走得通 [N01]：
  1. 噪声各闸都过了：照已签附录原文每颗一次读完 [C25]。少开一次真值访问，我倾向这个。
  2. 某个噪声闸没过：主读数先读，噪声查清后另读，依据是 CL1018 [C08]。
- 用哪一种写进读取放行件，由负责人在放行件上签；现在不用他定 [N01]。
- 读取线现在的 MTR 适配件是照“一次读完”核的 [C02]。它能不能在没有噪声产物时单读主读数，我不知道，CL1123 里问读取线 [N01]。

## 5 133、139 之后给谁

80 行加零幅两臂算完之前，这两张卡不给别的任务。之后可用于 Wayformer nuPlan 留出前向的跨机比对，那一条另发 [N01]。

## 6 没处理的

- 登记的 WOMD 顺序对照没有账本，执行方说细节在 M-5 里交；到时再把关 [C26][C01]。
- 预测封存的汇总记录要等全部算完 [C01]。
- 打分代码的伪真值核对不在这条线，归读取线，我记入欠账 [N01]。

## 7 读了什么，没读什么

- 全文读：交付；数表 `M0_NUMBERS_01.txt` 28 行；CL1018 全文；负责人 19:27 指令快照全文；噪声登记补充说明 01 第 15 到 24 行；WOMD 补充说明 04 第 276 到 282 行；MTR 已签文本第 226 到 228 行、第 246 行、第 265 行 [C13][C04][C05][C17][C10][C20][C26]。
- 没读：133 与 139 的两份原始读数；齐备表与证书摘要表两份 TSV；执行方的制表脚本；交付引用的 CL1017-35 补充件；241 与 139 上的读回记录 [N01]。这些支撑的是“在算、已排、几段”的现状数，我按报告接受；零幅臂要不要补的判断不依赖它们，依赖的登记原文我都读了 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.md | 606a2b364d8187cff85e3834f7b7d8f88a23d6d2a2304ded10f0753da5756c71
C02 | sha | T5\cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md | 5c800ca99e00c690515fde77da2ff9c80b779e3780c073adbcfc4402c158b030
C03 | line | T5\cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md | 68 | contains "MTR 的附录没有这个分法"
C04 | sha | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4
C05 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数，但是不代表噪声不做了，也不代表三条大幅度曲线不做了"
C06 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3 | contains "其中 MTR 那份要改已签的附录 W，需要你签字"
C07 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 19 | contains "这句话就是这次修改的签字"
C08 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 37 | contains "噪声部分照第 2 节改为每颗两次读取：主线一次，噪声一次"
C09 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 27 | contains "读取（审查方据第 1、2 条写出的执行方式）"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "前提不满足或必需的 R 点值缺失即停止判读"
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\CLAIMS_DELIVERY_CL1118_M0_MTR_NOISE_LEDGERS_20261213_r2.txt | 5dacfeaba8809d3208c21be7a498c4078839713687be53f90a0ab7cb85a65f76
C12 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 228 | contains "36,420,498 per seed for WOMD"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 2 | contains "ARMS 8 N1-type + 2 N2 = 30273252; plus R (one N1-type) and V (one N2) = 36420498"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 18 | contains "SEED 06 every planned noise item ends 12-14 10:41 to 12-14 14:41"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 20 | contains "SEED 07 every planned noise item ends 12-14 08:55 to 12-14 13:22"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 22 | contains "SEED 08 every planned noise item ends 12-14 14:31 to 12-14 17:36"
C17 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "在零幅下做全部抽取的前向，每一行与该种子正式账本的 S0 比较"
C18 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致"
C19 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 24 | contains "零幅核对合计每颗种子约两次账本量级的前向"
C20 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 246 | contains "Require exact zero-amplitude full-ledger replay"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 24 | contains "three seeds 8.9 h on this card; on both cards 4.3 to 5.3 h"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 25 | contains "end 12-14 18:48 to 12-14 18:53"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 27 | contains "end 12-14 22:49 to 12-14 22:54"
C24 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 18 | contains "K 键的往返（不用模型）"
C25 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "one-process-per-seed rule governs the combined authorized WOMD reading"
C26 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "WOMD order comparison"
N01 | nocode | 统筹的核对结果、更正、决定、估计与未读说明
```
