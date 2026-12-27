# CL1166 一小时回报：06 已从 32 窗核验接着跑；但零幅第一段没过闸 R，三台的零幅行都不能开，请裁

Tier 1 - 若写错，零幅 R 的处理和 80 行的排程会定错；恢复途径：产物都在、可重做，没有读标签 [N01]。
Action: none

写于 2026-12-14 11:46，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：CL1166 r2 第 2 节 [C01]。没有读标签、没有打分、没有删任何东西、没有动别人的进程 [N01]。

## 1 请裁三件

1. **闸 R 没过，是真的，不是工具毛病（第 2 节）。** 请准我把零幅程序改成：每窗照记 R，R 不过也往下算；V 不过或 Top-1 变了仍然当场停 [N01]。判据不动，超过 1e-3 m 的窗口照登记记为不过，全部算完后由你定怎么处理 [N01]。改好、测过后我报摘要，批了才装 [N01]。
2. **133 的 80 行队列凌晨就停了（第 3 节），请准我重开。** 用 `keep_share_133.sh`（摘要见第 6 节）：启动原来那个队列，字节不变；遇到 NAS 变慢，等 10 分钟自动接着跑；重开后第一段就慢，则停下报 [C02]。这是 133 上收益最大的一件 [N01]。
3. **06 的几行正幅噪声要不要搬到 241（第 4 节）。** 我的建议是搬，行数按表里的推算取；工具还没写，准了再写，测完报摘要 [N01]。

## 2 241：06 的现状，和零幅停在哪里

**2.1 接着跑。** 07:21 的停是我的工具错：核验程序被队列调用时，一个共用模块把输出目录当成了种子名 [C03]。我的 PC 测试夹具替它挡掉了这个参数，所以没测出来，是我的疏漏 [N01]。

- 差异只有两行：`import` 共用模块之前把参数收起来，之后还原 [C04]。旧文件改名留着，没有删 [C05]。
- PC 上用真队列、真参数重现了这次停，再用新文件接着跑到底，8 例全过 [C06]。
- 11:23 起接着跑，次序账本没有重做 [C07]。11:45 核了 32 窗里的 23 窗，全部逐位一致 [C52]。速度 5.8 个动作每秒，正午前后核完，接着算证书孪生，约 6 至 7 小时 [C53]。
- 同一个毛病也在 133、139 等着的包里，已换成同一份文件，没有启动任何东西 [C08][C09]。

**2.2 闸 R 没过。** 11:29 我在 GPU1 上另开了一个实例算 06 的零幅行，第 1 段（750 至 1500）算到第 11 个窗口停下，并写了总停标记 [C10]。这个并行实例不在 CL1166 里，是我自己加的 [N01]。

| 看什么 | 结果 |
|---|---|
| 闸 V（N2 零幅对正式账本） | 停下前的窗口都过，逐位一致 [C11] |
| 停下的窗口（序号 760，1,054 行，分 9 批） | 前 8 批满 128 行，与 S0 逐位相同；末批 30 行不同 [C12] |
| 末批的差 | 6 个模态最大 0.991 mm，全部 64 条最大 9.98 mm，Top-1 没变 [C11] |

登记的判据是 6 个模态 ≤ 1e-3 m、Top-1 相同 [C13]。这个窗口按登记其实过线；程序停下，是因为我在里面多查了 64 条全部 [C14]。但别的窗口连登记的线也过不了，见下 [N01]。

**2.3 原因已查明：输出随一批的行数变。** 登记要求差超过 1e-4 m 要查原因 [C13]。我在 241 上把同一个 S0 装成不同行数的批来前向，输入逐字节相同 [N01]：

- 序号 760：112 至 128 行的批与 S0 相同 [C15]；更小的批差到 1.35 mm（6 个模态） [C16]。同一行数前向两次，数相同 [C17]。
- 每隔 29 窗抽一窗，按该窗末批的真实行数各前向一次 [N01]：

| 106 个有 N1 行的窗口 | 数 |
|---|---|
| 末批与 S0 的轨迹全同 | 66 [C18] |
| 6 个模态超过 1e-3 m（登记的线） | 17，最大 3.44 mm [C19] |
| Top-1 变了 | 0 [C20] |
| 末批不少于 96 行的 26 窗里，有任何轨迹差 | 0 [C21][C22] |
| 超线的批占全部 N1 行 | 0.88 % [C23] |

所以照登记，06 里有 N1 行的窗口会有一成多过不了 R [N01]。133、139 的卡与 241 逐位一致，07、08 多半也一样，但没有测 [N01]。行没有错位，差别是显卡计算随批大小变 [N01]。

**2.4 影响。** 已算的正幅 N1、N1b 的末批也带这个量级的差；它对结论有没有影响，我没有判断 [N01]。处理办法有两条，等全部窗口的数出来再定 [N01]：

- 把末批补到 128 行再算，零幅、正幅的末批都重做。样本里这样就没有差。这改了登记的分批，要先修订登记 [N01]。
- 产物不动，R 记为不过，把差的大小和占比写进偏离说明 [N01]。

在你裁之前：241 上没有零幅行在算，GPU0 上我的那个实例已暂停 [C24]。133、139 的零幅行排在次序账本之后，还没开始 [C25]。**08 搬到 241 的行全是零幅行，所以也等这一条** [N01]。

## 3 133：队列在等什么

- 80 行队列 04:18:42 写了 `SQ_NAS_SLOW`，按规则不再认领，04:40 结束 [C26][C27]。断网时我没看到，所以晚报了 [N01]。
- 那一段 1,350.6 秒里，写 NAS 等了约 148 秒；那一段仍有 587 行每秒 [C28]。现在的 NAS 速度没有重测：重测被本机的权限检查拦下，我没有绕过 [N01]。
- 次序账本和零幅的队列在等 80 行算完 [N01]。80 行认领了 35 行，都是 133 算的，剩 45 行 [C29]。
- 卡上有 aeon 的三个 CarlaUE4，11:30 空闲 13,200 MiB，够一个进程 [C30]。

## 4 哪些行搬到 241

**没有哪一行在 241 上更快。** 搬的好处只在多一张卡同时算 [N01]。

| 每秒行数 | 数 |
|---|---|
| 133 | 638.6 [C31] |
| 139 | 最近一段 250.5 [C32] |
| 241 GPU1，旁边有我另一个程序 | 181.5 [C11] |

80 行算完的时刻（推算，不是实测；12:15 起算，241 另留 1 小时准备） [N01]：

| | 不搬 | 06 的行搬到 241 一个位置 | 搬到 241 两个位置 |
|---|---|---|---|
| 133 重开 | 12-14 22:25 至 12-15 03:24 [C33][C34] | 早 1.4 至 2.3 小时（7、8 行） [C33][C34] | 早 2.3 至 4.1 小时（12、14 行） [C35][C36] |
| 133 不重开 | 12-15 10:57 至 12-16 01:29 [C37][C38] | 早 6.0 至 12.1 小时 [C37][C38] | 早 9.0 至 14.7 小时 [C39][C40] |

- 选 06 的行，因为 06 在 241 GPU1 上的 32 窗已逐位核过 [C41]。08 的行要先做 08 的核验 [N01]。
- 上一份估计（16:20 至 19:02）作废 [N01]。

## 5 139

- 80 行队列在跑自己的行，没有告警 [C42]。teacup1 的两个进程 11:26 已不在卡上，卡上还有 Rudolph 的 2,430 MiB，空闲 22,917 MiB [C43]。
- K 三颗的总结论 PASS [C44]。
- 08 的加验在等：还没有人认领 08 的次序账本 [C45]。

## 6 交付与登记

241 上 06 第一次运行的结果（CL1149 欠的；证书核验的回执要等这一步算完） [N01]：

| 项 | 结果 |
|---|---|
| 正式次序账本 | 148,468 个动作，2,773 秒，07:20:58 完 [C46]；核验通过 [C47] |
| 两份核验回执 | `ZERO32_RESULT.json` 0cfb4a00…；`HOST_CHECK_formal_241.json` b39cc3cd… [C48][C49] |
| 卡上进程采样 | `gpu_samples.jsonl` 6f545de9… [C50] |

| 文件 | SHA-256 |
|---|---|
| `fix_cert32_01\cert_check.py`（已装 241、133、139） | a44ebe58dd9a54854fcce3d1dc65f3d337c61bdec607dc11a393afb04dc52c4c [C61] |
| `plan_cl1166\keep_share_133.sh`（待批） | 9648cd5c9c885517766cb61f0fb5cc8d25943dadd6ade12e45e252df58dc12e0 [C62] |
| `zero_r_stop\tail_size.py`（查原因用，已跑） | 5a18aa3a983af379c1ec4f5e8ea0d4567ba7ab0654a1e66578d4af48ff41d16b [C63] |
| `records\SUM_LOOK_02.txt`（抽样的汇总） | f6bf237dfc8df69179222a450f01d1f5632d2a37b05b01ea7cc613126090159b [C64] |

`keep_share_133.sh` 在 PC 上 8 例全过 [C51]。零幅停下的完整原文在 ssh_log 第 7714、7715、7718、7722 号 [N01]。

**我自己修的工程问题** [N01]：核验程序的参数（上文）；两处测试脚本写错的期望；搬段程序改成读 241 的三个日志，33 例全过，算式没改，等第 1 条裁定后一起报批。

```claims
C01 | sha | T5\cl1166_status_all_hosts_after_net_drop_and_rearm\RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md | bf367e14c5f1e20908ca400e472ed97cfa7ba80918e8d87674bd7dcff2e4ba45
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 3 | contains "One pause of PAUSE s after such a stop. Two such stops without a normal segment between them"
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7665_10.4.42.241\stdout.txt | 16 | contains "ZQ_STOP 06_cert32 ended with 3 without a result: NOISE_REFUSED unknown seed"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\fix_cert32_01\cert_check.py | 17 | contains "argv, sys.argv = sys.argv, sys.argv[:1]"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\fix_cert32_01\send_241_r2.sh | 2 | contains "The old cert_check.py is renamed, nothing is deleted"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_REAL_ARGV_PC_02.txt | 66 | contains "TEST_REAL_ARGV_PC 8 of 8 ALL_PASS"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 7 | contains "2026-12-14T11:23:06+0800 ZQ_STEP 06_cert32 log 06_cert32_02.log"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh133_FIX_CERT32_01.txt | 8 | contains "FIX_OK a44ebe58"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_FIX_CERT32_01.txt | 8 | contains "FIX_OK a44ebe58"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 18 | contains "ZQ_STOP_ALL STOP_WRITTEN"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 9 | contains "STOPPED segment: ordinal 760, rows 1054, rows above 1e-4 m 30, six modes 0.000991 m, all 64 0.009981 m, Top-1 differs 0 ; V PASS"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 8 | contains "STOPPED window 760: 9 batches, equal to S0 bit for bit in x and y: 8, others"
C13 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，Top-1 相同"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_share.py | 9 | contains "for all 64 queries; full-64 Top-1; mode probabilities"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 2 | contains "S0 in batches of 112 to 128 rows, 5 forwards: six modes differ from S0 by 0.000000 to 0.000000 m"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 1 | contains "S0 in batches of 1 to 100 rows, 27 forwards: six modes differ from S0 by 0.000000 to 0.001354 m"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 3 | contains "30 rows forwarded twice: the same numbers True"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 2 | contains "last batch equal to S0 in every trajectory value: 66 of 106 windows"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 3 | contains "above 1e-3 m (registered limit): 17 of 106 windows, largest 0.00344 m"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 5 | contains "Top-1 differs in 0 windows"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 9 | contains "last batch of 96 to 111 rows: 4 windows, six modes above 1e-3 m in 0, any trajectory difference in 0"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 10 | contains "last batch of 112 to 128 rows: 22 windows, six modes above 1e-3 m in 0, any trajectory difference in 0"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 11 | contains "rows in the batches above the registered limit: 734 of 83142 N1 rows (0.88 %)"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 13 | contains "ZQ_HOLD paused by the file HOLD"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_139\zero_queue.py | 4 | contains "waits until the running queue (share_queue_r1.sh) of this host has logged SQ_NONE_LEFT and after it SQ_DONE"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_99_share_000.txt | 122 | contains "SQ_NAS_SLOW writing held the card up in 06__amp1_0p3m__seg_1500_2250: no further claim on this host: report"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_99_share_000.txt | 123 | contains "SQ_DONE computed and checked on this host: 55 segments, claimed 35"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_99_share_000.txt | 121 | contains "loop_seconds: 1350.5740937469527 rows_per_s: 587.0051881422658 write_drain_s: 18.463148158974946 write_wait_s: 129.57897578075062"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_READ_1135.txt | 7 | contains "CLAIM_TABLE 35 of 80"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh133_READ_1135.txt | 8 | contains "18912 MiB, 13200 MiB, 6 %"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_SHARE_04.txt | 1 | contains "SPEED 133 curves 638.6 rows/s from 24 segments"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_READ_1135.txt | 4 | contains "SQ_COMPUTED own 07 reg_0p1m seg_0000_0750 loop_seconds: 5202.520632412285 rows_per_s: 250.5"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 1 | contains "133 at 640, 139 at 500, 241 at 200 rows/s with 1 places: all 80 rows computed 12-14 22:25 without 241, 12-14 21:04 with 7 rows of seed 06 on 241 (saves 1.4 h)"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 3 | contains "133 at 450, 139 at 300, 241 at 150 rows/s with 1 places: all 80 rows computed 12-15 03:24 without 241, 12-15 01:05 with 8 rows of seed 06 on 241 (saves 2.3 h)"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 2 | contains "133 at 640, 139 at 500, 241 at 200 rows/s with 2 places: all 80 rows computed 12-14 22:25 without 241, 12-14 20:06 with 12 rows of seed 06 on 241 (saves 2.3 h)"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 4 | contains "133 at 450, 139 at 300, 241 at 150 rows/s with 2 places: all 80 rows computed 12-15 03:24 without 241, 12-14 23:20 with 14 rows of seed 06 on 241 (saves 4.1 h)"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 5 | contains "133 stays stopped, 139 at 500, 241 at 200 rows/s with 1 places: all 80 rows computed 12-15 10:57 without 241, 12-15 04:57 with 15 rows of seed 06 on 241 (saves 6.0 h)"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 7 | contains "133 stays stopped, 139 at 300, 241 at 150 rows/s with 1 places: all 80 rows computed 12-16 01:29 without 241, 12-15 13:23 with 17 rows of seed 06 on 241 (saves 12.1 h)"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 6 | contains "133 stays stopped, 139 at 500, 241 at 200 rows/s with 2 places: all 80 rows computed 12-15 10:57 without 241, 12-15 01:58 with 21 rows of seed 06 on 241 (saves 9.0 h)"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\PLAN_ROWS_CL1166_01.txt | 8 | contains "133 stays stopped, 139 at 300, 241 at 150 rows/s with 2 places: all 80 rows computed 12-16 01:29 without 241, 12-15 10:45 with 21 rows of seed 06 on 241 (saves 14.7 h)"
C41 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 28 | contains "HOST_CHECK PASS"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_READ_1135.txt | 6 | contains "FLAGGED 0"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_READ_1135.txt | 8 | contains "9194 MiB, 22917 MiB, 97 %"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_100_look.txt | 55 | contains "noise_share K_ALL PASS"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_100_look.txt | 61 | contains "EXTRA_WAIT nobody has claimed order__08"
C46 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7665_10.4.42.241\stdout.txt | 12 | contains "ZQ_STEP_END 06_order_formal rc 0 ORDER_END"
C47 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7665_10.4.42.241\stdout.txt | 1 | contains "ZQ_LEFT 06_verify_order rc 0 ORDER_VERIFIED"
C48 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7667_10.4.42.241\stdout.txt | 49 | contains "0cfb4a0050b2c400d03726acdd4e194541a50a863431e3da63b9c95bbedd3ce5"
C49 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7667_10.4.42.241\stdout.txt | 50 | contains "b39cc3cd62c2758f0a97fe0a611659838e1decf5bf1d9dbc4d729b0eacb66293"
C50 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7667_10.4.42.241\stdout.txt | 51 | contains "6f545de941c15ba991f1bec5dca84a8afa4165b7d2d0e27ecd8b5d3fe2f6797b"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_KEEP_PC_02.txt | 9 | contains "TEST_KEEP_PC 8 of 8 ALL_PASS"
C52 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 21 | contains "windows 23 pass 23"
C53 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 23 | contains "CERT32_RATE actions 7186 of 11603 seconds 1236.6 actions_per_s 5.81"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\fix_cert32_01\cert_check.py | a44ebe58dd9a54854fcce3d1dc65f3d337c61bdec607dc11a393afb04dc52c4c
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 9648cd5c9c885517766cb61f0fb5cc8d25943dadd6ade12e45e252df58dc12e0
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\zero_r_stop\tail_size.py | 5a18aa3a983af379c1ec4f5e8ea0d4567ba7ab0654a1e66578d4af48ff41d16b
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | f6bf237dfc8df69179222a450f01d1f5632d2a37b05b01ea7cc613126090159b
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
