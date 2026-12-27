# 提案 CL1197 v0.1：NDPNet 在 WOMD 上的零幅判据（未生效；先给 Codex 审，再请负责人签）

Tier 2 - 判错的代价：改松了会放过程序错误，噪声读数就不可信；改得不对又要再改一次登记。恢复途径：零幅各臂都留着行，判据可以重判，没有读标签 [N01]。
Action: none

写于 2026-12-14 16:35，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：Codex 审查会话。**这是提案，不是裁定；负责人签字以前，登记原文照旧有效** [N01]。

服务的论文内容：NDPNet 在 WOMD 上的噪声对照，登记补充说明 04 第 9、10 项 [C01]。

## 1 为什么要改

登记要求：零幅 N2 全账本每个动作与正式账本逐位一致（闸 V），不满足就停止判读 [C02][C03]。闸 R 要求零幅 N1 每行与正式账本 S0 最多差 1e-3 m、首选相同，首选不同即失败 [C04]。

**NDPNet 做不到逐位一致，原因在模型的前向，不在我们的程序：**

| 量过什么 | 结果 |
|---|---|
| 同一张卡跑两遍，三颗各 5,858 窗，118 和 243 两台 | 没有一行逐位相同；首选全同；没有一窗超过 1e-4 m [C05] |
| 两台机器互比，四种配对 | 同上；最大差 5.49e-5 m，分数最大差 1.1e-5 [C06] |
| 零幅 N2 对同一进程的主账本，06 的 95 窗，56,287 行 | 没有一行逐位相同；首选全同；最大差 1.91e-5 m [C07] |
| 开严格确定性设置，同一窗的 899 行在两个进程里 | 全部逐位相同；慢 2.61 到 3.45 倍 [C08][C09] |

**首选也会自己翻。** 08 有一窗前两名分数完全相等，07 有一窗只差 6.0e-8 [C10][C11]。按 S0 行估，一颗的零幅 N2 约有 14 行会翻 [C12]。前两名分数差不到 1e-4 的窗共 255 个，占 17,574 窗的 1.5%，两条轨迹平均相隔的中位数是 1.8 cm，最大 43 cm [C13]。

## 2 提议的条文

适用：NDPNet，WOMD，噪声对照第 9、10 项，三颗种子 [N01]。别的模型、nuPlan 一律不变 [N01]。

**闸 V 改为三条同时满足，按种子判** [N01]：

- **V-1 全账本的距离。** 每个零幅 N2 动作与正式账本同键的动作，6 个模态前 30 帧 x、y 的最大绝对差不超过 1e-3 m。有一行超过就不过。超过 1e-4 m 的须查明原因并写进报告。两个数和等号的归属都照登记给闸 R 的写法 [C04][C14]。
- **V-2 首选。** 首选与正式账本相同。例外只有一种，叫近并列翻转：正式账本里这一行前两名的分数差不超过 1e-4，而且换过去的正是原来的第二名。近并列翻转不算不过；其余首选不同都算不过 [N01]。
- **V-3 逐位。** 每颗按固定规则挑 10 窗，写正式账本的程序和写零幅 N2 的程序，在同一台机器、同样的严格确定性设置下各跑一遍，每个动作的坐标、分数、首选逐位相同。有一行不同就不过 [N01]。挑窗：5,858 窗按窗口号字节序排好，取序号 0、586、1172……；碰到 300 个邻居上限的不足 2 窗时，从最后一个往后补到 2 窗 [N01]。

**闸 R 只改首选这一处：** 用 V-2 的同一条例外；1e-3 m 不动 [N01]。

**重测读法第 1 步** 里“逐动作逐位一致”，对 NDPNet 读作“闸 V 三条都过”；其余不变，不满足仍停止判读 [C03][N01]。

**另加两条只作描述的** [N01]：

- 不论判据怎样，都照登记原文的字面报一遍：逐位相同的行数、首选不同的行数、其中近并列翻转的行数。
- 读标签时把零幅 N2 也打分，报 R(0)，即原账本的最优替换在零幅账本里保留多少。它直接说明抖动和翻转对保留比的影响有多大，不进任何判读分支。

**披露句草稿：** "NDPNet inference was not bitwise repeatable under the evaluation settings. For this model the zero-amplitude checks used a 1e-3 m tolerance on the full ledger, together with a bitwise comparison under deterministic settings on ten windows per seed."

## 3 为什么这样够

- 闸 V 防的是：噪声程序在零幅时和正式程序算的不是同一件事。V-3 去掉随机性以后，逐位地查这一点；V-1 把每一行都查到，只是精度到 1e-3 m [N01]。
- 行错位、对象错、位移错，另有 P、T、U、K 逐字节地查，不靠闸 V [C15]。
- 1e-3 m 不是新数，是登记给闸 R 的容差 [C04]。
- 近并列的线取 1e-4，依据是：首选要翻，前两名的差必须不大于两个分数变动之和。动作行里见过的单个分数最大变动是 1.5e-5，两倍是 2.9e-5 [C16]。全账本的行数是量过的约 56 倍，留了约 3 倍的余量 [N01]。**这个余量是判断，不是推出来的** [N01]。
- 它不会顺带放过 MTR 那类问题：那边批大小能把差 3.0e-4 的前两名换掉 [C17]。本提案不适用于 MTR，也不改 CL1189 的记数规则 [N01]。

**没有选的一条路：全部改用严格设置重跑。** 它能保住“逐位一致”原文，但主账本、零幅 N2 和两个正幅 N2 都要重跑，按 118 的实测速度估，三颗要 799 到 1,056 卡时，两张卡 17 到 22 天 [C18]。赶不上 12-29；而且主读数的账本也得跟着换 [N01]。

## 4 写下这份提案时已经看过什么

- 上表的全部读数；243 上 06 零幅 N1 的第一片；以及 12-13 在一窗上没过字面逐位核对的那一段 [N01]。
- **没有看过：** 任何一颗零幅 N2 的全账本对比；07、08 零幅 N1 的全窗结果；NDPNet 的任何正幅行；用标签算出来的任何 NDPNet 噪声读数 [N01]。

## 5 请 Codex 答四个问题

请先读第 6 节列的登记原文，再答。每条写明：同意，或者要改哪一句、为什么、改成什么。提出修改时，请说明不改会让哪个结论出错；只是措辞更周全的，标成“可选” [N01]。

1. 有没有哪一类程序错误，登记原文查得出，V-1 到 V-3 加上 P、T、U、K 却查不出？
2. 近并列的线：固定 1e-4，还是用“同一颗里未翻转行的分数最大变动的两倍”？哪一种更站得住？
3. 把同一条例外用到闸 R，合不合适？还是应当让 R 照字面记不过，另写偏离说明？
4. 登记 v1.0、补充 01、03、04 里，还有没有别的句子会和第 2 节打架？

我自己的判断已经先写好存档，等你答完再对照 [N01]。

## 6 登记原文和证据

| 文件 | 看哪里 |
|---|---|
| `T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` | 第 34、96 行 [C20] |
| `T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` | 第 1 节 [C21] |
| `T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` | 第 33 行 [C22] |
| `T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` | 第 207、211、280、527、528 行 [C23] |
| `T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt` | 我的重算 [C24] |

```claims
C01 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 207 | contains "第 9 项（等搜索次数的小扰动对照）与第 10 项（重测稳定性）"
C02 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "每个动作与正式账本同键的动作逐位一致"
C03 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "前提不满足或必需的 R 点值缺失即停止判读"
C04 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "的最大绝对差 ≤ 1e-3 m，Top-1 相同"
C05 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^PAIR .* bitwise_equal 0 top_differs_windows 0 .* over_1e4_windows 0  | exactly 18
C06 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^PAIR 20261008 118p2 243p2 .* max_abs_xy_m 5\.486e-05 max_abs_score 1\.094e-05  | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^B V rows 56287 bitwise_equal 0 first_choice_differs 0 .* max_xy_m 1\.91e-05$ | exactly 1
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | 9 | contains "0/899 rows differ in each field and the SQLite digests coincide"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | 10 | contains "strict/default ratio of 2.61–3.45"
C10 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^GAP 20261008 smallest two \['0\.00e\+00', | exactly 1
C11 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^GAP 20261007 smallest two \['5\.96e-08', | exactly 1
C12 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^FLIP_ESTIMATE .* in 3150786 rows about 14  | exactly 1
C13 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^NEAR_TIES .* 255 of 17574 .* median 0\.018 p90 0\.096 max 0\.432 m$ | exactly 1
C14 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 528 | contains "恰为 0.0001 m 不触发查明"
C15 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 16 | contains "T 非零幅的改动恰好是该改的"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_fetch_01 | regex ^a_smoke exit 0 windows 2 V .*max_abs_score.: 1\.4662742614746094e-05\} R  | exactly 2
C17 | line | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 64 | contains "前两名概率差 3.0e-4 时"
C18 | output | T5\cl1197_proposal_ndpnet_zero_arm_criterion\CALC_CL1197.txt | regex ^THREE SEEDS strict card hours 799 to 1056 . on two cards, days 16\.6 to 22\.0$ | exactly 1
C20 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C21 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C22 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C23 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 V 仍是逐位一致，范围是账本里存的 N2 动作字段"
C24 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^RESULT PASS rows that differ from the delivered table 0$ | exactly 1
N01 | nocode | 我的提议、理由、估计和阅读记录；如实列出
```
