# CL1191 回报：08 等待、补量、搬段都已挂在服务器上；8 行做完；GPU0 算 08 零幅段的方案

Tier 1 - 若写错，夜里两张卡会空几小时；恢复途径：全是前向，按行认领，可重做，没有读标签 [N01]。
Action: none

写于 2026-12-14 17:53，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：CL1191 第 2 版 [C01]、CL1190 [C02]。没有读标签、没有打分、没有删文件、没有重算已算的行 [N01]。

## 1 一句话

08 等待程序和补量 15:11 挂好 [C03][C04]，搬段 15:31 挂好 [C05]，电脑上那套没有启动 [N01]；GPU0 的 8 行 17:34:53 全部核过 [C06]，零幅实例 17:35:10 自动接上 [C07]。**要你定的只有第 7 节：GPU0 算 08 零幅段，我建议不做 [N01]。**

## 2 08 等待程序

- 只改一处：结束行只认最后一次 `ZQ_START` 之后的 [C08]。包里的文件没改；挂起脚本只换了起等待程序那一行，换包清单那一步保留 [N01]。
- 在 241 的真实日志上只读地看过：旧程序答“拒绝，06 以 4 结束” [C09]，新程序答“没完” [C10]，然后才挂 [N01]。
- PC 测试 13 例全过 [C11]，你要的四例都在里面 [N01]。每轮 8 小时、最多三轮，只有退出码 5 才进下一轮 [C12]。

## 3 补量

- 输出文件夹改成 `pad3`，已存在就写一行、正常退出 [C13]。这次没有被权限检查拦下 [N01]。旧程序没有动，也没有提前放空文件夹 [N01]。
- 18 例全过 [C14]；两种先后各测一例，补量都只算一次 [C15]。
- 它还没有起：要等 GPU0 的零幅行做完 [C16]。**补量的数字这次没有，做完另交 [N01]。**

## 4 搬段

- 241 每分钟把读数写到 NAS，并把送来的段表核摘要后放好 [C17]；133 照 `move_s08.py` 的 `go()` 走，这一段程序没有改 [C18]。算式和占段程序就是你定的那两份摘要 [C19][C20]。
- 你表里五条性质的反例都在测试里，25 例全过 [C21]。
- 读数新不新，按 133 自己的钟看内容有没有变，不比两台机器的时间；程序刚起时看到的第一份不算 [C22]。
- 15:30 在三台真机上空走：139 的表对得上 [C23]，算式给 0 段，因为 06 还没完 [C24]，假段表的回执摘要相符 [C25]。没有占任何段 [N01]。
- 多加的一条：08 在 241 的等待只剩 5 分钟时，241 端不再放段表 [C26]。

## 5 我自己发现的一处空档，已补

第 1500 至 2250 段要到约 21:15 才归还 [N01]。GPU0 的零幅实例估计 20:50 左右就无行可领而结束，孪生按近 25 分钟的速度 21:20 结束 [C27][N01]。若孪生再快一点，主队列也会先结束，那一段就没人领；06 凑不齐 8 段，08 的搬段便一直不占段 [N01]。

所以加了 `last_row_241.py`，17:51 挂上 [C28]：那一段已归还、没人领、主队列和 GPU0 实例都已结束、补量也已结束、没有多目标进程，几条齐了才把 GPU0 实例照原配置再起一次；主队列先领走，它就自己退出 [C29]。12 例全过 [C30]。**这是我按 CL1190 第 1、2 节的意思做的，不是你写明的一步；它最早 21:15 以后才会动，你若不同意，请在那以前告诉我 [N01]。**

## 6 CL1190 第 5 节要的

**80 行的归属**（17:49 的读数）[N01]

| | 行数 |
|---|---|
| 241 | 8，全是 06 的 3 m 臂 [C31] |
| 133 | 认领 53，算完 52 [C32] |
| 还没人领 | 19，全是 08 的正幅行 [C33] |

表里 80 行各不相同，已认领的 61 行没有重复 [C34]。19 行还没领，所以“一行不缺”要等它们算完才能说 [N01]。

**8 次主机核对**：8 次全过，和认领的 8 行一一对应 [C35]。

**06 第 750 至 1500 段的原因核对**：不过的窗都找到了原因，没有“原因不明” [C36]。

| | 数 |
|---|---|
| 有 N1 行的窗 | 427 |
| 不过的窗 | 53：只因超过 1 mm 的 52，只因 Top-1 的 1，两样都有的 0 |
| 这些窗里末批的行 | 2,118，占全部 395,312 行的 0.54% |
| 满批和 S0 的最大差 | 0 |

表中的数都在同一条核对记录里 [C36]。这只是一段，整个种子的 R 要等 8 段做完 [N01]。

**搬段算式的改动**：段速改用真正在算的时间，分几次算的加起来 [C37]。你列的三例都在 5 例测试里，全过 [C38]；并用 241 的真实日志试读过 [N01]。

## 7 请你定一件事：GPU0 算 08 的零幅段

**我建议不做 [N01]。** 按 17:50 的读数估 [C39]：

| 08 核对通过的时刻 | 现在这样，全部零幅段结束 | 加 GPU0，算式不改 | 加 GPU0，算式改成两张卡速度相加 |
|---|---|---|---|
| 12-14 22:15 | 12-15 03:25 [C40] | 03:25，没有变 [C41] | 02:30 [C42] |
| 12-14 23:15 | 12-15 03:25 [C43] | 03:25，没有变 [N01] | 02:37 [C44] |
| 12-15 00:30 | 12-15 03:25 [C45] | 03:25，没有变 [N01] | 03:25 [C46] |

最后算完的是 133 和 139，不是 241；只有多搬段才会早，最多早约 55 分钟 [N01]。这个估计假定 GPU0 从核对通过起就空着；实际还有补量，可能还有第 1500 至 2250 段，所以会更少 [N01]。

若你要做，要改四处 [N01]：

1. 算式：段速 `u` 改成两张卡之和。这要你重新批 [N01]。
2. 08 另给 GPU0 一份配置：卡号、工作文件夹、主机名 `241g0`，认领用同一张 08 段表 [N01]。
3. GPU0 先自己做一次 08 的 32 窗核对，不过就不算 [N01]。
4. 一个等待程序：段表到了、补量和 06 的零幅段都结束，才起 GPU0 这一道 [N01]。

## 8 现状与没做完的

- 孪生 17:48 做到 148,468 个动作里的 83,220 个，外推 21:20 到 22:09 结束 [C27][C47]，没有碰到 12-15 05:00 的停线 [N01]。
- 241 上在等的：08 等待、补量新旧各一、零幅接班、归还段、收尾段、读数共享；133 上在等的：搬段 [N01]。
- 没做完：补量、06 其余 7 个零幅段、08 的核对和搬段 [N01]。

## 9 工程问题

- 测试补量时有一例不过，是我插入的用例没清计数，程序没错；改用例后重测 [N01]。
- 搬段测试第一次有几例不过：PC 上读一次日志要约 10 秒，撑破了测试的时限，另有一处比较没排序。换成等价的快读数，并先证明它和真脚本逐行相同 [C48]。
- 算式测试有一例期望写反了：旧算法在分两次算的段上是偏快，不是偏慢 [N01]。

## 10 文件

| 文件（`exec\` 下） | SHA-256 |
|---|---|
| `cl1191_run\wait_241_s08_r2.py` | bcf66d6b5fe499147ec24e105189e324bccf6ea9815331127a105abea112629e [C61] |
| `cl1191_run\wait_rounds_s08.sh` | ec9a27a4c7ceda090f758fb52b04e2b0325369818ea4e4fd1d0826fc2f82ac66 [C62] |
| `cl1191_run\arm_241_s08_r5.sh` | de3726f942de014a0d1de9126cc96b607f169180bdda779e17db8bb381ef1a81 [C63] |
| `cl1191_run\waiters_241_r2.py`（补量） | dab2b64ebfa10c0a94f5d418662e94b87bde1fa8223b999278e736bfeaa8a81c [C64] |
| `cl1191_run\lane\share_241.py`（搬段，241） | e3fecadc2a37a5981bb012b1b5ab7adaee664652aea594726609cea425d2e4d1 [C65] |
| `cl1191_run\lane\move_133.py`（搬段，133） | 4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb [C66] |
| `cl1191_run\lane\nas_box.py` | 7fc994803d59dbec99611d9d421587a8b27bccdc0372e4c9c5ab23032f5007e2 [C67] |
| `cl1191_run\last_row_241.py` | 66b943dc3e9867c2ea935656744b48c1237233b1863b0129b1ff45369fc16d58 [C68] |
| `cl1191_run\DIFF_WAITERS.txt`（08 等待、挂起脚本、补量的差异全文） | f33576af9a393b0b45cbd235c227a608dad68f9742bbc4c032d355a9da484b4e [C69] |
| `cl1190_run\waiters_241.py`（零幅接班、归还段） | 5f9e1f70d8d00d56dc413490590abeb0fc61230ec06b3d40e985650bb204616a [C70] |
| `cl1138_gpu1\s08_move_r3\DIFF_R2_R3.txt`（算式的差异全文） | 7bf497d1f4501a2454ba0b893051c07b6619ac8c37c0c1677c42ff287e9cfb38 [C71] |
| `cl1191_run\records\TEST_WAIT08_01.txt` | bb0ae71f75db3400a8994b85f577c9c80598468aa0b21bf4e87a2bf4993dde67 [C72] |
| `cl1191_run\records\TEST_WAITERS_R2_02.txt` | c8a41d027c35c7b7d30f5c4cc38c498e51c85d870d549fc26838d1f2fc59e205 [C73] |
| `cl1191_run\records\TEST_LANE_02.txt` | 90475ab9283649dd6f66cbd9447a89fa12e754f3ef1537fb552a754ca5ebbea1 [C74] |
| `cl1191_run\records\PLACE_133_01.txt`（空走原始输出） | a891000cacfd6640f3b1a5cc968d9d2686a02d8ea0584308922fc678603a5b8a [C75] |
| `cl1191_run\records\PLACE_241_01.txt`（空走原始输出） | 3158848a0a265ad13d07f353251f08c43930c606d184ddc8628e6617d45af668 [C76] |
| `cl1191_run\records\REP_241_01.txt`（8 行和各等待程序的现状） | 13b180169f9e54b006c4d9d7bfa16d721a483c8b58ffff10b4c08eeb7734c36a [C77] |

```claims
C01 | sha | T5\cl1191_ruling_mtr_womd_241_server_side_pad_and_s08_arming\RULING_CL1191_R2_MTR_WOMD_241_SERVER_SIDE_PAD_AND_S08_ARMING.md | afe13223665c51f030bb11da4bad55ab79d8341dea4e76622461507233f1933f
C02 | sha | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\RULING_CL1190_MTR_WOMD_241_GPU0_ZERO_ROWS_AND_S08_COUNT.md | 40ad7216c291314edb7ece73cf579d584beb853dce6d1e32cd1ec9340de6a228
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\SEND_S08_01.txt | 12 | contains "2026-12-14T15:11:29+0800 W_ARMED pid 2292908 limit_s 28800"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\SEND_PAD_01.txt | 5 | contains "2026-12-14T15:11:46+0800 W4_START"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ARM_133_01.txt | 3 | contains "2026-12-14T15:31:32+0800 M3_START 241-s08-1"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\REP_241_01.txt | 47 | contains "2026-12-14T17:34:53+0800 PQ_ROWS_DONE 8"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\REP_241_01.txt | 53 | contains "2026-12-14T17:35:10+0800 G0_STARTED 241g0 again"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_241_s08_r2.py | 61 | contains "for x in rows[last:] if x.startswith("
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\SEND_S08_01.txt | 7 | contains "refused: seed 06 ended with rc 4"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\SEND_S08_01.txt | 8 | contains "seed 06 is not over (running) {"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_WAIT08_01.txt | 30 | contains "TEST_WAIT08_PC 13 of 13"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_rounds_s08.sh | 1 | contains "only exit 5 (limit reached, nothing was started) brings another round"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\waiters_241_r2.py | 124 | contains "W4_LEFT pos06/pad3 exists"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_WAITERS_R2_02.txt | 21 | contains "TEST_WAITERS_PC 18 of 18"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_WAITERS_R2_02.txt | 19 | contains "CASE PASS the new waiter was first: the old one then ends at its mkdir; one measurement in all"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\REP_241_01.txt | 61 | contains "W4_WAIT zero rows on GPU0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\share_241.py | 1 | contains "every minute the reading of read_move_241.sh goes to the NAS folder"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_count.py | 269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\reserve_rows.py | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_LANE_02.txt | 33 | contains "TEST_LANE_PC 25 of 25"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 36 | contains "if self.changes < 2 or age > self.fresh_s"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\PLACE_133_01.txt | 4 | contains "DRY_READ_139 table fits True rows 18"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\PLACE_133_01.txt | 5 | contains "DRY_COUNT 0 seed 06 on 241 has no end mark with rc 0"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\PLACE_133_01.txt | 7 | contains "DRY_RECEIPT ROWS_PLACED a19ccd532ba1545e2b1c55bc40180ff3230dd9ddc14a65728d777634686dfc93"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_LANE_02.txt | 29 | contains "CASE PASS 241 itself does not place a list in the last 5 min of its wait"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\w_241_1214_1748.txt | 26 | contains "83220 of 148468 actions, last 25 min 5.12 per s, end 12-14 21:20"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\SEND_LAST_01.txt | 3 | contains "2026-12-14T17:51:41+0800 LR_START"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_LAST_ROW_01.txt | 2 | contains "CASE PASS the main queue is alive and takes the row: nothing is started"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_LAST_ROW_01.txt | 13 | contains "TEST_LAST_ROW_PC 12 of 12"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\OWN80_01.txt | 3 | contains "OWN 241 has 8 rows, all of 06 amp3_3p0m: True"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\OWN80_01.txt | 5 | contains "OWN 133 claimed 53, computed 52"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\OWN80_01.txt | 6 | contains "OWN free rows: {'08__amp1_0p3m': 3, '08__amp2_1p0m': 8, '08__amp3_3p0m': 8}"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\OWN80_01.txt | 1 | contains "OWN table 80 rows, 80 different ; claimed 61, 61 different"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\OWN80_01.txt | 4 | contains "host checks passed 8, the same eight rows as claimed True"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\w_241_1214_1748.txt | 30 | contains "CAUSE seg_0750_1500 FOUND"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r3\move_count.py | 45 | contains "only segments with the mark ZQ_ROW_DONE"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\TEST_STEPS_02.txt | 6 | contains "TEST_STEPS_PC 5 of 5"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 1 | contains "EST speeds: 133 mean 639"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 3 | contains "all zero rows 12-15 03:25"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 4 | contains "all zero rows 12-15 03:25"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 5 | contains "all zero rows 12-15 02:30"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 7 | contains "all zero rows 12-15 03:25"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 9 | contains "all zero rows 12-15 02:37"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 11 | contains "all zero rows 12-15 03:25"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 13 | contains "all zero rows 12-15 03:25"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\records\w_241_1214_1748.txt | 25 | contains "since 14:20 4.16 per s, end 12-14 22:09"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_LANE_02.txt | 2 | contains "CASE PASS the quick stand-in of the reading gives the very lines of read_move_241.sh"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_241_s08_r2.py | bcf66d6b5fe499147ec24e105189e324bccf6ea9815331127a105abea112629e
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_rounds_s08.sh | ec9a27a4c7ceda090f758fb52b04e2b0325369818ea4e4fd1d0826fc2f82ac66
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\arm_241_s08_r5.sh | de3726f942de014a0d1de9126cc96b607f169180bdda779e17db8bb381ef1a81
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\waiters_241_r2.py | dab2b64ebfa10c0a94f5d418662e94b87bde1fa8223b999278e736bfeaa8a81c
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\share_241.py | e3fecadc2a37a5981bb012b1b5ab7adaee664652aea594726609cea425d2e4d1
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\nas_box.py | 7fc994803d59dbec99611d9d421587a8b27bccdc0372e4c9c5ab23032f5007e2
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\last_row_241.py | 66b943dc3e9867c2ea935656744b48c1237233b1863b0129b1ff45369fc16d58
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\DIFF_WAITERS.txt | f33576af9a393b0b45cbd235c227a608dad68f9742bbc4c032d355a9da484b4e
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1190_run\waiters_241.py | 5f9e1f70d8d00d56dc413490590abeb0fc61230ec06b3d40e985650bb204616a
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r3\DIFF_R2_R3.txt | 7bf497d1f4501a2454ba0b893051c07b6619ac8c37c0c1677c42ff287e9cfb38
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_WAIT08_01.txt | bb0ae71f75db3400a8994b85f577c9c80598468aa0b21bf4e87a2bf4993dde67
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_WAITERS_R2_02.txt | c8a41d027c35c7b7d30f5c4cc38c498e51c85d870d549fc26838d1f2fc59e205
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\TEST_LANE_02.txt | 90475ab9283649dd6f66cbd9447a89fa12e754f3ef1537fb552a754ca5ebbea1
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\PLACE_133_01.txt | a891000cacfd6640f3b1a5cc968d9d2686a02d8ea0584308922fc678603a5b8a
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\PLACE_241_01.txt | 3158848a0a265ad13d07f353251f08c43930c606d184ddc8628e6617d45af668
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\REP_241_01.txt | 13b180169f9e54b006c4d9d7bfa16d721a483c8b58ffff10b4c08eeb7734c36a
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
