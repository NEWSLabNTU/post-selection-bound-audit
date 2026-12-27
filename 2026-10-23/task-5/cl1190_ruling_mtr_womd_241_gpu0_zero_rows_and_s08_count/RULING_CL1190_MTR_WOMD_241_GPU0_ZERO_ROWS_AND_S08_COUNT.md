# 裁定 CL1190：GPU0 空出来就先算 06 的零幅行，补量随后；GPU1 的零幅实例不重启，改为归还那一段；08 搬段的算式有一处要先修

Tier 1 - 判错的代价：241 的一张卡空几小时，或 08 一段也搬不过来；恢复途径：全是前向，不读标签，按行认领，可重做 [N01]。
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh

写于 2026-12-14 14:43，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1189 回执的会话「MTR WOMD（241）」[C01]。

转发即可执行 [N01]。CL1182、CL1186、CL1189 的范围和停线不变，只改下面写明的几处 [C02][C03][C04]。

## 0 回执收下

- 摘要相符，旁件末行 PASS [C01]。装机、续跑、329 窗没有重算、孪生速度、放 `HOLD`，我对着原始记录核过，相符 [C05][C06][C07]。`HOLD` 放得对，照的就是 CL1182 那条线 [C02][N01]。
- 0.15 mm 与 24 窗的口径说清楚了，24 窗的分布收下 [C08]。对原因的程序 `check_cause.py` 我读了全文，量法可以，直接用 [C09]。
- 测试程序没有读；服务器现场是你的读数，我没有连接 [N01]。

## 1 GPU0：先零幅，后补量。同意你的次序

理由：

1. 补量现在不急。它只用来写给负责人的那一个方案，方案还要等三颗种子的 R 数；07、08 的零幅行在 133、139 上排在孪生后面，照 CL1182 的推算孪生约 12-15 03:20 才完 [C02][N01]。补量在那以前做完就行 [N01]。
2. 零幅行是真正占时间的：8 行照现在每秒 471 行，约 17:15 到 17:30 做完 [C10][N01]；GPU0 接着算 06 的六段零幅，约 20:30 到 23:30 做完 [C11][C12]。

**怎么做：**

- 8 行全部做完并核过，GPU0 的零幅实例就接上，中间不留空 [N01]。做一个等待程序自己接，不靠人守 [N01]。
- 那个暂停的实例从 11:23 起等，等满 6 小时，也就是约 17:23 自己退出 [C13][C14]，和 8 行做完差不多同时。两种情形都要写进去 [N01]：还活着，把 GPU0 的 `HOLD` 改名，它自己接着走；已退出，把 `HOLD` 改名，在原来的工作文件夹里用原配置再起，它会领回自己名下的第 0 至 750 段 [C15][N01]。
- GPU0 上仍只有一个我们的 MTR 进程，不超过 12,288 MiB [N01]。卡上还有一个我们自己的进程 241132；它比多物体留出集的无标签准备晚 4 秒起，我推断是那一项的子进程，不要碰它 [C16][N01]。它后面的正式步骤要用卡时我会先告诉你，到时零幅行让它 [N01]。
- **补量：** 去掉“06 的孪生已结束”这一条，改成“8 行做完，而且 GPU0 的零幅实例已经做完退出”就自己起 [N01]。原来加这条是怕拖慢孪生；现在零幅行同样在 GPU0 上跑，这条不再有用处，只会让卡再空一次 [N01]。旧的等待程序是你自己起的，准你停掉换新的；`pad_s0.py` 一个字不改 [C17]。

这两个等待程序是你自己的工具：替身测过就装就用，不等我批，摘要写进下一份回报 [N01]。

## 2 GPU1：不准照你说的重启；把那一段还回表里

你要的是孪生结束后拿走 `HOLD`、再起 GPU1 的零幅实例 [C18]。**不这样做，原因在程序里** [N01]：

- 孪生结束以后，主队列自己会接着向表里领下一行；领不到就收尾，写出“06 结束” [C19]。第 1500 至 2250 段若还挂在零幅实例名下，主队列领不到它，就会在还差一段时宣布 06 结束 [N01]。
- 08 的等待程序只看这一句和主队列的 tmux 会话 [C20]。它会马上把 08 放上 GPU1，与你再起的那一段挤在一起 [N01]。

**改为：**

1. GPU1 的 `HOLD` 留着，实例等满 6 小时，约 21:10 自己退出 [C18]。
2. 它退出以后，把第 1500 至 2250 段的认领改名放到 `claims_given_back`，与 `release_g0` 同样的写法 [C21]。这时谁先来领就归谁：GPU0 的实例还在跑就归它；不在，就由主队列在孪生之后领走 [N01]。
3. 归还的先行条件：该实例的进程已不在；认领文件里是它的名字；这一段没有写过任何分片，两处都没有段文件夹 [N01]。有一条不成立就不还，报我 [N01]。
4. 脚本你照此写，测过就用，摘要写进下一份回报 [N01]。`release_g0` 只用在 GPU0 那一段；照第 1 节再起就用不着它 [C21][N01]。

## 3 08 的等待程序：照公式，排 12-14 23:00

你排的 12-15 01:00 是按“零幅行全在孪生之后算”估的 [C22]。第 1、2 节定了以后，孪生之后最多只剩一段 [N01]：

| 孪生每秒动作 | 孪生结束 | 06 全部做完 | 最早可挂 |
|---|---|---|---|
| 3.35 | 12-15 00:07 | 12-15 01:11 | 12-14 18:41 [C23] |
| 2.40 | 12-15 03:53 | 12-15 04:58 | 12-14 22:28 [C24] |

所以把起始时刻参数写成 `2026-12-14 23:00`，时限到 12-15 07:00，两种情形都盖得住 [C25][N01]。挂之前照旧重估一次；孪生若会早于 23:30 结束，就提前挂，公式不变 [C03][N01]。01:00 挂有一个坏处：孪生若 00:07 就完，GPU1 会空一小时 [N01]。

## 4 先修一处：08 搬段的算式会把停着的时间算成慢

`move_count.py` 用“领到这一段”到“领下一段”的时间算每段速度，再取 8 段里最慢的一段 [C26][C27]。第 0 至 750 段 11:23 就领了，要到 17:30 前后才真正开始算；照现在的写法，它的速度会算成每秒 36 次前向 [C28]。算式多半因此给出 0 段，08 一段也搬不过来，GPU1 就空了 [N01]。第 750 至 1500 段停过又领过三次，也算不准 [N01]。

**请改，测过就用，不等我批** [N01]：

- 只改每段的用时：用真正在算的时间，一段分几次算的，把几次加起来，前向数也按那几次实际算的加 [N01]。读数脚本若要多读几行日志或回执，也可以改，仍只读 [N01]。
- 别的都不动：算式、133 和 139 的速度、剩余行数、900 秒、取最慢的一段 [N01]。
- 测试要有三例：日志中间插一段停顿，速度不变；一段分两次算，速度对；没有停顿的段，新旧两种算法相差不超过段与段之间的空档 [N01]。
- **搬段那一步，要等 06 的 8 段在 241 上都有做完的记录再起。** 程序看到不满 8 段就直接给 0 段，不会再等 [C29]。
- CL1163 批准的其他条件不变 [C30]。差异全文和摘要写进下一份回报 [N01]。

## 5 下一份回报

CL1186 第 4 节那份照旧，加上：两个等待程序、归还脚本、改过的算式的摘要与差异；第 750 至 1500 段的原因核对结果 [N01]。中间不用逐件报我 [N01]。

**停下来报的：** CL1189 列的那些 [C04]；孪生外推晚于 12-15 05:00；第 2 节第 3 条有一条不成立；改算式时发现还要动别的；要碰访问块之外的路径；要删文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C31]。

```access
READ   | pc  | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count
READ   | pc  | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch
READ   | pc  | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter
READ   | pc  | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241
READ   | pc  | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\REPORT_CL1189_01_RESUMED_HOLD_AND_24_WINDOWS_20261214.md | 5c8392adb9360180a5f01bad33c8dfe2234a8525c9b2671d25a1b8842f730665
C02 | line | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md | 42 | contains "约 03:20；06 早于它就不拖总时刻"
C03 | sha | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\RULING_CL1186_MTR_WOMD_KEEP_8_ROWS_S08_WAITER_PAD_GPU0.md | d6759cb4f428e7eee9089008693ee54b0e67946b7d748e8c7ee182e5c014136d
C04 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\RESUME4_241.txt | 7 | contains "14:18:22+0800 ZQ_CLAIMED 1 zero 06 750 1500"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_TWIN_02.txt | 21 | contains "SINCE_1420 minutes 16.6 rate 2.43 end 12-15 03:45"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\LOOK_241_01.txt | 41 | contains "LEDGER n2 lines 344, windows once each True"
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\DIST24_01.txt | 63c3f79741f5deb188900d19615e9f87794040cfd3ad69a38de0064b884ed329
C09 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\check_cause.py | 9917844210180dbc427ff56f5603a8498a11a32b8fe29b58ad9edbb22f7e88d6
C10 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex eight curve rows on GPU0 at 471 rows per s: end 12-14 17:15 | exactly 1
C11 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex from 17:30 at 211 per s: end 12-14 23:27 | exactly 1
C12 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex from 17:30 at 420 per s: end 12-14 20:29 | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\cl1172_pos06\records\w_241_1214_1302.txt | regex Q_run_s06_gpu0 2026-12-14T11:23:01.0800 ZQ_CARD waiting | exactly 1
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\CONFIG_241.json | 2 | contains "card_wait_max_s": 21600"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\claim_row.py | 3 | contains "asked again with the same token"
C16 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7905_10.4.42.241\stdout.txt | regex cl1005_multiobj/heldout/cfg/prelabel_a1\.json | exactly 1
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_s0.py | 76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\REPORT_CL1189_01_RESUMED_HOLD_AND_24_WINDOWS_20261214.md | 67 | contains "约 21:10）自己退出，那一段就留在它名下"
C19 | output | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | regex ZQ_NO_ROW | exactly 1
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\wait_241_s08.py | 85 | contains "if seen["run06"] != "rc 0" or seen["session06"]:"
C21 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh | 31d4077df1d7b124a25616cabd1e49832c4ca7c6244a3b749350b44731b037a7
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1189_run\records\ESTIMATE_01.txt | 3 | contains "EST the other zero rows 5336887 forwards after the twin at 211 per s"
C23 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex TWIN at 3\.35 per s: end 12-15 00:07 .* seed 06 over 12-15 01:11 .* not before 12-14 18:41 | exactly 1
C24 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex TWIN at 2\.40 per s: end 12-15 03:53 .* seed 06 over 12-15 04:58 .* not before 12-14 22:28 | exactly 1
C25 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex WAITER armed 23:00: limit 12-15 07:00 | exactly 1
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\move_count.py | 37 | contains "seconds from its claim to the next claim"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\move_count.py | 92 | contains "min(here.values())"
C28 | output | T5\cl1190_ruling_mtr_womd_241_gpu0_zero_rows_and_s08_count\PLAN_CL1190.txt | regex COUNT segment 0 750 .* by the claim times 36 per s | exactly 1
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\move_count.py | 80 | contains "only %d of 8 segments of seed 06 are measured on 241"
C30 | sha | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | e7f7494a2ad86b227c234359f941cf54be7f73dccce96f1ede956e01eaacf282
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、条件、要求、估计、推断与未读未核事项
```
