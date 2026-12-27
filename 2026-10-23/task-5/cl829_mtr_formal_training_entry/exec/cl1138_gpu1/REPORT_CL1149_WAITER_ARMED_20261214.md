# CL1149 执行记录：预检通过，等待脚本已挂在 241；08 补核回执按 A、B 部分写的办法已备好

Tier 2 - 若写错，等待程序会在不该起的时候起跑，或 08 的跨机补核被读错部；恢复途径：前向不读标签、可重算，原始回执都在 [N01]。
Action: none

写于 2026-12-14 00:56，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：批准 CL1149 [C01] 和它的补充 CL1150 [C28]，两份都先核过摘要，相符 [N01]。

## 1 预检与挂上

| 步 | 结果 |
|---|---|
| 包 | 241 上的包清单就是批准的那一份，逐文件核过 [C02] |
| CPU 预检 | 通过：06 的模型由正式程序装到取卡之前为止 [C03][C04] |
| 参考窗、环境目录 | 参考分片可读 [C05]；环境里没有比核对更新的文件 [C06] |
| 挂上 | 12-14 00:48:18，等待程序进程号 3245485 [C07] |

你要的那一行原文：

```
2026-12-14T00:48:18+0800 W_ARMED pid 3245485 limit_s 54000 poll_s 60 need_mib 12288 chain /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/EXIT.json
```

- 上限是挂上后 54,000 秒，即 12-14 15:48 到期 [C07]。
- 挂上后第一次查看：链还没有结束标记，没有起跑 [C08]。00:53 再读一次，等待程序还在看，结论相同 [C09]。
- 我没有留下带着那条链目录名的长驻进程。挂上前后，等待程序数到的链的程序都是 3 个 [C08][C10]。
- 预检里替身模型那两窗与正式账本不同，是应有的：它不是真模型，只用来走通程序 [C11][N01]。

## 2 06:44 之后的读取

- PC 后台会在 12-14 06:50 读第一次；链没完就每 45 分钟再读，读完即退 [C12]。
- **只读等待程序自己写的记录**，不直接碰那条链的文件 [C13]。每条记录里都有结束标记的状态和链的程序数 [C09]。
- 连续三次查看都是“程序已不在、又没有结束标记”，就判为你说的那种情形，立刻报 [C14]。链以失败结束、等待程序到上限或不在了、起跑没确认、核对不过，也立刻报 [N01]。判别程序在 PC 上过了 11 例 [C15]。
- 读取靠 PC 开着；PC 断了不影响 241 上的等待程序 [N01]。

## 3 08 孪生开算前的 32 窗补核

- **现在排着的队列不用改。** 核对程序的回执本来就逐窗写着主证书是哪台算的 [C16]。核对不过，这台机器就停，孪生不开算 [C17]。
- 32 窗里，A 部（139 算）20 窗，B 部（133 算）12 窗 [C18]。
- 分部回执由 `split_cert32.py` 从存下的回执写出：各部几窗、是否全同、在哪台算、在哪台核、哪一部是跨机证据 [C19]。PC 上过了 16 例，其中一部有一位不同、两部分界对不上、少一窗、拿错颗都会查出 [C20]。
- 08 由 139 领走时，跨机证据来自 B 部；由 133 领走时，来自 A 部 [C18][C21]。按先到先领，现在还定不了是哪台。

**补充 CL1150 的判据，照办：**

- 有一窗不同：做核对的那台机器停下，08 的孪生不开算；这一行已被领走，另一台也不会接着算 [C17][C29][N01]。B 部（3645 至 5858 窗）作废重算，开算前我先报机器、卡和用时，由你排卡 [C28]。
- B 部重算的用时先估给你：1,118,911 个动作 [C30]。在 139 上（08 正式账本的机器）约 10.8 小时；有别人同卡时约 20 小时。按每秒 28.78 和 15.54 个动作算 [C31][N01]。
- 不同的窗若落在与核对机器相同的那一部，就不是换机器造成的；我会写明并停报 [N01]。

**这条判据有一处局限，请你定：** 若 08 由 133 领走，B 部那 12 窗就是 133 自己和自己比，只能说明可重复 [N01]。跨机证据这时来自 A 部的 20 窗：全同也能说明两台逐位一致，但没有直接核到 B 部的窗 [N01]。**建议：真是 133 领走的话，在 139 上用同一程序再核一次这 32 窗，约 6 至 12 分钟** [C32]。要占 139 的卡，你同意我才做 [N01]。

## 4 NAS 三个目录的完整路径和出处

| 06 的产物 | 完整路径 | 同名规则的出处 |
|---|---|---|
| 零幅 V、R | `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/zero` | CL1123 访问块 [C22] |
| 正式顺序账本 | `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_order_20261214` | CL1124 访问块 [C23] |
| 证书孪生 | `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_ordercert_20261214` | CL1132 访问块 [C24] |

- 这三处在那三份派发里都已放开给 133 写，现在要的是给 241 写 [N01]。上一份写成省略的路径，是我的疏漏 [N01]。
- 241 上同一路径是 NAS 的 sshfs 挂载 [C25]。我只看了挂载表，没有打开目录 [N01]。
- 在你放开之前，产物只留在 241 [N01]。

## 5 另附

- “07、08 没领走的段移到 241”的一页方案：`PLAN_MOVE_S08_ZERO_SEGMENTS_TO_241_20261214.md` [C26]。没有搬 [N01]。
- 工程上出过一件：第一次发预检时，`ssh_log.py` 的编号与别的会话撞了，建目录就报错退出，什么都没有发出；重发一次通过 [N01]。
- 补报：上一份交付第一次过闸被拒，原因是 `Action` 写了 `run` 却没有访问块。我改成 `Action: none`，并去掉了那一条声明，正文没有动；被拒的输出留着 [C27]。
- 80 行正幅噪声没有动过 [N01]。没有读标签或真值，没有打分，没有给任何进程发信号 [N01]。

```claims
C01 | sha | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter\APPROVAL_CL1149_MTR_WOMD_S06_241_GPU1_WAITER_AND_LAUNCHER.md | b9edfd40c0a4a2b1a4e3cc91162ca4d257ed40712074c0d4f642381cb63df0ba
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_06_preflight.txt | 2 | contains "PACKAGE_IS_THE_APPROVED_ONE"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_06_preflight.txt | 6 | contains "MODEL_BUILT_ON_CPU seed 20261006 next step would take cuda:0"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_06_preflight.txt | 16 | contains "PREFLIGHT_OK seed 20261006"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_06_preflight.txt | 7 | contains "REFERENCE_SHARD_OK actions 931"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_06_preflight.txt | 8 | contains "newer than now 0"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_07_arm.txt | 3 | contains "W_ARMED pid 3245485 limit_s 54000 poll_s 60"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_07_arm.txt | 4 | contains "the Wayformer 07 chain is not over (no EXIT.json)"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_09_state.txt | 1 | contains "STATUS WAITING"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_03_first_rehearsal.txt | 3 | contains "WCASE PASS G-2 the real Wayformer 07 chain is still running: nothing is started"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_06_preflight.txt | 15 | contains "ZERO32_RECEIPT newslab-server-241"
C12 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\watch_241.sh | f968b6e98b24b3f3fff1bef377c3c999c3a11e7d2e0aa81e9421a415861710ef
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\read_241_run.sh | d8772b9c90751c6a254074b58aa1e8a2dd21dc6f6b4dc0498a4d7b142711b3ad
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\status_241.py | 28 | contains "CHAIN_GONE_WITHOUT_END_MARK"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_STATUS_PC_01.txt | 12 | contains "TEST_STATUS_PC ALL_PASS 11 of 11"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1132_ordercert\cert_check.py | 66 | contains "computed_on=pick.get("
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\zero_queue.py | 217 | contains "this host may not compute the %s order ledger"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_SPLIT_PC_01.txt | 1 | contains "SPLIT part A windows 20 equal 20"
C19 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\split_cert32.py | 422bea1f8776cccee0323eee36403db44397ef657e81ece5cf455823fed65a2d
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_SPLIT_PC_01.txt | 17 | contains "TEST_SPLIT_PC ALL_PASS 16 of 16"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\TEST_SPLIT_PC_01.txt | 4 | contains "CASE PASS the file names part A as the cross-host one"
C22 | line | T5\cl1123_dispatch_mtr_womd_zero_arms_v_r_k\DISPATCH_CL1123_MTR_WOMD_ZERO_ARMS_V_R_K_r3.md | 78 | contains "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/*"
C23 | line | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | 91 | contains "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_order_20261214/*"
C24 | line | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | 99 | contains "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_ordercert_20261214/*"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_08_s0708_files.txt | 81 | contains "/home/thsxw/labdrive_home fuse.sshfs"
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\PLAN_MOVE_S08_ZERO_SEGMENTS_TO_241_20261214.md | de7552f736661ea56209532f7ea6f50070eff03822198ab93c96c91603a60475
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\superseded\GATE_try1_raw.txt | 2 | contains "REFUSE no access block found"
C28 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\TEST_QUEUE_PC_05.txt | 39 | contains "CASE PASS H-2 fails on one host: no twin there, that host stops, the other host goes on with its rows"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\records\M1_M5_CHECK_02.txt | 34 | contains "B 1118911; windows B 2213"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 8 | contains "139 28.78 (07 certificate), 15.54 with other users' processes on the card"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 11 | contains "CHECK_MINUTES before each twin 5.9 to 12.4"
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数相减得到的差
```
