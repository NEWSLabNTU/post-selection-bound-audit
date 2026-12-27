# 补充 01（CL1124 甲节与 CL1132 甲节）：顺序对照的两本账在哪台机器算，开算前先在那台机器上做逐位核对

Tier 1 - 判错的代价：顺序对照的账本与它要比的正式账本或主证书账本不在同一台机器上算，而两台的数值有差，读数里就混进机器差；恢复途径：本件的运行不读标签，核对不过就不在那台机器上算，已算的可重算 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 23:20，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：做 CL1124 甲节与 CL1132 甲节的会话（MTR WOMD 执行）[C01][C02]。本件是这两节的补充，只加起跑条件与交付项，其余不动 [N01]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行 [N01]。本件不含读真值、打分、往 241 传输、停别人进程的授权 [N01]。

## 0 统筹的疏漏

- 负责人 12-13 21:20 说过：要分担到别的机器，先测过数值没有差异才行 [C04]。
- 三颗的正式账本不在同一台机器上：06 在 241，07 与 08 在 139；主证书账本 08 的两部分别在 139 与 133 [C05]。我在 CL1124 和 CL1132 里把顺序对照的两本账派到 133、139，却没有写它们与所比账本之间的跨机条件 [C01][C02]。这是我漏的，由主聊天指出 [N01]。
- 你这条线已经有现成的做法：每台机器、每颗种子，先拿零幅的 32 个参照窗与该颗正式账本逐位比，全部相同才起段 [C06][C07]。它已在 133 上对 07 通过 [C08]，对 06 也有通过的记录 [C09]。本件把这个做法写成顺序对照两本账的起跑条件 [N01]。
- 这个核对覆盖的是 MTR 的前向；Wayformer nuPlan 的跨机比对（CL1116）是另一个模型的事，互不替代 [N01]。

## 1 加的性质

| 性质 | 保护什么 | 必须失败的情形 [C10] |
|---|---|---|
| H-1 正式顺序账本：某颗在某台机器开算之前，这台机器上该颗的零幅核对已经通过并有回执。判法照你已有的做法：事先写定规则取的 32 个参照窗，保存的各键与该颗正式账本逐位相同，两个负控都按要求判出不同 [C07][C11]。CL1123 的 Z-1 整本在这台机器对该颗通过，也算 [C12] | 顺序对照的增益是相对该颗正式账本的原生动作算的 [N01] | 有一个动作的一位不同 [N01]；负控没有被查出 [N01] |
| H-2 证书孪生：某颗在某台机器开算之前，在这台机器上用单动作方式重算该颗主证书账本里已有的动作（同一规则取的 32 个参照窗，窗内全部动作），保存的各键与主证书分片逐位相同；负控同上 [C11] | 证书孪生与主证书可比 [C02] | 有一个动作的一位不同 [N01]；负控没有被查出 [N01] |
| H-3 核对与随后的整本运行用同一台机器、同一张卡、同一个环境包、同一份检查点与配置 [N01] | 核对说的就是随后那次运行 [N01] | 核对后换了环境包 [N01] |

- 已有的通过记录可以直接用，不必重做，条件是它对的是同一颗、同一台、同一个环境包，并在交付里给出回执 [C08][C09][N01]。
- **不过怎么办：** 这颗的这本账不在这台机器上算；不改判法，不换参照窗，不重跑到通过为止；停下把差异行数、最大差、首选翻转数报我 [N01]。可以改到该颗所比账本当初所在的机器上算，那台同样要过上表的核对 [N01]。
- H-2 的用时我按你 12-13 报的证书速度估：每秒十六个动作上下，32 窗约一万多个动作，十几分钟一颗；整本证书孪生每颗两个半小时上下 [C13][C14]。这是别人共用那张卡时的速度，不是保证 [N01]。

## 2 交付里加的

1. 逐颗一张表：正式顺序账本、证书孪生各在哪台机器哪张卡算；对应 H-1、H-2 核对的回执路径与摘要 [N01]。
2. 只读已有记录，披露主证书账本各段当初在哪台机器算、起段前做没做过同类核对 [C05][N01]。没做过的照实写“没有”，不补做，由我决定怎么处理 [N01]。
3. 验收计划里 H-1 到 H-3 各一行，计划的摘要在第一次运行之前记下 [N01]。

停下来报的情形、工程问题自己处理的范围、检查纪律，都照 CL1132 第 2 节 [C02][C15]。

## 3 读了什么，没读什么

- 读了：负责人原话；你 12-11 在 133 上第一步的交付里参照窗规则与结果那几段；12-12 的起跑条件记录；12-13 的状态报告里三颗两台那张表；读取线输入清单里各账本所在机器的各项 [C04][C05][C06][C08][C09][N01]。
- 没读：零幅核对的程序与原始输出；主证书各段的生产记录 [N01]。所以 H-2 只写性质，判法的细节由你的验收计划给出 [N01]。

```access
READ   | pc  | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers
READ   | pc  | T5\cl1132_gate_reader_answer_and_order_certificate_twin
READ   | pc  | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch
READ   | pc  | T5\cl829_mtr_formal_training_entry
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1132_ordercert\*
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1124_order\*
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C02 | sha | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | f4e4b1ed9ef2bd89ec843ec25834cfe4a2369ca366e84acd9e4aefdcf3359b7b
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | line | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\USER_INSTRUCTION_20261213_2120_TEST_NUMERICS_BEFORE_SHARING.md | 7 | contains "要先测试过数值不会有差异才行"
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1123_answer\M6_MTR_INPUTS_r2.md | 51f80c8395c69ecf45265ece64b395e8c85946b85572bf1ab42c20bc45427243
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP22_23_RECORD_20261212_r2.md | 54 | contains "零幅 32 窗与该种子的正式账本逐位比"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\STEP0_SUPP07_20261211.md | 47 | contains "两个负控"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 31 | contains "32 窗、11,603 个动作全部逐位相同"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\REPORT_CL1037_MTR_WOMD_STATUS_20261213_r2.md | 23 | contains "32 窗、11,603 个动作逐位相同，差异行 0"
C10 | plan | CL1133.H-1:H-3
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 26 | contains "照事先写定的规则"
C12 | sha | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | adcd14c2fea31f726d7403788d1ac932c4407e510456b43f82394c43b341c04d
C13 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 20 | contains "每秒 16.27 个"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 49 | contains "an order ledger would need 148468 forwards per seed"
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的疏漏说明、决定、要求、估计、范围与阅读说明
```
