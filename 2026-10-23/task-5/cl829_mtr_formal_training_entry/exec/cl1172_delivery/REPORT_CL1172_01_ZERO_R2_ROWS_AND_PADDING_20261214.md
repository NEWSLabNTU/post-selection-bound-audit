# CL1172 回报一：133 已重开；零幅新程序和 06 正幅搬行工具都测完了，请按摘要批；补满 128 行的材料附上

Tier 1 - 若写错，零幅 R 的记录或 06 的 8 行会放错位置；恢复途径：产物都在、可重做，没有读标签 [N01]。
Action: none

写于 2026-12-14 13:06，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：CL1172 [C01]。没有读标签、没有打分、没有删任何东西、没有动别人的进程、没有重算已算的正幅行 [N01]。

## 1 请批两件，另有一件供你定

1. **零幅新程序（第 2 节）。** 请准我装到 241（06、08 两个包）、139、133；装好后在 241 把 `STOP_ALL` 改名，从停下的第 750 至 1500 段接着算 [N01]。改名不是删除，原文件内容保留 [N01]。08 搬段的三个修订文件一并请批，算式没改 [N01]。
2. **06 的 8 行正幅噪声搬到 241 GPU0（第 4 节）。** 本卡的 32 窗核对已过。请准我起这 8 行 [N01]。**这一步要在 139 的认领表里写 8 个小文件，CL1172 的访问块没有列这个写权，请一并写明** [N01]。
3. **补满 128 行的材料（第 3 节）** 已测完，供你和负责人定，我没有执行这条路 [N01]。

## 2 零幅程序

**改了什么。** 两个文件：算的程序 `zero_share.py`，和事后核验的程序 `verify_zero_seg.py`。比较的算法、阈值、分批没有动 [N01]。

- 停法：V 不过或 Top-1 变了，当场停 [C02]。R 的其他结果每窗照记，接着算 [N01]。
- R 的“过”只看登记的两条：6 个模态 ≤ 1e-3 m，Top-1 相同 [C03]。64 条全部只记录 [C04]。
- 每窗新增：末批行数、6 个模态最大差、是否超过 1e-4、是否超过 1e-3、Top-1 是否相同、概率最大差 [C05]。
- 核验程序从存下的文件重新算一遍，写 `R_WINDOWS.jsonl`，每窗一行；R 有一窗不过，该段就记 `NOT_PASSED` [C06]。我另加了一列：满批（128 行）与 S0 的最大差，用来分清差是不是只出在末批 [N01]。
- 汇总程序 `sum_zero_r2.py`：按种子一张、按主机一张 [C07]。

**测试（PC，合成输入、替身模型）** [N01]：

| 测什么 | 结果 |
|---|---|
| 两个程序与汇总，含末批偏 2 mm、Top-1 变、V 差一位 | 40 例全过 [C08] |
| 旧程序停下后换上新程序，从同一个文件夹接着算 | 6 例全过 [C09] |
| 安装脚本与续跑脚本，含重复安装、实例还活着时拒绝 | 10 例全过 [C10] |

停在第 760 号窗口的那次，按登记其实过线（6 个模态 0.991 mm），是我多查的 64 条全部触发的 [C11]。已算的 11 个窗口留着，不重算 [N01]。

**批了以后的顺序** [N01]：装 241 → `STOP_ALL` 改名 → GPU1 上原来那个实例接着算 → 装 139、133（那边的零幅行在等 80 行，不会受影响）。GPU0 上我暂停的那个实例占着 06 的第 0 至 750 段；它约 17:23 会自己到时退出，之后我把这一段的认领改放到一边，由 GPU1 算 [N01]。

## 3 补满 128 行的材料

在 241 上用真实模型、06 的输入做的，每隔 29 窗抽一窗，共 202 窗，其中 106 窗有 N1 行 [C40]。没有读标签 [N01]。

**你问的三条：**

| 问 | 答 |
|---|---|
| 补到 128 行后，零幅是否与 S0 逐位相同 | S0 自己是在 128 行的批里算的窗口：97 窗全部逐位相同 [C41]。S0 自己在小批里算的 9 窗：1 窗相同，最大差 1.57 mm [C42] |
| 正幅行补满后，输出是否只由该行自己决定 | 是。四条臂 424 个末批、26,904 行，换同批的其他行、换位置，都逐位不变 [C43]。满批倒着排，93 批也都不变 [C44] |
| 要重算多少 | 见下表 [N01] |

**补法要分两种窗口。** 差别来自 S0 和 N1 行一个在大批、一个在小批 [N01]。按下面这条规则，样本里 106 窗的零幅轨迹全部与 S0 相同 [C45][C46]：

- S0 那批不少于 96 行的窗口：末批补满到 128 行。98 窗全同 [C45]。
- S0 那批少于 96 行的窗口（1 或 2 个候选）：不补，照现在的登记。8 窗轨迹全同，概率最大差 6e-7 [C46]。这 8 窗如果也补，有 5 窗反而会偏，最大 1.57 mm [C55]。

**已存的正幅末批与补满后的差：** 424 批里 211 批超过 1 mm，最大 10.9 mm；26,904 行里 Top-1 变 1 行，保留的 6 个模态或其次序变 33 行 [C43]。这只说明量级，对结论有没有影响我没有判断 [N01]。

**同样的毛病不限于 N1。** 正式账本和 N2 的动作列表也有小末批 [N01]。动作多于 128 个的 97 窗里，正式账本 51 批超过 1 mm，最大 5.2 mm，Top-1 变 1 行 [C47]；N2 49 批，最大 6.2 mm [C48]。也就是说，只补 N1，正式增益里这一份差还在 [N01]。

**要重算的量（06 的清单数出来的；07、08 窗口相同）：**

| 哪一份 | 末批 | 行 | 卡时（每秒 640 至 320 行） |
|---|---|---|---|
| N1 或 N1b 一条臂、一颗种子 | 3,245 | 212,076 | 0.18 至 0.36 [C49] |
| 全部正幅 N1、N1b（四个幅度、三颗种子） | 77,880 | 5,089,824 | 4.3 至 8.7 [C50] |
| 零幅 N1（三颗种子） | 9,735 | 636,228 | 0.5 至 1.1 [C51] |
| N2 0.01 m（三颗种子，按全部窗口算的上限） | 17,463 | 791,622 | 1.0 至 1.9 [C52] |
| 正式动作列表（三颗种子，按全部窗口算的上限） | 17,463 | 791,622 | 1.0 至 1.9 [C53] |

卡时是前向的推算，不含读窗口、写盘和核验；程序和登记修订都还没写 [N01]。

**一处例外：** 动作列表里有 2 个窗口（都是 2 个动作、没有 N1 行），S0 那一行在 128 行的批里仍会随同批的其他行变，最大 4.2 mm，Top-1 不变；同一批重算两次，数相同 [C54]。我猜与同批里有效车辆的总数有关，没有查实 [N01]。N1 行不增减车辆，样本里没有出现 [C43]。

**我的建议：** 这一步先不动登记，等三颗种子的 R 数字齐了一起定 [N01]。如果走补满，用上面分两种窗口的规则，不要一律补到 128 [N01]。

## 4 06 的 8 行正幅噪声搬到 241 GPU0

- **本卡核对已过。** 12:21 在 GPU0 上做完 32 窗零幅核对：11,603 个动作逐位相同 [C12]。
- **搬哪 8 行：** 06 的 3.0 m 整组，也就是认领表里 06 最后 8 个空行 [C13]。
- **怎么不重复：** 在 139 的认领表里用它自己的锁先占下这 8 行；其中任何一行已被认领，或 06 剩下的空行不足 2 个，就拒绝、什么也不写 [C14]。在 241 上用表的副本试过：锁住时会等，133、139、241 三方抢，80 行没有重号 [C15]。
- **怎么算：** 用算正幅行的同一个程序 `noise_share.py`，字节不变 [C16]。一个进程；空闲不足 12,288 MiB 不开 [C17]。每行开算前再核一次本卡 [C18]。
- **怎么让位：** 看到多物体 WOMD 的进程，就在下一个窗口停下，等它走了接着算 [C19]。今天已经碰到一次：12:13 它的彩排在卡上，我的核对等到 12:19 才开始 [C20][C21]。它的正式运行 12:36 起跑，现在占着 GPU0 [C56]；批了以后我的程序会先排队，等它结束才开算 [N01]。等满 6 小时还不让开，就停下报你 [C22]；没开始的行可以还回认领表 [C23]。
- **批得晚会怎样：** 133 大约每 18 分钟认领一行。过了约 15:10，这 8 行以外的空行不足 2 个，占行脚本会拒绝；那时我按剩下的行数改小，再报摘要 [N01]。
- **写哪里：** 241 的 `/home`，约 100 GB [N01]。落 NAS 另报清单 [N01]。
- **测试：** 驱动与占行程序 17 例全过 [C24]；两个启动脚本 8 例全过 [C25]。

我原想在本卡上再重算几窗已算的正幅行做比对。CL1172 不放行重做正幅行，所以关掉了，没有跑 [N01]。

## 5 各机现状

| 机 | 现状 |
|---|---|
| 133 | 11:55 重开 [C26]，没有告警。第一段 671 行每秒，1,124 秒里写 NAS 等了 1.6 秒 [C27]；12:49 完的一段 666 行每秒 [C57]。80 行已认领 39 行 [C58]。12:22 空闲 25,370 MiB [C28] |
| 241 GPU1 | 06 的 32 窗证书核验 11:59 完，全部通过 [C29]。证书孪生 11:59 开始，13:04 算了 12,512 个动作，共 148,468 个 [C30]；照最近 8 分钟的速度，今晚 20:14 完 [C37]，比我原来估的 18 至 19 点晚 [N01] |
| 241 GPU0 | 核对已过 [C12]。多物体 WOMD 正式运行在卡上 [C56]，我没有程序在这张卡上 [N01] |
| 139 | 在算自己的行，没有告警；12:56 完的一段 300 行每秒 [C31]。它还没认领共享的行 [C32] |

**80 行算完的时刻（推算，不是实测）** [N01]：

| | 不搬 | 搬 8 行到 241 |
|---|---|---|
| 133 每秒 660、139 每秒 340、241 每秒 350，13:30 起 | 12-14 23:14 [C33] | 21:26 [C33] |
| 133 每秒 600、139 每秒 300、241 每秒 200，14:30 起 | 12-15 00:16 [C34] | 12-14 22:52 [C34] |

上一份估计（12-14 22:25 至 12-15 03:24）由这张表代替 [N01]。241 的速度没有实测，是假设值 [N01]。

**我拖慢了孪生：** 补满测量和孪生同在 GPU1，42 分钟里孪生每秒 2.70 个动作 [C38]，测完后回到 5.27 [C39]。大约晚了 20 分钟 [N01]。

## 6 文件与摘要

**第 1 节第 1 条要批的：**

| 文件（`exec\` 下） | SHA-256 |
|---|---|
| `cl1172_r_full\v2\zero_share.py` | cf486210e620c630326924cb91eb7edaab33815d9a5486c3922da9374b52305a [C61] |
| `cl1172_r_full\v2\verify_zero_seg.py` | ab892f4d6bc999bdf43e04df90865a83d16e4ec513f77a6cc6bc2fd077c69602 [C62] |
| `cl1172_r_full\v2\sum_zero_r2.py`（只在 PC 用） | 942c936f4d5f840e444ca92f530ffb86b6aed252c6825e7efaa6a9b96ad51da6 [C63] |
| `cl1172_r_full\install\install_r3.sh` | 512215a8ea1494605fd0df238354a182c1ea33ae1b3c8a96646042205b479a69 [C64] |
| `cl1172_r_full\install\resume_241_r3.sh` | 0c9f3f75c60d3ae6bd35a6a0e5d9f995c1a277dda8c62e4be44a12f857a588d6 [C65] |
| `cl1172_r_full\install\arm_241_s08_r3.sh` | fb80846a47a842da241afa6e98844f4879f5f63df58f2c2c3daf75d6ed0b0558 [C66] |
| `cl1138_gpu1\s08_move_r2\move_count.py` | caac17a5e900cf6a0912b70e634709d24fcf1e244ea19189bc9d7e4fdcb5a0f0 [C67] |
| `cl1138_gpu1\s08_move_r2\read_move_241.sh` | a8eba85c8e4f5fddbd5c0443ac394388eae89be77fbc27ea1ab6f136b08ffedf [C68] |
| `cl1138_gpu1\s08_move_r2\drive_s08.py` | 2630c156d74faf8057f1dda10168bd8fd9b74aaee9035a6fdb0df004a91f72fc [C69] |

差异全文：`cl1172_r_full\v2\DIFF_zero_share.txt`、`DIFF_verify_zero_seg.txt` [N01]。08 的三个文件改成读 241 的三个日志，24 例和 9 例全过 [C35][C36]；08 搬段照 CL1163 的条件做 [N01]。

**第 1 节第 2 条要批的：**

| 文件（`exec\cl1172_pos06\` 下） | SHA-256 |
|---|---|
| `send_reserve_139.sh`（在 139 占 8 行） | 8e04f167fcc966dc534544ea017af6e8c9663ba5897703555cdd801a4fafbb7f [C70] |
| `start_rows_241.sh`（在 241 起这 8 行） | 8ed672c0ff703e5268cc69c7dd36b9a210fc2b3cac7b7b0ded0bb6e9bfa07c83 [C71] |
| `reserve_06.py`（占行程序；还行时也用它） | 3a09cce60815b15c545aa4f58faa16174bf5a028c12c6181ce76b6ded71f8e21 [C72] |
| `pos_queue.py`（驱动，已在 241） | 6aec53f79a7b835ff832adced57540af8fccf2e82b07c8478530e4169edb38ea [C73] |
| `build_02\pos06\PACKAGE_SHA256.txt`（241 上整包的清单） | 49176b4c3b4512f0fc56692d133374cf7a3cecfc1fe1c41e0fc61df0ec9352af [C74] |

**材料：**

| 文件 | SHA-256 |
|---|---|
| `cl1172_pad\pad_tail.py`（测量程序，已跑） | e23889ea77ec49b40cc6bf34c06c16716c893548bc2bc2832a566069b004ab20 [C75] |
| `cl1172_pad\records\PAD_241_01.txt`（逐窗原文） | cde9735b319183b90bb52caad728812c516fce70b128cf74a5e33507a24f9805 [C76] |
| `cl1172_pad\pad_two.py`（2 个例外窗口的补测，已跑） | 097dca25a0ea8e8277a3d1df5723e1cdc830745426350ef30ed573e19c97e5ad [C77] |
| `cl1172_pad\records\SUM_PAD_01.txt`（汇总一） | 7146c45e47938fdf67fd7da05401c498801c4ba909fb57916d43e45180d3bd88 [C78] |
| `cl1172_pad\records\SUM_PAD_02.txt`（汇总二） | 4d7d608fa9099c687d88d52a9c408abe08ff47635e2f8b22ce14809fa4165568 [C79] |

**我自己修的工程问题** [N01]：三处测试写错的期望或路径（改测试，另存新名，旧输出保留）；测量程序改到 GPU1 上跑，因为 GPU0 当时被多物体 WOMD 的彩排占着；核验程序补了“旧回执里没有主机名”的情形。

```claims
C01 | sha | T5\cl1172_ruling_mtr_womd_zero_r_batch_size_and_133_restart\RULING_CL1172_MTR_WOMD_ZERO_R_AND_133_RESTART_BY_SHA.md | 8532ad53510cbe345063a4e275798e3177f78bc10943500a262ed2d6ee0b00ce
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | 10 | contains "A window that fails V, or whose Top-1 differs in R, is written and then the program ends with exit 4 (CL1172)"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | 11 | contains "R passes a window when Top-1 is the same and the six returned modes differ by <= 1e-3 m (registration addendum 01)"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | 12 | contains "the 64 queries are recorded only."
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | 92 | contains "res.update({"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | 9 | contains "a window above it does"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\sum_zero_r2.py | 1 | contains "host"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records\TEST_ZERO_R2_PC_02.txt | 41 | contains "TEST_ZERO_R2_PC ALL_PASS 40 of 40"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records\TEST_RESUME_PC_02.txt | 65 | contains "TEST_RESUME_PC ALL_PASS 6 of 6"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records\TEST_INSTALL_PC_01.txt | 19 | contains "TEST_INSTALL_PC 10 of 10"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 9 | contains "STOPPED segment: ordinal 760, rows 1054, rows above 1e-4 m 30, six modes 0.000991 m, all 64 0.009981 m, Top-1 differs 0 ; V PASS"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_PAD2_01.txt | 9 | contains "PQ_CHECK_PASS c4bab3d625719a490bcb382b0263b9ae1bcd5833bd751c28515e1a52d8282250 32 windows, no positive row computed"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_139_01.txt | 71 | contains "ROW 06 amp3_3p0m seg_3000_3750 free"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\send_reserve_139.sh | 3 | contains "refuses when one of the eight is taken already or fewer than two other rows of seed 06 would stay free"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7760_10.4.42.241\stdout.txt | 7 | contains "REH_RACE lines 48 claimed 36 distinct 36 none_left 12 files 80 of_241 8"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\PACKAGE_SHA256.txt | 1 | contains "a6ec922a1995c5ce64318f355ceb9906b76c2dfda31c7809f3716384f09d6e5b  noise_share.py"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 8 | contains "the card rule (two readings with >= 12288 MiB free"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 8 | contains "before every row: CHECK_PASS.json, host_check.py again"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 37 | contains "PQ_YIELD the multi-object WOMD run is on this host, stopping at the next window"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_PAD2_01.txt | 4 | contains "ZQ_CARD waiting, free 17693 MiB, DenseTNT True"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_PAD2_01.txt | 5 | contains "2026-12-14T12:19:50+0800 ZQ_STEP 06_zero32 log 06_zero32_01.log"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\build_02\pos06\pkg\CONFIG_POS06.json | 2 | contains "card_wait_max_s"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 5 | contains "give_back"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\TEST_POS_PC_03.txt | 104 | contains "TEST_POS_PC ALL_PASS 17 of 17"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\TEST_START_PC_01.txt | 13 | contains "TEST_START_PC 8 of 8"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh133_KEEP_START_01.txt | 7 | contains "2026-12-14T11:55:42+08:00 KEEP_START round 1"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_133_01.txt | 7 | contains "loop_seconds: 1123.9721357850358 rows_per_s: 671.0949284104507 write_drain_s: 1.544018401997164 write_wait_s: 0.029746652231551707"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_133_01.txt | 13 | contains "6742 MiB, 25370 MiB, 73 %"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_MOVE_PC_R2_01.txt | 25 | contains "TEST_MOVE_PC ALL_PASS 24 of 24"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_LANES_PC_01.txt | 10 | contains "TEST_LANES_PC ALL_PASS 9 of 9"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7743_10.4.42.241\stdout.txt | 21 | contains "windows 32 pass 32"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 2 | contains "TWIN windows 492 of 5858, actions 12512 of 148468, 65.3 min"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 7 | contains "TWIN_END at the rate of the last 8 min: 12-14 20:14"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 5 | contains "TWIN_RATE during the padding measurement: 6824 actions, 2.70 per s"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_03.txt | 6 | contains "TWIN_RATE last 8 min: 2531 actions, 5.27 per s"
C56 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\LOOK_241_02.txt | 20 | contains "cl1005_multiobj/womd/formal_launch/20261214T12"
C57 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_133_1214_1302.txt | 59 | contains "SQ_COMPUTED shared 06 amp1_0p3m seg_4500_5250 loop_seconds: 1077.3654997730628 rows_per_s: 666.0005357059794"
C58 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_133_1214_1302.txt | 60 | contains "SQ_CLAIMED 39 06 amp1_0p3m seg_3750_4500"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_139_1214_1302.txt | 59 | contains "SQ_COMPUTED own 07 reg_0p1m seg_1500_2250 loop_seconds: 4029.198438880965 rows_per_s: 299.99937167048785"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\READ_139_01.txt | 12 | contains "CLAIMS 37 by 139 0 by 133 37 by 241 0"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\PLAN_ROWS_R4_01.txt | 1 | contains "PLAN_R4 133 660 139 340 241 350 rows/s from 13:30: without 241 12-14 23:14; best 11 rows 12-14 20:47; 7 rows 12-14 21:52; 8 rows 12-14 21:26"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\PLAN_ROWS_R4_01.txt | 3 | contains "PLAN_R4 133 600 139 300 241 200 rows/s from 14:30: without 241 12-15 00:16; best 7 rows 12-14 22:49; 7 rows 12-14 22:49; 8 rows 12-14 22:52"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 1 | contains "PAD_ZERO windows with N1 rows 106, sampled windows 202"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 2 | contains "PAD_ZERO first formal batch of 128: 128 zero rows equal S0 bit for bit in 97 of 97 windows"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 3 | contains "PAD_ZERO first formal batch below 128: equal in 1 of 9 windows, sizes [63, 94, 125], largest six modes 0.0015697479248046875 m"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 6 | contains "PAD_POS_ALL last batches 424, rows 26904: row depends on itself alone at 128 in 424 of 424 batches; stored against filled: six modes largest 0.010872 m, batches above 1e-3 m 211, above 1e-4 m 245, rows with another Top-1 1, rows with other kept modes 33"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 5 | contains "PAD_FULL reversed order of a full batch: 93 of 93 batches with all 128 rows the same bit for bit"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 1 | contains "RULE first formal batch of at least 96 rows, filled to 128: trajectories of the zero rows equal to S0 in 98 of 98 windows"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 2 | contains "RULE first formal batch below 96 rows, left as registered: trajectories equal to S0 in 8 of 8 windows, largest probability difference 6.0e-07"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 3 | contains "LONG_LIST formal: windows of more than 128 actions 97, rows 6068, stored against filled: batches above 1e-3 m 51, largest six modes 0.005203 m, rows with another Top-1 1"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 4 | contains "LONG_LIST n2: windows of more than 128 actions 97, rows 6068, stored against filled: batches above 1e-3 m 49, largest six modes 0.006157 m, rows with another Top-1 0"
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 16 | contains "PAD_COST one arm of N1 or N1b of one seed: last batches 3245, rows to replace 212076, rows forwarded with the fill 415360, card hours 0.18 to 0.36"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 17 | contains "PAD_COST the eight positive N1 and N1b arms of three seeds: last batches 77880, rows to replace 5089824, rows forwarded with the fill 9968640, card hours 4.33 to 8.65"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 18 | contains "PAD_COST the zero arm N1 of three seeds: last batches 9735, rows to replace 636228, rows forwarded with the fill 1246080, card hours 0.54 to 1.08"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 19 | contains "PAD_COST the N2 0.01 m arm of three seeds: last batches 17463, rows to replace 791622, rows forwarded with the fill 2235264, card hours 0.97 to 1.94"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 20 | contains "PAD_COST the formal action list of three seeds: last batches 17463, rows to replace 791622, rows forwarded with the fill 2235264, card hours 0.97 to 1.94"
C54 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 6 | contains "TWO rows 8, not the same with other companions 2, all of them the unchanged scene S0: True, largest six modes 0.004250 m, Top-1 differs 0 ; position in the batch matters in 0 ; the same batch twice gives the same in 8 of 8"
C55 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_03.txt | 1 | contains "LOW 8 windows with N1 rows and a first formal batch below 96 rows: filled to 128 the six modes would differ from S0 in 5, by up to 0.001570 m"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\zero_share.py | cf486210e620c630326924cb91eb7edaab33815d9a5486c3922da9374b52305a
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\verify_zero_seg.py | ab892f4d6bc999bdf43e04df90865a83d16e4ec513f77a6cc6bc2fd077c69602
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v2\sum_zero_r2.py | 942c936f4d5f840e444ca92f530ffb86b6aed252c6825e7efaa6a9b96ad51da6
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\install_r3.sh | 512215a8ea1494605fd0df238354a182c1ea33ae1b3c8a96646042205b479a69
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\resume_241_r3.sh | 0c9f3f75c60d3ae6bd35a6a0e5d9f995c1a277dda8c62e4be44a12f857a588d6
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install\arm_241_s08_r3.sh | fb80846a47a842da241afa6e98844f4879f5f63df58f2c2c3daf75d6ed0b0558
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\move_count.py | caac17a5e900cf6a0912b70e634709d24fcf1e244ea19189bc9d7e4fdcb5a0f0
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\read_move_241.sh | a8eba85c8e4f5fddbd5c0443ac394388eae89be77fbc27ea1ab6f136b08ffedf
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\drive_s08.py | 2630c156d74faf8057f1dda10168bd8fd9b74aaee9035a6fdb0df004a91f72fc
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\send_reserve_139.sh | 8e04f167fcc966dc534544ea017af6e8c9663ba5897703555cdd801a4fafbb7f
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\start_rows_241.sh | 8ed672c0ff703e5268cc69c7dd36b9a210fc2b3cac7b7b0ded0bb6e9bfa07c83
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\reserve_06.py | 3a09cce60815b15c545aa4f58faa16174bf5a028c12c6181ce76b6ded71f8e21
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\pos_queue.py | 6aec53f79a7b835ff832adced57540af8fccf2e82b07c8478530e4169edb38ea
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\build_02\pos06\PACKAGE_SHA256.txt | 49176b4c3b4512f0fc56692d133374cf7a3cecfc1fe1c41e0fc61df0ec9352af
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_tail.py | e23889ea77ec49b40cc6bf34c06c16716c893548bc2bc2832a566069b004ab20
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\PAD_241_01.txt | cde9735b319183b90bb52caad728812c516fce70b128cf74a5e33507a24f9805
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_two.py | 097dca25a0ea8e8277a3d1df5723e1cdc830745426350ef30ed573e19c97e5ad
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_01.txt | 7146c45e47938fdf67fd7da05401c498801c4ba909fb57916d43e45180d3bd88
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\records\SUM_PAD_02.txt | 4d7d608fa9099c687d88d52a9c408abe08ff47635e2f8b22ce14809fa4165568
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
