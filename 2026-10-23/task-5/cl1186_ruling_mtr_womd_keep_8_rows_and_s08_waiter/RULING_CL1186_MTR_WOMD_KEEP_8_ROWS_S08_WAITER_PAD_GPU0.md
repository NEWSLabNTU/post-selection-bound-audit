# 裁定 CL1186：8 行留在 241 做到完，不还；08 的等待程序 16:30 起可以挂；补量改放 GPU0，8 行一完自己接上

Tier 1 - 判错的代价：133、139 晚起几十分钟，或 241 的 GPU1 在 06 之后空等；恢复途径：全是前向，不读标签，可重算 [N01]。
Action: run T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\drive_s08.py

写于 2026-12-14 13:47，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1182 回报一的会话「MTR WOMD（241）」[C01]。

转发即可执行 [N01]。CL1182 的范围和停线不变，只改下面三处 [C02]。

## 0 回报收下

- 摘要相符，旁件末行 PASS [C01]。我对着原始记录核了：孪生三段速度与外推、领到的段、8 行的前 100 窗速度、重算的时刻表，都与报告一致 [C03][C04][C05]。
- 补量程序 `pad_s0.py` 和它的启动脚本我读了全文 [C06][C07]。量法可以，直接用 [N01]。
- 没读：安装脚本这次的嵌入版、各测试程序；服务器现场是你的读数，我没有连接 [N01]。

## 1 那 8 行：不还，一直做到完

你第 3 节说 133、139 的下一步要等 80 行发完，所以起点要往后挪；又说 241 掉到每秒 150 行时，也许要还回没开始的行。**两处都不成立** [N01]：

- 133、139 的下一个队列，等的是**本机**共享队列写出“没有行可领”和“做完” [C08]。241 占着的行算已领，不用等它算完 [N01]。
- 我用你自己的时刻模型，把三台机器分开列了一次 [C09]：

| 133、139、241 每秒行数 | 搬 8 行：133、139 空出 | 搬 7 行：133、139 空出 |
|---|---|---|
| 660、300、182 | 21:35、21:53 [C10] | 21:55、21:57 [C11] |
| 600、300、182 | 22:09、22:33 [C12] | 22:26、22:49 [C13] |
| 660、300、150 | 21:35、21:53 [C14] | 21:55、21:57 [C15] |

还一行，133、139 反而晚 4 到 20 分钟。总时刻由它们后面的孪生决定，不由 241 这 8 行决定 [N01]。8 行是大幅度曲线，主线读数用不到 [N01]。

**所以：** 241 掉到 150 也照跑，到 00:33 完 [C16]，不用问我 [N01]。只有外推晚于 12-15 03:00 才报我 [N01]。

## 2 08 的等待程序：16:30 起可以挂，程序一个字不改

`drive_s08.py` 用 35,000 秒估 06 的结束，给出 21:06；你量到的外推是 21:11 到 21:34 [C17][C18]。差这一截，不用改程序，晚一点挂就补上了 [N01]：

- 等待程序的时限是挂上以后 8 小时 [C19]。16:30 挂，时限到 12-15 00:30 [N01]。
- 用原来的命令，只把起始时刻参数写成 `2026-12-14 16:30` [N01]。结束时刻参数照旧 [N01]。
- **挂之前先重估一次 06 在 241 上全部做完的时刻，孪生和零幅段都要算进去。** 你这次只报了孪生 [N01]。零幅段一颗共 6,147,246 次前向，按每秒 205 次要 8.3 小时，从 13:26 起算约到 21:46，和孪生差不多；这是我的粗算，没有扣掉已做完的窗 [C20][N01]。
- 估出来不晚于 23:00，就挂。晚于 23:00，就把起始时刻往后推，使“挂上加 8 小时”仍比估计晚至少一个半小时，不用问我 [N01]。

这样仍满足 CL1163 第 1 节第 1 条 [C21]。搬几段照旧只由算式出 [N01]。

## 3 补量：放到 GPU0，8 行一完自己接上

你的启动脚本钉在 GPU1，看到零幅行在跑就拒绝 [C22][C07]。06 一完，08 的零幅段若搬过来，就接着占 GPU1 [N01]。照现在的写法，补量可能要拖到明天 [N01]。请改成 [N01]：

1. 卡换成 GPU0，即那 8 行用的、已核对过的那张卡 [C23]。
2. 等两件事：8 行全部做完并核过；06 的孪生已结束。然后自己起。GPU1 上有零幅段在跑不算拒绝的理由 [N01]。
3. GPU0 上还有多物体 WOMD 的进程、或暂停的那个零幅实例还没退，就等 [N01]。`HOLD` 仍不许拿走 [N01]。
4. `pad_s0.py` 本身不改 [C06]。启动和等待部分是你自己的工具，替身测过就用，不用等我批；把新摘要写进下一份回报 [N01]。

我估计它要一个半到两小时 [N01]。结果出来，我就能把尾批怎么补写成一个方案，等三颗种子的 R 数齐了请负责人签 [N01]。

## 4 下一份回报

8 行和补量都完时交一份：80 行归属与不重不漏、8 份本卡核对、补量的数 [N01]。中间出现停线的事随时报 [N01]。

**停下来报的：** CL1182 列的那些 [C02]；8 行外推晚于 12-15 03:00；等待程序被拒绝；要碰访问块之外的路径。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C24]。

```access
READ   | pc  | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter
READ   | pc  | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241
READ   | pc  | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\REPORT_CL1182_01_ROWS_STARTED_ZERO_R2_RESUMED_20261214.md | 9b84b2ee63dd9a2c2617eeb91b39f7c742498e73bdbb35b9a55348bc334e5141
C02 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md | b927c38af614c65008a8a89f3c6a226f9786e80aa53d0dfccdf0becdb47ed554
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 4 | contains "4.42 per s, end then 12-14 21:34"
C04 | output | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_POS_01.txt | regex "ordinal": 156, "windows": 100, .*"rows_per_s": 181\.51 | exactly 1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\PLAN_R5_01.txt | cebaafd60770df7a936cd1ee3489317c8058e2faa36fb55ebf12a429fae9c8f4
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_pad\pad_s0.py | 76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\send_s0.sh | ece8131fb86052eaa6b34d62703d54ecf538263323ea23aa917ea99b8820b461
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_133\zero_queue.py | 4 | contains "waits until the running queue (share_queue_r1.sh) of this host has logged SQ_NONE_LEFT and after it SQ_DONE"
C09 | sha | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | 3aefa95c61a4067196f629c00c75f1025d36354f6b4abe8d84eb5ff11bee8f20
C10 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^SPEED 133 660 139 300 241 182 . rows moved 8 . 133 free 12-14 21:35 . 139 free 12-14 21:53 | exactly 1
C11 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^SPEED 133 660 139 300 241 182 . rows moved 7 . 133 free 12-14 21:55 . 139 free 12-14 21:57 | exactly 1
C12 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^SPEED 133 600 139 300 241 182 . rows moved 8 . 133 free 12-14 22:09 . 139 free 12-14 22:33 | exactly 1
C13 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^SPEED 133 600 139 300 241 182 . rows moved 7 . 133 free 12-14 22:26 . 139 free 12-14 22:49 | exactly 1
C14 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^SPEED 133 660 139 300 241 150 . rows moved 8 . 133 free 12-14 21:35 . 139 free 12-14 21:53 | exactly 1
C15 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^SPEED 133 660 139 300 241 150 . rows moved 7 . 133 free 12-14 21:55 . 139 free 12-14 21:57 | exactly 1
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\PLAN_R5_01.txt | 4 | contains "8 rows 12-15 00:33 (241 until 12-15 00:33)"
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move_r2\drive_s08.py | 2630c156d74faf8057f1dda10168bd8fd9b74aaee9035a6fdb0df004a91f72fc
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\LOOK_241_01.txt | 5 | contains "4.64 per s, end then 12-14 21:11"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\wait_241_s08.py | 31 | contains "LIMIT_S = 28_800"
C20 | output | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\HOSTS_AFTER_ROWS.txt | regex ^ZERO passes of one seed 6147246 ; hours at 205 per s 8\.33$ | exactly 1
C21 | line | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\APPROVAL_CL1163_MTR_WOMD_S08_MOVE_241_AND_NAS_COPY_BY_SHA.md | 24 | contains "必须晚于 06 当时估计的最晚结束时刻"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\send_s0.sh | 4 | contains "REFUSED the twin, the eight rows or a zero row still runs"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1182_run\records\START_ROWS_01.txt | 14 | contains "HOST_CHECK PASS"
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、条件、估计、推断与未核事项
```
