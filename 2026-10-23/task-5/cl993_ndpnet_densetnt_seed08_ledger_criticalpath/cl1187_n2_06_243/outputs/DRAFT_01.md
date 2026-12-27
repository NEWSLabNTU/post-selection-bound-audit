# 交付 CL1187 第 4 节：243 上 06 的零幅 N2 包备好了，请按摘要批准；附 NDPNet 同卡 1、2、3 个进程的实测速度和新估时表

Tier 2 - 若写错，243 的卡白算一天多；恢复：零幅度，不读标签，只写新文件，可重算。

Action: read-only

时间：{{NOW}}。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1187 [C01]；批准 CL1185 [C02]；批准 CL1193 [C03]；243 上的测试、演练和速度记录 [C20][C30][C40]。

## 1. 请你做的一件事

**按摘要批准起跑脚本** `scripts\arm243_n2_06_02.sh` [C10]：

`0fdc66053b629f3103ae1e2c8a11852fdc01f2c91c856c49af29d52f8693657c` [C10]

- **最好在 12-15 16:00 前批。** 06 的零幅 N1 最早那时做完 [C45]。没批也不空卡，N1 自己接着做 07 [N01]。
- 写的地方都在 CL1185 已放行的 `/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243` 里，不要新路径 [N01]。
- 现在批也安全：挂上以后它只等，06 的 N1 整颗做完、合计退 0，才去要卡 [C21]。

## 2. 它做什么

1. 等 06 的零幅 N1 做完 [C11]。
2. 用 N1 自己的让卡文件请它在片的边界停下，手上的片做完并核过 [C11]。
3. 卡上先走两窗整套。有一条读数超限，就不起 N2，把卡还给 N1 [C22]。
4. 做 06 的零幅 N2：3,150,786 次前向，48 片，**一个进程** [C12][C41]。
5. 做完，用你批准过的 `again243_n1_02.sh` 让 N1 接着做 [C11][C13]。

程序还是 N1 那套，新的只有切换脚本和一份配置 [C11][C12]。读数超限只记 `GATE_R_HIT`，当场报你，作业不停 [C23]。**闸 V 的判据还没签，这个作业不下闸 V 的结论** [N01]。

## 3. 试过什么

- **切换程序用替身在 243 上走了 18 种情形，全过** [C20]。其中：
  - N1 的合计不好，或 N1 以别的码结束：不起 N2 [C24][C25]。
  - 别人要卡（等 N1 时、N1 收尾时、N2 当中）：停，不动别人的文件，拿走后能接上 [C26][C27][C28]。
  - 两个作业的前向没有同时跑过，没有一片做两次 [C29]。
- **核对程序用 N2 的配置，核 243 上已有的真前向（处理器，两窗，126 行）：** 退 0；换种子、换清单都退 2 [C31][C32][C33]。
- **四个脚本在 243 上整套演练，只用处理器：全过** [C30]。一个摘要换错，拒绝 [C34]；重复挂，拒绝 [C35]；让卡文件在，拒绝 [C36]；让卡后补完，N2 6 片、N1 12 片齐 [C37]。

第一次测试有 1 条失败：全部做完以后再起一次，它报错而不是说“已完成”。改了那一处，重跑 18 条全过 [N01][C20]。
演练时的前向和配置是替身 [N01]。N2 在 243 的卡上还没有走过，所以第 2 节第 3 步就是第一次 [N01]。

## 4. 同卡几个进程最快：一个

| 进程数 | 速度，1 = 118 上一个进程做 S0 的速度 | 对一个进程 | 那一档量完时卡上还有谁 |
|---|---|---|---|
| 1 | 1.14 | 1 | 别人的作业，9.1 GB [C42] |
| 2 | 0.95 | 0.84 | 别人的另一个作业，9.3 GB [C43] |
| 3 | 1.04 | 0.91 | 又换了一个，8.4 GB [C44] |

出处 [C41]。每档 30 分钟，都是正式片 [N01]。

- **243 照这个数，用一个进程。** 量完它自己退回一个 [C44]。
- **这个数不宜直接搬到 118。** 三档量的时候，243 的卡上都有别人的作业，而且换过不止一次；118 的两张卡现在只有我们 [N01]。空卡上多开一个进程有没有好处，这里看不出来 [N02]。
- 所以 NDPNet 07 在 118 的包，我改成两张卡各用各的进程数：一张 1 个，一张 2 个，用正式片直接量 [N01]。那份包今晚交，里面也备一份两张卡都是 1 个的，由你选 [N01]。

## 5. 243 的新估时表

| 06 的哪一项 | 要多久 | 做完 |
|---|---|---|
| 零幅 N1，在跑 | 24.6 到 29.3 小时 | 12-15 16 时到 20 时 [C45] |
| 零幅 N2，这个包 | 25.9 到 30.8 小时 | 12-16 18 时到 12-17 03 时 [C46] |
| 0.1 m 读数子集 | 86.6 到 103.1 小时 | **12-20 08 时到 12-21 10 时** [C47] |

- 两头取三档里最快和最慢的速度；后两项按行数从 N1 外推 [N02]。三项接着做、不等批准、卡上别人的作业和现在差不多，才有这些时刻 [N02]。
- **06 的 0.1 m 子集单靠 243 要到 12-20 以后。** 若嫌晚，可以把 06 的一部分片放到 118；但你定了同一颗的零幅和正幅在同一台机器上做 [C01]，所以我没有往这边排 [N01]。

## 6. 没有做的

没有读标签，没有删文件，没有动别人的进程 [N01]。243 上的零幅 N1 照旧在跑 [C44]。

## 7. 文件

| 文件 | 出处 |
|---|---|
| 切换脚本；配置；再起、让卡、进度三个脚本 | [C11][C12][C14][C15][C16] |
| 验收计划；这一组的摘要清单；估时程序 | [C50][C51][C52] |

```access
READ   | pc  | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet
READ   | pc  | T5\cl1185_approval_243_n1zero_frames_and_118_plan
READ   | pc  | T5\cl1193_approval_118_dense_zero_n2_by_sha
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
```

```claims
C01 | sha | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c
C02 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\APPROVAL_CL1185_243_N1ZERO_FRAMES_118_PLAN.md | 2eb0dfa94d14e238ab708921ce382a5f2214094a434a450436d8db27daa3bde6
C03 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\arm243_n2_06_02.sh | 0fdc66053b629f3103ae1e2c8a11852fdc01f2c91c856c49af29d52f8693657c
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | c9eee9ec911438119868dfe3567a9922a98f8402a8e1738e632000c74a21ced3
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\config_N2_06.json | 90931def7626e7acc7b8e16e4da51a538d27f113c6f231b22058b61ee76edc74
C13 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\again243_n1_02.sh | 1f6fdc318dc0c6e24d13174811aac5114103367273c8ff7cf84dd95999214416
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\again243_n2_06_02.sh | bd28fc386eff38eea42862089c71807f28ea62aedd759b83bf03f5f915f5adf2
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\yield243_n2_06_02.sh | b7997e5d913111607f0e6eeb0d0e4e51d89d8c008b3c91617b18d79ecf246a60
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\progress243_n2_06_02.sh | 149a1bdcb69a2271a06cde8d56680f2f2280c44f9b38a57f8b0f3ddda758408f
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^cases 18 failed 0 RESULT PASS switch c9eee9ec9114 | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S1 asked for the card only after seed 06 was whole | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S5 one row over the limit in the two windows: 60, N1 goes on | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS a reading over the limit in a shard: logged, N2 goes on | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S1 the total of N1 does not end 0: 52, N2 not started | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S2 N1 ended with 41: 54, N2 not started | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S4 the card is given away during N1: the switch waits, goes on later | exactly 1
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S4 somebody writes YIELD while N1 ends: 91, N2 not started, file left | exactly 1
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S4 (?:YIELD during N2: 91, N1 not started, file left) | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^PASS S2 the two jobs never compute at the same time, no shard twice | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\rehearse243_02.txt | regex ^EXIT_REHEARSAL 0$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^EXIT_real_rows 0 \(want 0\)$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^EXIT_other_seed 2 \(want 2\)$ | exactly 1
C33 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^EXIT_other_list 2 \(want 2\)$ | exactly 1
C34 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\rehearse243_02.txt | regex ^config_N2_06\.json: FAILED$ | exactly 1
C35 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\rehearse243_02.txt | regex ^REFUSED: session cl1187_switch exists$ | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\rehearse243_02.txt | regex ^REFUSED: YIELD exists$ | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\rehearse243_02.txt | regex ^DONE N1 12 of 12 N2 6 of 6$ | exactly 1
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8894_10.4.42.243\stdout.txt | regex ^\S+ CONDITIONS_MET | exactly 1
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\ESTIMATE_N2_06.txt | regex ^SPEED one 1\.136 two 0\.954 three 1\.038 two_over_one 0\.840 three_over_one 0\.913 chosen 1$ | exactly 1
C42 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8894_10.4.42.243\stdout.txt | regex ^\S+ RATE 1 processes 1\.1364 work per s card \(19789, \{3768193: 9080, 1831156: 3202\}\) now wanted 2$ | exactly 1
C43 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8894_10.4.42.243\stdout.txt | regex ^\S+ RATE 2 processes 0\.9543 work per s card \(16634, \{382788: 2878, 397099: 3280, 538465: 9274\}\) now wanted 3$ | exactly 1
C44 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\8894_10.4.42.243\stdout.txt | regex ^\S+ RATE 3 processes 1\.038 work per s card \(14737, \{382788: 2878, 397099: 3280, 682997: 2728, 979040: 8438\}\) now wanted 1$ | exactly 2
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\ESTIMATE_N2_06.txt | regex ^SEED06 zero_N1 hours 24\.6 to 29\.3 end 12-15 16 to 12-15 20$ | exactly 1
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\ESTIMATE_N2_06.txt | regex ^SEED06 zero_N2 hours 25\.9 to 30\.8 end 12-16 18 to 12-17 03$ | exactly 1
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\ESTIMATE_N2_06.txt | regex ^SEED06 subset_01m hours 86\.6 to 103\.1 end 12-20 08 to 12-21 10$ | exactly 1
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\ACCEPTANCE_PLAN_CL1187_N2_06.md | ef258530183aa249cdb46198d5ba1ed60a5e9de8fbe16d19daf26b8f0408fb61
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\PLAN_DIGESTS_ARM_02.txt | 51fc403a75bd283540d4ad79a46f7ff9453964cc72b9c3c7fa269e4cfd7e9ec5
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\tools\estimate_02.py | f19feb4be313c8c35fae1f24e8a8fbd2c9bfc776917e1a4be6ccdca4b1502f29
N01 | nocode | 本会话的设计、动作和没有做的事；如实列出
N02 | nocode | 由上面几行推出的判断
```

