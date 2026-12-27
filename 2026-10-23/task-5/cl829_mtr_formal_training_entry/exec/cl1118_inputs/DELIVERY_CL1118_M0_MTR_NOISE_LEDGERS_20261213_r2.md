# CL1118 丙节 M-0：MTR WOMD 噪声账本齐备表——正幅全部在算或已排，最晚 12-14 17:36 算完；登记要的两个零幅全量臂没有排

Tier 1 - 若写错，这一格的最早读数会排错，或读真值后才发现重测读法的前提缺账本；恢复途径：本件只读，可重交，缺的臂不读标签、可补算 [N01]。
Action: none

写于 2026-12-13 21:59，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：派发 CL1118 丙节 [C01]。现状取自 12-13 21:54 各读一次 133 [C02] 与 139 [C03]。本件时刻都换算成 PC 的钟，结束时刻都是外推 [N01]。
本件取代同目录不带 r2 的一稿：提交门因第 48、49 行两个完整摘要没有绑定而拒绝，回执保留。改动是这两行改写成前 8 位，加上附件那一行和本行；内容与数没有变 [N01]。

## 0 先看这三条

1. **正幅齐得了。** 登记的正幅噪声（N1、N1b 各四个幅度，N2 两个幅度，三颗）全部在算或已排。预计 07 在 12-14 08:55 至 13:22 齐 [C04]，06 在 10:41 至 14:41 齐 [C05]，08 在 14:31 至 17:36 齐 [C06]。
2. **缺两个零幅全量臂，三颗都没有排：**
   - **闸 V：** N2 零幅重做整份账本，逐动作与正式账本逐位相同 [C07]。已签文本写作 exact zero-amplitude full-ledger replay，是重测读法第 1 步的前提 [C08][C09]。我做过的是每颗 32 窗、11,603 个动作，占 0.37% [C10]。
   - **闸 R：** N1、N1b 零幅的全部批都要前向 [C11]。一行也没有做 [C12]。
   - 已签文本写每颗 36,420,498 次前向 [C13]。我排的十臂是 30,273,252 次，加上 R、V 两臂，和它逐个数相同 [C14][C15]。
   - 我按“零幅”等词查过 cl1017、cl1018、cl1020、cl1023、cl1037、cl1067 几个目录，没有找到把这两闸缩成 32 窗的裁定。写到的是“零幅 32 窗核对照旧”，那是起跑前的检查 [C16][N01]。
3. **噪声要不要和主读数同一次读，已有一份裁定记录，请您核对。** CL1117 写 MTR 附录没有分次读法、要改得请负责人签修订 [C17]。而科研（7） 12-11 的裁定记录 CL1018 写：负责人 19:27 的话就是对附录 W 这次修改的签字 [C18]，噪声改为每颗两次读取，主线一次，噪声一次 [C19]。
   - 当时的问题原文写明要改已签的附录 W、需要签字 [C20]；负责人回复的原文没有出现“两次读取”这几个字，分两次是那份记录写出的执行方式 [C21][N01]。它算不算数由您定，我不判断 [N01]。

## 1 齐备表

每颗 5,858 窗分 8 段。N1 或 N1b 一臂 2,996,460 行，N2 一臂 3,150,786 行 [C22]。0.1 m 的 N1、N1b、N2 在同一批段里一起算；每条曲线的 N1、N1b 也一起算 [N01]。逐臂 36 行的完整表（行数、百分比、位置）在 `M0_NOISE_LEDGER_TABLE_20261213.tsv` [C23]。

| 登记项 | 06 | 07 | 08 |
|---|---|---|---|
| N1、N1b、N2 的 0.1 m | 4/8 段；12-14 03:42–05:07 | 4/8 段；08:05–12:03 | 4/8 段；05:53–08:35 |
| N2 的 0.01 m | 4/8 段；09:45–14:41 | 4/8 段；08:55–13:22 | **齐**，12-13 19:12 |
| N1、N1b 的 0.3 m | 已排；06:00 | 7/8 段，末段在算；12-13 21:55 | 已排；11:58–14:04 |
| N1、N1b 的 1.0 m | 已排；08:41 | 已排；00:36 | 已排；13:14–16:12 |
| N1、N1b 的 3.0 m | 已排；10:41–11:23 | 已排；03:18 | 已排；14:31–17:36 |
| N2 零幅全账本（闸 V） | **不在计划内**；32 窗过 | **不在计划内**；32 窗过 | **不在计划内**；32 窗过 |
| N1、N1b 零幅全部批（闸 R） | **不在计划内** | **不在计划内** | **不在计划内** |

- 表里各数出自同一份输出 [C24]。没写日期的都是 12-14。范围宽是因为 139 的速度还没有在这些程序上测过 [N01]。
- 已算完的 35 段都过了段核对，NAS 上都有回执相同的副本 [C25]。4/8 都是 133 的后四段（窗口 3000 起）；前四段归 139，等 08 证书让出卡 [C03]。
- **方案 C 和候选数对齐版不另要账本：** 前者用三颗的 N2 账本和正式账本，后者取 N1、N1b 已有行里的前若干次 [C26][C27][N01]。
- **共用表 80 行：** 08 的 N2 0.01 m 八行；其余 72 行是曲线，07、06、08 各 24 行，每颗每个幅度八行 [C28]。已领 16 行，算完 15 行 [C29]。0.1 m 与 06、07 的 0.01 m 不在共用表里 [C28]。

**位置**（SS 为种子号）：

- NAS（133 可写）：`/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/` 下的 `sSS_noise_reg_20261212/{reg_0p1m,reg_n2_0p01m}` 和 `sSS_noise_curves_20261212/{amp1_0p3m,amp2_1p0m,amp3_3p0m}`。133 算的曲线段和 08 的 0.01 m 段只有 NAS 这一份 [C02][N01]。
- 139 将写：`/mnt/wd/thsxw/thsxw_mtr_womdSS_139_curves_20261212/`，由 133 拉到上面的 NAS 目录 [N01]。
- 目录名带 `void_float32`、以及 NAS 的 `s07_noise_0p1m_20261212` 是作废的旧算法结果，不要收 [N01]。

## 2 证书三套

| 种子 | 状态 | 位置 | LEDGER.jsonl 的 SHA-256 前 8 位 |
|---|---|---|---|
| 06 | 齐，读回 5858 窗、3,150,786 动作通过 [C30] | 241 `/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate` | 3a993c2f [C31] |
| 07 | 齐，读回同数通过 [C32] | 139 `/var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate` | 73c0518d [C33] |
| 08 | 在算，两部合计 93.4% [C34] | A 部在 139 `/var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A`；B 部 2,213 窗在 133，NAS 有副本 [C35][C36] | 合并后才有 |

06、07 两套各文件的完整摘要在 `M0_CERTIFICATE_DIGESTS_20261213.tsv` [C49]。

08 的 A 部预计 12-14 01:30 至 01:39 算完 [C37][C38]，之后服务器上的脚本自动合并、读回，不用卡 [N01]。

## 3 读真值前的其他核对（补充说明 01 第 1 项）

| 项 | 我这条线的现状 |
|---|---|
| P 零幅输入、T 非零幅输入 | 全量过，39,416,958 行 0 不同 [C39] |
| U 随机向量独立重算 | 随 T 一起核了：参照按条文另算随机向量，再逐位比 [C40] |
| K 键的往返（条文 [C41]） | 没有单独做过 [N01] |
| 预测封存（条文 [C42]） | 每段有逐文件摘要清单；汇总的封存记录还没写，等全部算完 [N01] |
| 打分代码的伪真值核对 | 不在我这条线 [N01] |

另外，登记的**顺序对照** [C43] 没有账本：正式账本每颗 3,150,786 个动作，正好等于原生、删除、替换三类之和，不含顺序对照的动作 [C44][C45]。细节在 M-5 里交 [N01]。

## 4 要您定的一件事

**V、R 两臂三颗要不要补，补的话请发一份派发。** 我现在没有动，因为本件只读 [N01]。

- **我的建议：** 排在共用表 80 行之后，接着用 133、139 两张卡；程序我先在 PC 上写好并演练，不耽误现有队列 [N01]。
- **工时（外推）：** 在 133 上每颗 V 约 1.64 小时、R 约 1.32 小时，三颗共 8.9 小时；两卡分摊 4.3 至 5.3 小时 [C46]。接在 80 行后面，12-14 18:48 到 22:54 之间算完 [C47][C48]。
- **K 键的往返** 不用卡，可以一起补 [N01]。
- **如果不补：** 重测读法第 1 步的前提缺 V，条文写的是停止判读 [C09]。

没有读标签，没有打分，没有往 241 传输，没有改服务器上的任何文件，两台的队列照常在跑 [N01]。

```claims
C01 | sha | T5\cl1118_dispatch_womd_label_free_inputs_three_lines\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md | b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh133_01_m0.txt | 318dcd4ca4a718243377d47b467fc36172d68d446acdacc3e9070169c676977e
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh139_01_m0.txt | 974e8e9b779647fe7c8cd1d5bb64cfb13e9a9da03a1365514ee2220700c2374d
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 20 | contains "SEED 07 every planned noise item ends 12-14 08:55 to 12-14 13:22"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 18 | contains "SEED 06 every planned noise item ends 12-14 10:41 to 12-14 14:41"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 22 | contains "SEED 08 every planned noise item ends 12-14 14:31 to 12-14 17:36"
C07 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致"
C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 246 | contains "Require exact zero-amplitude full-ledger replay"
C09 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "N2 零幅全账本逐动作逐位一致（闸 V"
C10 | output | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_NOISE_LEDGER_TABLE_20261213.tsv | regex ^0[678]\sN2 zero, whole ledger \(gate V\)\s0\syes\snot in the plan\s0\s0\s0\s11603\s3150786\s0\.37\s | exactly 3
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_NOISE_LEDGER_TABLE_20261213.tsv | regex ^0[678]\sN1/N1b zero, all batches \(gate R\)\s0\syes\snot in the plan\s0\s0\s0\s0\s2996460\s0\.0\s | exactly 3
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 228 | contains "36,420,498 per seed for WOMD"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 2 | contains "ARMS 8 N1-type + 2 N2 = 30273252; plus R (one N1-type) and V (one N2) = 36420498"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 3 | contains "SIGNED workload per seed for WOMD 36420498, equal to 12 arms: True"
C16 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1017_35_MTR_WOMD_NOISE_ARITH_AND_ORDER.md | 32 | contains "零幅 32 窗核对照旧"
C17 | line | T5\cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md | 68 | contains "MTR 的附录没有这个分法"
C18 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 19 | contains "这句话就是这次修改的签字"
C19 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 37 | contains "噪声部分照第 2 节改为每颗两次读取：主线一次，噪声一次"
C20 | line | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3 | contains "其中 MTR 那份要改已签的附录 W，需要你签字"
C21 | line | T5\cl1018_womd_noise_after_main_reads\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md | 27 | contains "读取（审查方据第 1、2 条写出的执行方式）"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 1 | contains "ROWS one N1 or N1b arm 2996460, one N2 arm 3150786"
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_NOISE_LEDGER_TABLE_20261213.tsv | 31093274dbc9de48d9ac5e86dc78661f6be7f0963edff1641e6de548d645c9b1
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | bc4d54b2b8a73a100dde2e07ff433d1377a95efe6a537689cb90047be65f3b51
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 5 | contains "SEGMENTS verified 35, of these with an equal receipt on the NAS 35"
C26 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 212 | contains "在 L_w ≥ 32 的窗口上，N1 每个槽位取抽次 0–31，N1b 取前 448 次"
C27 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 234 | contains "At K=31 the N1 prefix is 32 draws per slot and N1b prefix 992"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 28 | contains "TABLE80 08 reg_n2_0p01m 8; 07 amp1_0p3m 8; 07 amp2_1p0m 8; 07 amp3_3p0m 8; 06 amp1_0p3m 8; 06 amp2_1p0m 8; 06 amp3_3p0m 8; 08 amp1_0p3m 8; 08 amp2_1p0m 8; 08 amp3_3p0m 8"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 8 | contains "CLAIMED 16 of 80, computed 15"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 10 | contains "READBACK_PASS certificate 5858 3150786"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_join_verify.txt | 17 | contains "3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2  /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/LEDGER.jsonl"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_10_waiter_stdout.txt | 12 | contains "READBACK_PASS certificate 5858 3150786"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh139_01_m0.txt | 62 | contains "SHA LEDGER.jsonl 73c0518d361d7095cdf9c6291888ef680fc2e0b64e73c98f47c552a537118a0f lines 5858"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 9 | contains "CERT part B windows 2213 actions 1118911; part A window 3275 actions 1822372 of 2031875; both 93.4 %"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh133_01_m0.txt | 193 | contains "/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B shards 2213"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\ssh133_01_m0.txt | 215 | contains "B_DONE_AND_COPIED 2026-12-13T00:16:48+08:00"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 10 | contains "CERT rate since 10:02 16.16 actions/s, part A ends 12-14 01:30 (PC clock)"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 11 | contains "CERT rate since 19:42 15.54 actions/s, part A ends 12-14 01:39 (PC clock)"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 131 | contains "T_FULL PASS windows 5858 rows 39416958 rows_differing 0"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\t_full.py | 9 | contains "compares every field of every row bit"
C41 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 18 | contains "K 键的往返（不用模型）"
C42 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 22 | contains "对全部正幅预测的存储逐文件取 SHA 并写进冻结记录"
C43 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 265 | contains "WOMD order comparison"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | 2 | contains "READBACK_PASS formal 5858 3150786"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_54_tfull.txt | 130 | contains "T_ROWS n2 0.0 expected 3150786 checked 3150786"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 24 | contains "COST on 133 per seed: V 1.64 h, R 1.32 h; three seeds 8.9 h on this card; on both cards 4.3 to 5.3 h"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 25 | contains "APPENDED 139 fast: R and V of three seeds on both cards 4.3 h, end 12-14 18:48 to 12-14 18:53"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M0_NUMBERS_01.txt | 27 | contains "APPENDED 139 slow: R and V of three seeds on both cards 5.3 h, end 12-14 22:49 to 12-14 22:54"
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\M0_CERTIFICATE_DIGESTS_20261213.tsv | 4cc26e17f05e278cd84d3be5fb837e4b959b975bcdaad06d65dd8ec2a292c4c7
N01 | nocode | 执行方对风险、恢复途径、外推、安排与建议的说明；没有做的事的说明；读取的范围
```
