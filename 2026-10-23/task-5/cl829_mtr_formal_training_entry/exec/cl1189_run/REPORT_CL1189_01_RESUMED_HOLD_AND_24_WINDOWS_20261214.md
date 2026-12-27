# CL1189 回执：06 零幅段 14:18 续上；孪生被拖到 03:45，已照规定放 HOLD；08 的等待程序 16:30 挂不了；0.15 mm 和 24 窗对上了

Tier 1 - 若写错，08 的挂起时刻会排错；恢复途径：再读一次日志，没有读标签 [N01]。
Action: none

写于 2026-12-14 14:38，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：CL1189 [C01]、CL1182 [C02]、CL1186 [C03]。没有读标签、没有打分、没有删文件、没有重算已算的行 [N01]。

## 1 你要的一句话

14:18:22 续上，领到的仍是第 750 至 1500 段 [C04]；孪生续跑 16.6 分钟后每秒 2.43 个动作，外推 12-15 03:45 [C05]；重估 06 在 241 上全部做完约 12-15 03:49 至 07:18 [C06][C07]；**08 的等待程序今天 16:30 不挂，暂排 12-15 01:00，孪生结束时再估一次** [N01]。

## 2 做完的

| 事 | 结果 |
|---|---|
| 241 的 06 包装新版 | 装好 [C08] |
| 139、133、241 的 08 包 | 装好 [C09][C10][C11] |
| 停以前算好的 329 窗 | 检查行逐字节没变 [C12]；两本账里每窗只有一条 [C13] |
| GPU1 零幅实例的 `HOLD` | 14:37 放下 [C14] |

## 3 为什么放 HOLD

- CL1182 第 1 节第 4 条：孪生外推晚于 12-15 03:00，就给 GPU1 的零幅实例放 `HOLD`，手上一段算完再停 [C02][N01]。14:37 读到的是 03:45，所以放了 [C05]。
- 零幅段和别人的进程都在拖它：另一位用户有两个进程在 GPU1 上 [C15]。14:00 至 14:15 零幅段停着，孪生也只有每秒 3.35 个动作 [C16]；13:09 至 13:23 是 5.52 [C17]。我没有碰别人的进程 [N01]。
- 手上这一段约 15:08 算完；之后孪生约 12-15 00:17 结束 [C16]。

## 4 08 的等待程序

照 CL1186 第 2 节的公式（挂起时刻加 8 小时，要比 06 全部做完晚 1 小时 30 分）[C03][N01]：

| 孪生结束后零幅的速度 | 06 全部做完 | 最早可挂 |
|---|---|---|
| 每秒 211 行 | 12-15 07:18 | 12-15 00:48 [C06] |
| 每秒 420 行 | 12-15 03:49 | 12-14 21:19 [C07] |

取慢的那一档，排 12-15 01:00 [N01]。启动脚本用你批的 `arm_241_s08_r4.sh` [C18]。

## 5 0.15 mm 和 24 窗：两个数量的不是同一件事

| | 我写的 0.15 mm | 你数的 24 窗 |
|---|---|---|
| 哪些窗 | 只有第 1078 窗 [C19][N01] | 有 N1 行的 201 窗 [C20] |
| 哪条轨迹 | 满批选中的那一条（第 46 号） [N01] | S0 返回的全部 6 条，取最大 [N01] |
| 比哪些行 | 满批一行对末批一行 [N01] | 每一行对 S0 [N01] |

第 1078 窗若按你的口径量，是 0.843 mm，没有超过 1 mm [C21]；它不过是因为 Top-1。**我那句话没写明只指这一窗的一条轨迹，容易读成整段，是我写得不清楚。** 你的数是对的：25 窗不过，24 窗超过 1 mm，1 窗变了 Top-1 [C20]。

24 窗的六条轨迹最大差 [C22][C23]：

| 差值 | 窗数 |
|---|---|
| 1 至 1.5 mm | 13 |
| 1.5 至 2 mm | 6 |
| 2 至 3 mm | 3 |
| 3 至 4 mm | 1 |
| 4 至 5 mm | 1 |

最小 1.017 mm，中位 1.431 mm，最大 4.818 mm（第 976 窗）[C22]。超过 0.1 mm 的差都只在末批 [C24]。逐窗的数在 `DIST24_01.txt` [N01]。

## 6 逐段对原因（你第 3 节第 5 条）

工具 `check_cause.py` 写好了，每段核完自动跑：满批有差、末批行数和 S0 那批相同却有差、末批 128 行却有任何差，都报“原因不明”并叫醒我 [N01]。PC 上 1 个该过、5 个该报的例子全对 [C25]。第一段核完约在 15:10 以后 [N01]。

## 7 请你定两件事

1. **GPU0 空出来以后，先算 06 的零幅行，补量放到最后。** 8 行照现在的速度傍晚就做完 [N01]；按 CL1186，补量要等孪生结束，GPU0 会空到 00:17 左右 [C16][N01]。这几小时拿来算零幅行，06 能早几个小时做完，08 也能早挂 [N01]。要动的是 GPU0 那个 `HOLD`，所以要你点头；启动脚本我备好后照样交摘要 [N01]。
2. **`HOLD` 满 6 小时以后重启 GPU1 的零幅实例。** 它会占住下一段再等，等满 6 小时（约 21:10）自己退出，那一段就留在它名下 [N01]。请准我在孪生结束后拿走我放的 `HOLD`，并用 `run_241_r4.sh gpu1b` 再起 [N01]。

## 8 工程问题

- 旧的定时读取只看每份日志的最后三行，漏掉了 13:55 的停；换成从某个时刻起看整份日志的新版 [N01]。
- 分布统计脚本第一次报错：旧版检查行少一个字段，改成由行数算出 [N01]。

| 文件（`exec\` 下） | SHA-256 |
|---|---|
| `cl1189_run\check_cause.py` | 9917844210180dbc427ff56f5603a8498a11a32b8fe29b58ad9edbb22f7e88d6 [C61] |
| `cl1189_run\hold_g1.sh` | 6a1e9e329ed6580cf26d06e319ed59716fe4763a5d611f236d2a2e366e9d6d42 [C62] |
| `cl1189_run\records\DIST24_01.txt` | 63c3f79741f5deb188900d19615e9f87794040cfd3ad69a38de0064b884ed329 [C63] |

```claims
C01 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C02 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md | b927c38af614c65008a8a89f3c6a226f9786e80aa53d0dfccdf0becdb47ed554
C03 | sha | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\RULING_CL1186_MTR_WOMD_KEEP_8_ROWS_S08_WAITER_PAD_GPU0.md | d6759cb4f428e7eee9089008693ee54b0e67946b7d748e8c7ee182e5c014136d
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\RESUME4_241.txt | 7 | contains "14:18:22+0800 ZQ_CLAIMED 1 zero 06 750 1500"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_TWIN_02.txt | 21 | contains "SINCE_1420 minutes 16.6 rate 2.43 end 12-15 03:45"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\ESTIMATE_01.txt | 3 | contains "at 211 per s: seed 06 done 12-15 07:18, waiter of 08 not before 12-15 00:48"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\ESTIMATE_01.txt | 4 | contains "at 420 per s: seed 06 done 12-15 03:49, waiter of 08 not before 12-14 21:19"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\INSTALL4_241_06.txt | 14 | contains "INSTALL_OK 241_06"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\INSTALL4_139.txt | 13 | contains "INSTALL_OK 139"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\INSTALL4_133.txt | 13 | contains "INSTALL_OK 133"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\INSTALL4_241_08.txt | 14 | contains "INSTALL_OK 241_08"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_241_01.txt | 35 | contains "2c976280f2a744b33ddbf467aeda3613d78adc2d886e9d01a081965aec45078e"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_241_01.txt | 40 | contains "LEDGER n1 lines 209, windows once each True"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\HOLD_G1_01.txt | 1 | contains "HOLD_START 2026-12-14T14:37:16"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_TWIN_02.txt | 27 | contains "477790, 3238 MiB"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\ESTIMATE_01.txt | 2 | contains "zero row 750-1500 ends 12-14 15:08 ; twin: 2.43 per s with the zero row, 3.35 without it (14:00 to 14:15), end 12-15 00:17"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_241_01.txt | 3 | contains "before the rows: 5.52 per s"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\arm_241_s08_r4.sh | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 6 | contains "same mode in the two batches: max 0.000154 m"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 1 | contains "DIST windows with N1 rows 201, above 1 mm 24, Top-1 only 1, both 0"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 29 | contains "CASE ordinal 1078 six modes 0.843 mm"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 2 | contains "smallest 1.017, median 1.431, largest 4.818"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 3 | contains "DIST counts 1-1.5 mm 13; 1.5-2 mm 6; 2-3 mm 3; 3-4 mm 1; 4-5 mm 1"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 4 | contains "lies in the last batch only: True"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\TEST_CAUSE_01.txt | 7 | contains "TEST_CAUSE 6 of 6"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\check_cause.py | 9917844210180dbc427ff56f5603a8498a11a32b8fe29b58ad9edbb22f7e88d6
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\hold_g1.sh | 6a1e9e329ed6580cf26d06e319ed59716fe4763a5d611f236d2a2e366e9d6d42
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 63c3f79741f5deb188900d19615e9f87794040cfd3ad69a38de0064b884ed329
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
