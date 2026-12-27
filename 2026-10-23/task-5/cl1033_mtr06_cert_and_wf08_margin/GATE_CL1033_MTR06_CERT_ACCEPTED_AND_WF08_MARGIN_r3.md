# 把关 CL1033：MTR WOMD 06 证书整份验收已通过，不挡噪声队列；Wayformer WOMD 08 对 12/20 的余量（估算）[C01]

Tier 1 - 判错的代价是把一份没验收的证书当成已验收，或者按错的余量排卡。恢复途径：证书的三段原件都在，可重拼重验；余量在第一段实测速度出来后重算 [N01]。
Action: none

写于 2026-12-12 20:44，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件是统筹的记录，回答主频道 20:18 转来的第 3、第 4 条 [C02][C03]。不要求任何执行方现在做事 [N01]。
本件取代同目录的 r2 稿（已过审查门、已记台账）[N01]。
**统筹的错：** r2 稿第 4 节写"补充 34 乙节的回报我欠一次把关"，写错了。那份回报我 12-12 18:36 已经把关，全文读过，记录在 cl1023 [C50]。欠的只有补充 35 那一份回报 [C51]。本稿只改第 4 节那一条并加声明 C50、C51，结论和数字没有改 [N01]。
更早的无后缀草稿没有过审查门：替代检查因缺下面一行说明而拒绝 [N01]。
SUPERSEDED-OK womd_production_s06.py 验收记录第 2 行写明 241 上实际调用的是这个文件名的 verify_certificate，不是同目录较新的 womd_production_s06_nvme_resume.py [C49]

## 1 MTR WOMD 06 证书：整份验收已通过

- **结论：** 06 证书的整份验收 12-12 14:47:37 已在 241 上通过，5,858 窗、3,150,786 个动作，退出码 0 [C04][C05]。回执文件是拼合目录里的 `READBACK.json` [C06]。
- **出处：** 执行方 14:50 的回报 `SUPP22_23_RECORD_20261212_r2.md` 第 37 行，回执 PASS [C01][C07][C08]。交接件写"整份验收回执还没见到"，是前任没有看到这份回报，不是验收没做 [C09]。
- **Codex 在 133 上看不到它的原因：** 拼合和验收都在 241 上做，133 上没有这份回执（推断，依据是回报第 39 行写结果在 241 的新目录）[C10]。
- **验收程序查了什么（我读了代码）：** 整份账本读回后，窗数不等于 5,858 或动作总数不等于 3,150,786 就拒绝；通过才写 `READBACK.json` 并打印通过行 [C11][C12][C13][C14][C15]。
- **拼合程序查了什么（全文已读）：** 每个分片重算摘要；133 算的窗逐个对它的段记录；每窗的附带记录对登记的窗、输入摘要、动作数、种子、检查点；总数对不上就拒绝 [C16][C17][C18][C19][C20]。
- **拼合账本摘要：** 3a993c2f…，见原始记录 [C21]。
- **用它时要注意（执行方已写明）：** `HEADER.json` 和 `RUN_IDENTITY.json` 只描述 241 算的窗，133 算的窗以 `MERGE.json` 为准 [C22]。带真值的那一步读这份证书之前，读取方要确认自己认 `MERGE.json`；这一条我记到主线读取的把关里 [N01]。
- **只有一份的问题：** 拼合后的整份证书只在 241 上有一份 [C23]。原来的三段没有动：241 的原证书目录仍是 718 个分片，133 算的两段在 NAS 上 [C10][C24]。所以丢了可以重拼，不需要现在另做备份 [N01]。

## 2 它挡不挡噪声队列：不挡

- 133、139 上的共享队列 `share_queue_r1.sh`（全文已读）起跑只看本机的 08 证书段是否算完，读的是 08 目录下的两个日志 [C25][C26][C27]。
- 每颗种子起段前查两样：该种子的 32 窗参照已就位，零幅核对逐位相同 [C28][C29]。06 的 32 窗参照 13:32 已送到两台，各 32 个核对一致（执行方回报第 34 行）[C30]。
- 队列里唯一读"证书读回"的地方是 139 领曲线段之前，读的是 08 的证书，不是 06 的 [C31][C26]。
- 队列的顺序是 06、08、07 的 0.1 m，再 07、06 的 N2 0.01 m，06 排第一 [C32]。
- 所以 06 的证书验收不在噪声队列的任何一道门里 [N01]。噪声预计 12-13 06:59 到 07:46 之间 08 证书让出显卡后自己起跑（执行方估计）[C33]。

## 3 Wayformer WOMD 08 对 12/20 的余量（估算，不是实测）

节点取 12-20 00:00，按交接件"12/20 收主要实验"的记法；负责人原话我没有核到原件 [C34]。输入全部由脚本从执行方的记录里读出，脚本和输出在本目录 [C35][C36]。

- **08 完训：** 约 12-14 21:59，按最近 12 轮的速度外推（执行方估计）[C37]。
- **08 的主账本（第二段，3,150,786 行）：** 241 上还没有实测速度；按执行方表里的两档，每秒 1,000 行要 0.9 小时，每秒 233 行要 3.8 小时 [C38][C39][C40]。完训时卡若空着，主账本在 12-14 22:53 到 12-15 01:47 之间算完，P6 和第一段没有计时，另加 [C41]。
- **到节点的余量：** 118.2 到 121.1 小时，约 5 天 [C42]。
- **判断：** 08 晚训完本身不威胁 12/20。主账本只占 241 GPU1 几个小时；三颗的主账本加上这张卡上排着的 Wayformer nuPlan 后续，按最慢一档算仍有 58.0 到 118.0 小时的空余 [C43]。
- **真正紧的是两处：**
  1. **噪声全放在 241 GPU1 一张卡上、又只有每秒 233 行时放不下：** 缺 12.2 到 72.2 小时 [C44]。每秒 1,000 行时放得下，空余 36.4 到 96.4 小时 [C45]。这个速度要等 06 第一段在 241 上跑出来才知道 [C46]。
  2. **不占卡的几件：** Wayformer WOMD 模块 v0.4 的冻结和签字、读取器就绪、P9 的签字。这几件不随 08 的完训时间变，是我这边欠的 [N01]。
- **我的处置：**
  1. 主线先行：07、08 完训后，它的 P6、第一段、第二段排在前一颗种子剩下的零幅门和噪声段之前。执行方已有让卡的办法（两段之间把后续放行文件挪开）[C47]。这条指令我在 12-13 12:00 之前发给「Wayformer WOMD」会话，早于 07 预计完训的 13:38；发之前要读完接续程序和等待程序 [C37][N01]。
  2. 噪声分不分卡：等第一段的实测速度，用它把本节的算式重算一遍。若三颗的噪声加 nuPlan 后续超过这张卡到节点的卡时，就把噪声挪到别的 5090 上，由零幅门核跨卡是否逐位相同；这一条要先读那道门的代码，现在是打算，不是指令 [N01]。
- **这份估算不包含的：** nuPlan 拟合何时退出是按倒排表的 18 到 38 小时范围算的，不是读运行状态；P6、第一段、输入门、等签字的时间都没有计 [C48][N01]。

## 4 我读了什么，没读什么

- **全文读过：** 执行方回报 `SUPP22_23_RECORD_20261212_r2.md`；拼合程序 `join_s06_cert_r1.py`；验收记录 `ssh241_s06_join_verify.txt`、`ssh241_s06_mainline.txt`；队列脚本 `share_queue_r1.sh`；`womd_production_s06.py` 第 1 到 60 行 [N01]。
- **没有读：** 验收程序调用的读回函数在 WOMD 这边的那份代码，以及它调用的分片读取函数；我只读了 nuPlan 目录里同名函数的一份。所以"读回时每个分片是否对账本摘要"这一点我没有核，分片摘要的核对以拼合程序为据 [N01]。
- **没有读：** MTR WOMD 对补充 35 的回报 [C51]。它交付的登记算法噪声程序被共享队列沿用，队列会自己起跑；这份回报我欠一次把关，排在 12-13 06:59 之前 [C33]。
- 补充 34 乙节的回报和共享队列已在 cl1023 把关，这次只为第 2 节重读了队列脚本 [C50][C25]。
- **没有另开原件：** 执行方回报里拼合程序 8 个自检用例的记录，以回执 PASS 为据 [C08]。
- **没有核：** 241 上被调用的那份验收程序与 PC 上这份是否同一字节；验收记录里没有打印它的摘要 [C49][N01]。
- 服务器上的状态都来自执行方的记录，我没有连接服务器 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | a8cbef7f57621bbd58afd9d04766e7078cad04f58b228bb8edb7437bfee5c466
C02 | line | T5\cl1031_ndp_noise_wait_limit\EXTRACT_USER_MESSAGE_20261212_2018.txt | 20 | contains "请确认 MTR 06 的验收回执，别让它挡住噪声"
C03 | line | T5\cl1031_ndp_noise_wait_limit\EXTRACT_USER_MESSAGE_20261212_2018.txt | 21 | contains "请核一下对 12/20 节点的余量"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 10 | contains "READBACK_PASS certificate 5858 3150786"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 11 | contains "VERIFY_EXIT 0 2026-12-12T14:47:37+08:00"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 15 | contains "production_s06_joined_20261212/certificate/READBACK.json"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | 37 | contains "读回验收通过"
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\CLAIMS_SUPP22_23_RECORD_20261212_r2_2.txt | regex ^RESULT: PASS$ | exactly 1
C09 | line | T5\cl1021_handoff_keyan_8\HANDOFF_CL1021_KEYAN_8.md | 104 | contains "06 证书的整份验收回执还没见到"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | 39 | contains "原证书目录只读取，拼合后仍是 718 个分片"
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692
C12 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | 10 | contains "WINDOWS = 5858"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | 11 | contains "ACTIONS = 3150786"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | 51 | contains "full ledger readback denominator differs"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | 53 | contains "READBACK_PASS {packing} {WINDOWS} {ACTIONS}"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\join_s06_cert_r1.py | aa8946a3d5b21a3d71f5dd4e3310a0063773e6b738a5d5f704c67d4cbedd49c0
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\join_s06_cert_r1.py | 84 | contains "raw = (d / rel).read_bytes(); h = sha(raw)"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\join_s06_cert_r1.py | 88 | contains "differs from its segment line"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\join_s06_cert_r1.py | 94 | contains "side record differs from the registered window"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\s06_join\join_s06_cert_r1.py | 105 | contains "joined totals differ"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 8 | contains "JOIN_OK windows 5858 actions 3150786 ledger 3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_mainline.txt | 34 | contains "describe the windows of host 241 only"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | 40 | contains "拼合后的整份证书目前只在 241 上有一份"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_mainline.txt | 51 | contains "labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210"
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 193c739de0a014ab27e214e2779298684166a2fcdc2a5aa52aca24d6cac79903
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 18 | contains "thsxw_mtr_womd08_139_20261212"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 97 | contains "trig/s08.log"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 74 | contains "REF_READY.json"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 76 | contains "zero "
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | 34 | contains "两台都收到，32 个全部核对一致"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 111 | contains "production/certificate/READBACK.json"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 26 | contains "06:reg_0p1m 08:reg_0p1m 07:reg_0p1m 07:reg_n2_0p01m 06:reg_n2_0p01m"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 58 | contains "12-13 06:59 到 07:46 让出显卡"
C34 | line | T5\cl1021_handoff_keyan_8\HANDOFF_CL1021_KEYAN_8.md | 121 | contains "12/20 收主要实验、12/29 硬截止"
C35 | exec | T5\cl1033_mtr06_cert_and_wf08_margin\margin_s08.py | 7258f4bc449698fa0e20616c5368b5bed2d36990df49869c15d7a2c695df912b
C36 | sha | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | a9e14724573d4ab2337bdc442a5cecbdb183417c05301ee9273843095ef4c9dd
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 2 | contains "seed 08: 41 of 150 checkpoints, last 12-12 20:09, 1646 s per epoch over the last 12, end about 12-14 21:59"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 2 | contains "ROWS ledger 3150786, zero gates 6147246, positive 30273252, total 39571284"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 6 | contains "HOURS at 1000 per second: segment 2 0.9, all 11.0"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 4 | contains "HOURS at 233 per second: segment 2 3.8, all 47.2"
C41 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 6 | contains "12-14 22:53 (1000/s) to 12-15 01:47 (233/s)"
C42 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 7 | contains "118.2 h to 121.1 h (4.9 to 5.0 days)"
C43 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 13 | contains "slack against the card hours: 58.0 (worst) to 118.0 (best) h"
C44 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 14 | contains "slack: -72.2 (worst) to -12.2 (best) h"
C45 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 17 | contains "slack: 36.4 (worst) to 96.4 (best) h"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 60 | contains "Segment 1 will give the forward speed on 241"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 78 | contains "To give up the card between segments, move"
C48 | line | T5\cl1033_mtr06_cert_and_wf08_margin\MARGIN_S08_01.txt | 9 | contains "by the schedule range (not a reading of the run)"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 2 | contains "code/derived/womd_production_s06.py verify_certificate"
C50 | sha | T5\cl1023_gate_mtr_womd_supp34_shared_queue\GATE_CL1023_MTR_WOMD_SUPP34_SHARED_QUEUE_r2.md | 2699c7a745a1a234f473b1555f35efd8ad2331db3331b14a1e0ebf8944ce27f1
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP35_NOISE_REG_RECORD_20261212.md | 6a44d46f957fef25eb02f0ed3fdc309331681e6f4ddd1a43cba45e70aebca898
N01 | nocode | 统筹的把关结论、处置、打算和阅读范围说明
```
