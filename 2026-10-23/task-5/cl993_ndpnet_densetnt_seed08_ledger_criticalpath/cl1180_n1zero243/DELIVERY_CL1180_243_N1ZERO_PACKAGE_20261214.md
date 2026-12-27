# 交付 CL1180：243 的零幅 N1 包备好了，等你批一个脚本；卡上试两窗还没跑；“60 帧”的依据请你改

Tier 1 - 若写错，243 多空几小时，或零幅行白算；恢复：只写新目录，零幅度，不读标签，可重算。

Action: read-only

时间：2026-12-14 13:24。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1180 [C01]；冻结的 WOMD 补充 04 [C02]；243 的记录。

## 1. 请你做的两件事

**一、批准这个脚本。** 卡上两窗一过我就挂上；挂上以后它只等 CL1180 第 4 节的条件，满足了自己起：

- `cl1180_n1zero243\scripts\arm243_n1_01.sh`，摘要 dad1950a0ddbb4d5be1a3a08ed6431355b7ec09c89997341f6efec59f4a7786f [C10]。
- 它自己会拒绝三种情形：程序摘要不对；三颗 S0 小文件不全；卡上两窗没试过 [C11]。所以现在批也安全。

**二、改一处依据：WOMD 的闸 R 登记的是前 30 帧，不是 60 帧。**

- 冻结的补充 04 第 9、10 项第 3 条写明，闸 R 的比较范围“相应为 6 个模态前 30 帧” [C03]。你引的补充 01 那一行写 60 帧，补充 04 在 WOMD 上改了它 [C03][C04]。
- 所以 DenseTNT 在 118 的零幅 N1 只存 30 帧，**帧数上不缺**，这一点不用另行处理 [N02]。它和 133 对不上的那几窗是另一件事，照旧 [N02]。
- 新入口照你的要求做了，31 到 60 帧另存一张表，原来的行一个字节没动 [C20][C21]。每行给两个数：前 30 帧的最大差和 60 帧的最大差。
- 报警照派发，按 60 帧：超过 1e-3 m 或首选变了就当场报你 [N01]。**登记的闸 R 结论，我建议按前 30 帧写，60 帧作附加读数**；请你定 [N01]。选哪个都不用重跑。

## 2. 备好的东西

| 件 | 状态 |
|---|---|
| 新入口 r5：比 r4 多一个选项，加 15 行、改 2 行 | 处理器真前向 190 行、替身 1,244 行，与 r4 逐字节相同 [C20][C21] |
| 调度程序：一张卡，每颗 48 片，进程数自己选 | 替身 30 条全过 [C22] |
| 挂起、让卡、再起、进度四个脚本 | 在 243 上用替身整套走过：该拒的拒，让卡后停，再起后跑完 12 片 [C23][C24][C25] |
| 每片核对、每颗汇总 | 用 06 的真前向 62 行过了一遍：键齐，对正式 S0 的 60 帧最大差 3.3e-5 m，首选都相同 [C26]。七个该不过的例子都报错；换一颗种子、换一份清单都退 2 [C26][C27][C28]。每颗汇总只用替身走过 [N01] |
| 正式账本的 S0 小文件 | 06、07 已抽好；06 与已交的两份比对逐项相同 [C29][C37]。08 正在抽，抽完也这样核 [N01] |
| 卡上试两窗（589 次前向） | **还没跑。** 已挂在 243 上等，Wayformer 子集的起跑程序一退出就自己试 [C31][C36]。没试过，挂起脚本会拒绝 |
| 零幅 N2 的起跑脚本 | 备好，没有挂：`arm243_n2_PREPARED_ONLY.sh` [C12]。闸 V 的判据签了再审 |

## 3. 和派发不同的三处

1. **测进程数不用整片，改用 30 分钟一段。** 先 1 个跑 30 分钟，再加到 2 个、3 个，中间卡不空。多一个进程要快 5% 以上才留。这些都是正式行 [N01]。
2. **每颗切 48 片，不是 12 片。** 让卡最多等手上的片做完，我估计一小时上下 [N01]。
3. **Wayformer 起跑程序只在开工前看一次。** 开工后只看显存 [N01]。

## 4. 接上的时候还会空多久

重复前向最后一遍跑完以后，它自己还要在处理器上拿 08 比正式账本，比完才写结束行。**这一段卡是空的**，06 那次从 12:37:42 到 12:48:36，约 11 分钟 [C30][C39]。你定的条件是“以退出码 0 结束”，我没有绕过 [N01]。
Wayformer 子集的起跑程序 12:39 起来，13:19 还在 [C31][C38]。它不退出，卡上两窗和零幅 N1 都不会起。

## 5. 估时表

118 一个进程每秒 34.7 次前向 [C40]。243 上 S0 的单次用时是 118 的 1.0 到 1.6 倍，差在当时卡上和盘上有没有别人 [C41][C42]。多进程的好处 NDPNet 还没量过，表里假定 1.5 倍，是 DenseTNT 在 118 上的数 [N02]。开工按 12-14 16:00 算，118 按 12-14 23:00 起两张卡都给它，三项接着做 [N02][C43]。

| 项，三颗合计 | 243 一个进程 | 243 多进程 | 只用 243，做完 | 118 分一半，两边都做完 | 按速度分，118 约拿三分之二 |
|---|---|---|---|---|---|
| 零幅 N1 | 72 到 117 小时 | 48 到 78 小时 | 12-16 到 12-17 | 12-15 到 12-16 | 12-15 |
| 零幅 N2，不含 O | 75 到 123 小时 | 50 到 82 小时 | 12-18 到 12-21 | 12-16 到 12-17 | 12-16 |
| 0.1 m 读数子集 | 293 到 478 小时 | 196 到 319 小时 | 12-26 到 01-03 | 12-20 到 12-24 | **12-18 到 12-19** |

- 只用 243 赶不上 12-20；118 分一半，也落在 12-20 到 12-24 [C43]。
- **要赶 12-20，得让 118 的两张卡多拿。** 按速度分，12-18 到 12-19 能做完；多进程若没有好处，同样的分法要到 12-20 到 12-21 [C43]。
- 但这会占掉 118 上 DenseTNT 正幅要用的卡。两件都要 118，先后要你和负责人定 [N02]。
- 开工约一个半小时后有实测的进程数和速度，我再交一版准的 [N01]。

## 6. 风险和工程差错

- 243 的 `/mnt/disk1` 是机械盘，另一个会话的导出（CL1169）占着，忙到 98% [C32]。07 在另一块盘上抽了 9 秒，06 在这块盘上抽了 23 分钟 [C33][C37]。零幅 N1 每窗只提交一次，受影响小 [N02]。
- 显存按每个进程 8,000 MiB 算。118 上同样的程序用到 7.9 GB，余量很小 [C34]。真不够时，那一片停十分钟后重排，不算失败 [C22]。
- 替身测试第一版的两条失败，原因是替身作业太短，量不完三段；只改了测试，调度程序没动，重跑全过 [C22][C35]。切片程序第一次报错，第一窗没有用时，改用全体中位数 [N01]。
- 没有读标签，没有删文件，没有停别人的进程 [N01]。

## 7. 文件

| 文件 | 出处 |
|---|---|
| 验收计划，摘要在首次运行前记下；S0 小文件那份另写 | [C50][C51][C64] |
| 入口 `code\n0_ledger_r5.py`，与 r4 的差异全文 | [C52][C53] |
| 调度 `code\runner.py`、核对 `code\check_zero.py`、汇总 `code\total_zero.py`、配置 `code\config_N1.json` | [C54][C55][C56][C57] |
| 243 上的程序清单，挂起脚本按它核 | [C58] |
| 让卡 `yield243_n1_01.sh`、再起 `again243_n1_01.sh`、进度 `progress243_n1_01.sh` | [C59][C60][C61] |
| 替身测试、脚本演练、卡上两窗、抽 S0 | [C62][C66][C63][C65] |

```access
READ   | pc  | T5\cl1180_dispatch_243_next_ndpnet_zero_n1
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
READ   | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
```

```claims
C01 | sha | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 375cdb490de0605ec562b301a8c2229af6c2af819d82fe7882dd98ac45a6b688
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C03 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 R 的比较范围相应为 6 个模态前 30 帧的 x、y"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push39_2026-11-18\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧"
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\arm243_n1_01.sh | dad1950a0ddbb4d5be1a3a08ed6431355b7ec09c89997341f6efec59f4a7786f
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7839_10.4.42.243\stdout.txt | regex ^REFUSED: (the two-window card trial has not passed)?(SUMS is not the approved one)?$ | exactly 2
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\arm243_n2_PREPARED_ONLY.sh | 094b3bc394fc4b2693ef194c5e8e74419bb69cf4c21abb4acc55aa0dae68bb3c
C20 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7830_10.4.42.243\stdout.txt | regex ^COMPARE_R4_R5 SAME .*N1_0.: 62, .N2_0.: 126, .S0_0.: 2.*.bad.: \[\] | exactly 1
C21 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7826_10.4.42.243\stdout.txt | regex ^COMPARE_R4_R5 SAME .*N1_0.: 589, .N2_0.: 653, .S0_0.: 2.*.marker.: .yes.*.bad.: \[\] | exactly 1
C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7834_10.4.42.243\stdout.txt | regex ^cases 30 failed 0 RESULT PASS runner 7bdb5287434469b8 | exactly 1
C23 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7839_10.4.42.243\stdout.txt | regex ^EXIT [01]$ | exactly 7
C24 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7839_10.4.42.243\stdout.txt | regex JOB_END rc=91 YIELD shards left 7 done 5 | exactly 1
C25 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7839_10.4.42.243\stdout.txt | regex ^done 12 of 12 starts 12$ | exactly 1
C26 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | regex ^CHECK_ZERO .*.rows.: 62, .*.keys_failed.: 0, .identity_failed.: \[\].*.top_differs_rows.: 0, .failing_windows.: 0, .max_m.: 3\.2499985536560416e-05.*.exit.: 0, | exactly 1
C27 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | regex ^EXIT_OTHER_SEED \(must be 2\) 2$ | exactly 1
C28 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | regex ^EXIT_OTHER_LIST \(must be 2\) 2$ | exactly 1
C29 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | regex ^VERIFY_S0 formal_s0_20261006\.npz same reading .* moved copy: fails as required$ | exactly 2
C30 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7820_10.4.42.243\stdout.txt | regex ^2026-12-14T12:48:36\+08:00 FORMAL_EXIT 20261006 p2 0$ | exactly 1
C31 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7846_10.4.42.243\stdout.txt | regex ^3564179\s*$ | exactly 1
C32 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7836_10.4.42.243\stdout.txt | regex ^sda .* 98\.52$ | exactly 1
C33 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | regex ^EXTRACTED .*.seed.: 20261006, .*.seconds.: 1402\.9 | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1179_state118_02 | regex , 1405899, 7894 MiB$ | exactly 1
C35 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7824_10.4.42.243\stdout.txt | regex ^FAIL 1, 2 and 3 processes measured | exactly 1
C36 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7829_10.4.42.243\stdout.txt | regex TRIAL_WAIT starter \[3564179 \] | exactly 1
C37 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | regex ^EXTRACTED .*.seed.: 20261007, .*.seconds.: 9\.4 | exactly 1
C38 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7811_10.4.42.243\stdout.txt | regex ^\s*3564179 3564167\s+828 SN | exactly 1
C39 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7802_10.4.42.243\stdout.txt | regex ^2026-12-14T12:37:42\+08:00 RUN_END a_20261006_p2_t1 rc=0 | exactly 1
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\outputs\NUMBERS_CL1144_01.txt | regex ^NDPNET arm_lines 13 .* per_s 34\.69 | exactly 1
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7828_10.4.42.243\stdout.txt | regex ^RATE_S0 a_20261007_p1_t1 .* draw_weighted_ratio_243_to_118 0\.994 | exactly 1
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7828_10.4.42.243\stdout.txt | regex ^RATE_S0 a_20261006_p1_t1 .* draw_weighted_ratio_243_to_118 1\.619 | exactly 1
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\ESTIMATE_02.txt | 68d3a209d1525345df473ae41a150230c6d02193cb466c3e1cd78b692f98faaa
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\ACCEPTANCE_PLAN_CL1180.md | 3759a2c52bf5ed08028fcd9b064ee7fcb122ce346fdab94861d78678a8d9f85c
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\PLAN_DIGESTS_CL1180_01.txt | 1997dd8588a9cb63da65a9177f83aeef156c5bd8edaf5d43ac699b6e66c550db
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\R5_DIFF.txt | 51fc2d0dcf409acefb819113d5fd5b425f9a88ef7eb25e7f1cb8618d34f63dea
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 6f0978815f8611759ba1fe358a603b001611214a856e7c68a63035275b27e77c
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\config_N1.json | b6c1351b10b0ad3ec1a2592309ae572399566988be9ec7340edf5cd59c7fa948
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\SUMS_03 | 505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1
C59 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\yield243_n1_01.sh | 32f6cb34d05620797eaea648591f3db30e211a01bce86766d389c8323345e232
C60 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\again243_n1_01.sh | 689207a470ebca65afc2f40a6504fd89801c6d2a16d6f5caf177cc53b6c46e03
C61 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\progress243_n1_01.sh | 819e75f7868de0c3f8bc219d5d2dcc2a593e823b30650852f48bb4c9828ad400
C62 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\test_runner_02.py | 6958fb01b0bdd58e065717b6a8339a35e5843c5873992ebbd622d54811e7361e
C63 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\trial243_card_01.sh | 99b17e9e8c93e5647a12c44a8578e56aa64853777667419e285872ee2e4912a3
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\ACCEPTANCE_PLAN_CL1180_A_S0.md | 9ed93936454bcb53fcb90744ba71d0cb64248b30990bd3bf8f143015b84ca99f
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\extract_s0.py | dd92d7d58bb0a472c86733f577dd93e27ce1f919bcab833b01da203c50c6cd35
C66 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\rehearse243_01.sh | 5a2d0808c7aad3d715f6e0048fd3f8eb43824d78b960cf64ea24a70bde1cc49f
N01 | nocode | 本会话的设定、做法和打算；如实列出
N02 | nocode | 由上面几行实测和冻结文本推出的判断和估计
```

