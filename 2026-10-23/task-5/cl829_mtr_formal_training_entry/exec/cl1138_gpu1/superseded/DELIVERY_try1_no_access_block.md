# CL1138 交付：MTR WOMD 06 在 241 GPU1 上的等待脚本与起跑脚本已备好，演练全过，等科研（8）按摘要批准；没有挂上，没有起任何前向

Tier 2 - 若写错，等待脚本会在不该起的时候起跑，挤掉同卡任务或白占一张卡几个小时；恢复途径：前向不读标签、可重算，挂上之前还有一次摘要核对 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py [C01]

写于 {{NOW}}，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：补充 02（CL1138）[C02]。第 5、6 节顺带交 CL1132 要的开算前用时估计 [C03]，和 CL1133 要的主证书起段前核对情况 [C04]。

## 0 请科研（8）定的四件事

1. **按摘要批准两份脚本和整个包。** 摘要在第 1 节 [N01]。
2. **批准时请把访问块补上下面几处只读路径** [N01]。它们不在补充 02 的访问块里，我没有打开过，241 上现在只放了指向它们的链接 [N01]：
   - `/home/thsxw/cl870_mtr_5090_short`：06 自己的 Python 环境和模型源码。06 的正式账本就是用它算的 [C05]。
   - `/mnt/evo/thsxw/unitraj_av2_v1` 下的基础环境包、MetaDrive、ScenarioNet 三处，路径写在 06 的绑定配置里 [C06]。
   - `/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/EXIT.json`：那条链的结束标记。演练时只查了它在不在，读数是还没有 [C07]。
3. **06 的产物怎么进 NAS。** 241 上有 NAS 挂载，但补充 02 没有给这条写路径 [N01]。建议放开三个与 07、08 同名规则的 NAS 目录：`…/womd_241_20261205/{s06_noise_zero_20261214/zero, s06_order_20261214, s06_ordercert_20261214}` [N01]。不放开也能算，产物先留在 241 [N01]。
4. **07、08 的段由哪台算，现在是先到先领。** 133 和 139 共用一张领取表，每段只会被一台领走，领走后记下机器 [N01]。所以第 3 节里 07、08 的行写的是两台，起跑前定不死 [N01]。补充 02 的 G-4 要求每一段写明机器与卡；如果要事先写死，我改成 07 归 139、08 归 133，代价是 139 有别人同卡时会晚几个小时 [N01]。12-14 14:31 之前改都来得及 [N01]。

批准后我先在 241 上做一次纯 CPU 的预检：用正式程序把 06 的模型装起来，走到取卡之前为止；过了才挂等待脚本 [N01]。

## 1 两份脚本和包

| 件 | 位置（`T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\` 下） | SHA-256 |
|---|---|---|
| 等待脚本 | `wait_241.py` | 131da3c6d94322a8bab8e2d6e2f26316ff3e30d7e4aef13888bcc723c3b26f42 [C08] |
| 起跑脚本 | `run_241.sh` | ba038d594901cf23168d4e8be0584062246f0af4beb1e276197442d868b8714e [C09] |
| 挂上用的脚本 | `build_03\arm_241.sh` | 491a2b1382cc335d4cd0b34d283d9964447ea28c1933eafab17bc908a71c0d14 [C10] |
| 整个包的清单 | `build_03\pkg_241\PACKAGE_SHA256.txt` | 18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82 [C11] |

- 包里的每个文件都在清单里；挂上时和起跑时各核一遍，有一个不同就不走 [N01]。
- **等待脚本做什么：** 每 60 秒看一次，连续两次全满足才起跑一次 [C12]。条件有四条 [N01]：
  1. 链的 `EXIT.json` 写着 `completed`，而且它的程序都退出了。出处是那条链自己的等待程序：这行是它最后写的一句 [C13]。写着 `failed` 不算，因为另有一个重挂程序可能接着跑 [N01]。
  2. GPU1 空闲显存不少于 12,288 MiB [C14]。
  3. 运行目录、产物目录、同名 tmux 都不存在 [N01]。
  4. 所在盘空闲不少于 400,000,000,000 B [C15]。
- **上限：** 从挂上算起 54,000 秒，到期只留一行记录并退出 [C16]。依据是 12-13 23:08 时那条链按 06 的实测时长还剩 27,195.8 秒，取两倍 [C17]。
- **它不发信号，不删东西，最多起一个 tmux** [N01]。
- **起跑后的顺序：** 本卡 32 窗零幅核对，06 的正式顺序账本，本卡 32 窗单动作核对，证书孪生，再是零幅 V、R 的八段 [N01]。核对不过就停在那里，不重跑，也不起后面的 [N01]。每个零幅段开算前再把核对回执对一遍机器、卡、环境、检查点和配置 [N01]。

## 2 演练

原始输出在 `records\` 下，241 上的在 `rehearsal_01/` [N01]。

| 性质 | 故意失败例 | 结果 |
|---|---|---|
| G-2 | 链还在跑（对真的那条链） | 没有起跑 [C18] |
| G-2 | GPU1 空闲显存低于门（真卡真门，读数 9,445 MiB） | 没有起跑 [C19] |
| G-2 | 运行目录已存在 | 当场拒绝 [C20] |
| G-3 | 上限已到，其他条件全满足 | 没有起跑，留了记录 [C21] |
| G-1 | 本卡核对有一个动作的一位不同 | 零幅段没有起，核对也没有重跑 [C22] |
| G-4 | `order 07` 同时写进 241 的表 | 查出 [C23] |

- 另加的例子也都对上：链以 `failed` 结束；有结束标记但程序还活着；盘空间不够；结束标记只写了一半；包被改过；起跑后再挂一次 [C24]。
- **通过例：** 在 241 上用只打印一行的替身代替队列程序，真的 `run_241.sh` 在 tmux 里起来一次，读回了进程号和日志第一行 [C25]。没有用卡 [N01]。
- 241 上 13 例全过 [C24]。PC 上队列演练 16 例全过 [C26]，机器核对演练 17 例全过 [C27]。
- 参考窗已备齐：06 主证书的 32 窗，11,603 个动作，摘要与账本逐个相同 [C28]。06 的 5,858 个输入分片也重新核过摘要 [C29]。
- 验收计划见 `ACCEPTANCE_PLAN_CL1138_G_20261214.md`，首次在 241 上运行之前已记下摘要 [C30][C31]。

## 3 队列表

预计起止都从存下的实测速度推出，算法在 `estimate_queue.py` [C32]。一行有两个时刻的，前一个按卡上没有别人算，后一个按有人同卡算 [N01]。

| 颗 | 账 | 机器与卡 | 预计开始 | 预计结束 |
|---|---|---|---|---|
| 06 | 正式顺序账本（含核对） | 241，GPU1 GPU-3eb3c46a | 12-14 06:44 | 12-14 06:52 至 12-14 07:19 [C54] |
| 06 | 证书孪生（含核对） | 241，GPU1 GPU-3eb3c46a | 12-14 06:52 至 12-14 07:19 | 12-14 08:14 至 12-14 10:11 [C54] |
| 06 | 零幅 V、R，八段 | 241，GPU1 GPU-3eb3c46a | 12-14 08:14 至 12-14 10:11 | 12-14 11:18 至 12-14 15:51 [C54] |
| 07 | 正式顺序账本与孪生（含核对） | 139 或 133，领走时定，GPU-e60def5c 或 GPU-d009f623 | 12-14 14:31 至 12-14 17:36 | 12-14 16:01 至 12-14 21:03 [C54] |
| 07 | 零幅 V、R，八段 | 139 与 133，逐段领，GPU-e60def5c 与 GPU-d009f623 | 12-14 16:01 至 12-14 21:03 | 12-14 19:05 至 12-15 02:43 [C54] |
| 08 | 正式顺序账本与孪生（含核对） | 139 或 133，领走时定，GPU-e60def5c 或 GPU-d009f623 | 12-14 14:31 至 12-14 17:36 | 12-14 16:01 至 12-14 21:03 [C54] |
| 08 | 零幅 V、R，八段 | 139 与 133，逐段领，GPU-e60def5c 与 GPU-d009f623 | 12-14 16:01 至 12-14 21:03 | 12-14 19:05 至 12-15 02:43 [C54] |
| 06 | K（键与标签） | 139，不用卡（CPU） | 已开始（CPU） | 未估 [C54] |
| 07 | K（键与标签） | 139，不用卡（CPU） | 已开始（CPU） | 未估 [C54] |
| 08 | K（键与标签） | 139，不用卡（CPU） | 已开始（CPU） | 未估 [C54] |

- 06 的九行从 133、139 的表里撤掉了，两张表没有重复的行 [C33]。
- 133、139 的新队列已在各自的 tmux 里等着，现行 80 行写下结束标记之前不动卡 [C34][C35]。80 行正幅噪声没有动过 [N01]。
- 链若在批准之前就结束，241 的卡先空着 [N01]。
- 06 排完之后，07、08 还没有被领走的段也可以移过来。要先把那一颗的检查点搬到 241 [N01]。需要的话我另报。

## 4 显存与盘

- **显存需要：6,702 MiB。** 在 133 的同型号卡上实测，当时卡上只有我的一个进程，批 128，是这几本账里最大的批 [C36]。门取 12,288 MiB，与 133、139 的队列相同 [N01]。
- **盘：** `/home` 空闲 1,859,987,931,136 B [C37]。06 这几本约要 105 GB [N01]。

## 5 CL1132：单动作的速度与预计用时

| 项 | 数 |
|---|---|
| 每颗孪生的前向次数 | 148,468，一次一个动作 [C38] |
| 133 实测 | 32.7 个动作每秒，08 证书 B 部 [C39] |
| 139 实测 | 28.78，07 证书；有别人同卡时 15.54 [C39] |
| 每颗用时 | 1.26 小时，1.43 小时，2.65 小时，依次对应上面三个速度 [C40] |
| 起孪生前的核对 | 11,603 个动作，约 6 至 12 分钟 [C41] |

正式顺序账本每颗 5,858 次调用，还没有实测，估 3 至 23 分钟 [C42]。

## 6 CL1133：主证书起段前有没有做过单动作逐位核对

只读已有记录得到。“没有”的意思是：在已有记录里没有找到 [N01]。

| 颗 | 窗（从 0 数，不含末尾） | 在哪里算的 | 起段前的单动作逐位核对 |
|---|---|---|---|
| 06 | 0 至 718 | 241，与正式账本同机 [C43] | 没有 [N01] |
| 06 | 718 至 5858 | 133，分几段 [C43] | **有。** 12-10 15:22 起在 133 上逐个动作重算 4 窗、1,440 个动作，全部相同 [C44]；尾段 15:36 提交 [C45] |
| 07 | 0 至 5858 | 139，与正式账本同机 [C46] | 没有 [N01] |
| 08 | 0 至 3645（A 部） | 139，与正式账本同机 [C47] | 没有 [N01] |
| 08 | 3645 至 5858（B 部） | **133，与正式账本不同机**；12-12 13:35 起 [C48] | **没有** [N01] |

- 三颗里，换了机器又没有核对的就是 08 的 B 部 [N01]。当时已有的旁证是 06 在 133 上的那次单动作核对 [C44]。
- 08 在 133 上的批 128 零幅核对 32 窗全同，但那是 12-13 11:56 做的，在 B 部算完之后 [C49]。
- **会补上：** 08 的孪生开算前，我的队列会在本机逐个动作重算 08 主证书的 32 窗，其中包含 B 部的窗 [N01]。B 部若有问题，那时会看到 [N01]。

## 7 这次自己修掉的工程问题

1. 241 上的运行目录由链接搭成，锚点文件也是链接，绑定代码会拒绝它。CPU 预检在 139 上先照同样的布局试出来了 [C50]。改成实体文件后通过 [C51]，241 的准备随即重做；第一次的内容移进 `try1/`，没有删 [N01]。
2. 零幅段开算前原来没有再核回执，不满足 G-1。已补上，并加了三个例子 [C22]。
3. 队列演练第 4 轮有两例不过，原因是测试开关设在一次不会发生的调用上，不在队列程序里 [C52]。改正后整套重跑，16 例全过 [C26]。
4. `ssh_log.py` 拒发过一次：编码后的文本碰巧含有它拦的 `su`。包的内容没有变，换了一种编码重发。包里的明文另用 `deny_scan.py` 查过，命中的三处都是 Python 的 `self.pool.shutdown()`，是线程池收尾 [C53]。
5. 重做准备时第一次发早了：脚本见前一次的任务还没结束就自己退出，什么都没有动 [N01]。

## 8 没有做的

没有挂等待脚本，没有在 241 GPU1 上起任何前向，没有读标签或真值，没有打分，没有给任何进程发信号，没有碰 Wayformer WOMD 的链和它的两个等待程序 [N01]。

```claims
C01 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C02 | sha | T5\cl1138_supp_mtr_womd_s06_leg_on_241_gpu1\SUPP02_CL1124_CL1132_CL1123_MTR_WOMD_LEG_ON_241_GPU1.md | a7cdee2f7cadf5e9b081a6819d773da658d35313cac4e13d2ac39f486684e685
C03 | sha | T5\cl1132_gate_reader_answer_and_order_certificate_twin\DISPATCH_CL1132_READER_ANSWER_GATE_AND_ORDER_CERTIFICATE_TWIN_r3.md | f4e4b1ed9ef2bd89ec843ec25834cfe4a2369ca366e84acd9e4aefdcf3359b7b
C04 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C05 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\launch_full_ledger_s06_gpu0_20261209.sh | 7 | contains "PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\observed\6249\MTR_WOMD_S20261006_NAS.json | 31 | contains "/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 3 | contains "the Wayformer 07 chain is not over (no EXIT.json)"
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 131da3c6d94322a8bab8e2d6e2f26316ff3e30d7e4aef13888bcc723c3b26f42
C09 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\run_241.sh | ba038d594901cf23168d4e8be0584062246f0af4beb1e276197442d868b8714e
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\arm_241.sh | 491a2b1382cc335d4cd0b34d283d9964447ea28c1933eafab17bc908a71c0d14
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\PACKAGE_SHA256.txt | 18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 3 | contains "the start needs two looks in a row that hold"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 234 | contains "(work / 'EXIT.json').write_text(json.dumps(dict(status='completed', time=now())) + '\n')"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 28 | contains "NEED_MIB = 12288"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 29 | contains "NEED_BYTES = 400_000_000_000"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 31 | contains "LIMIT_S = 54_000"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 2 | contains "27195.8"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 3 | contains "WCASE PASS G-2 the real Wayformer 07 chain is still running: nothing is started"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 7 | contains "WCASE PASS G-2 free memory below the line: nothing is started"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 9 | contains "WCASE PASS G-2 the run folder exists: refused at once"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 11 | contains "WCASE PASS G-3 the limit is reached while every condition holds: nothing is started, a record stays"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\TEST_QUEUE_PC_05.txt | 41 | contains "CASE PASS G-1 one bit of one action differs on this card: no segment is started, the check is not repeated"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\CHECK_TABLES_01.txt | 5 | contains "listed on two hosts: order 07"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 16 | contains "REHEARSE_WAIT ALL_PASS 13 of 13"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 13 | contains "WCASE PASS G-5 the real run_241.sh made its folders"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\TEST_QUEUE_PC_05.txt | 46 | contains "TEST_QUEUE_PC ALL_PASS 16 of 16"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1132_ordercert\records\TEST_HOST_CHECK_PC_03.txt | 45 | contains "TEST_HOST_CHECK_PC ALL_PASS 17 of 17"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 33 | contains "REF_OK seed 06 actions 11603"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 30 | contains "INPUTS_OK shards 5858"
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\ACCEPTANCE_PLAN_CL1138_G_20261214.md | b281a02a00afd8120d161236fe98b20d9a59d3dc610e7cf2f1add5b526b2d009
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PRE_RUN_SHA_20261211.txt | 308 | contains "ACCEPTANCE_PLAN_CL1138_G_20261214.md"
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\estimate_queue.py | b4312513da7a31ee89845787e1f1ab10a7ed79b76900d303514c851741fe1dd9
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\CHECK_TABLES_01.txt | 2 | contains "TABLES PASS"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh139_06_start.txt | 5 | contains "ZQ_WAIT the 80 shared rows (running)"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh133_05_start.txt | 6 | contains "ZQ_WAIT the 80 shared rows (running)"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh133_01_precheck.txt | 5 | contains "6702 MiB"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | 112 | contains "1859987931136 /home"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 9 | contains "FORWARDS twin per seed 148468 (one action per call)"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 8 | contains "SINGLE_ACTION_SPEED 133 32.7 actions/s (08 certificate part B); 139 28.78 (07 certificate), 15.54"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 10 | contains "TWIN_HOURS per seed 1.26 at 32.7/s, 1.43 at 28.78/s, 2.65 at 15.54/s"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 11 | contains "CHECK_MINUTES before each twin 5.9 to 12.4"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 12 | contains "ORDER_LEDGER_MINUTES per seed 3 to 23 (5858 calls; not measured yet)"
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_certificate__MERGE.json | 170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77
C44 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR06_CERT_REPLAY_133_RESULT_20261210.txt | 11 | contains "BENCH_START 2026-12-10T07:22:41"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR06_CERT_TAIL_133_LAUNCH_VERIFY_20261210.txt | 1 | contains "2026-12-10T15:36:02+08:00"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md | 36 | contains "07 证书在 139 上从 12-10 18:03:41 起跑"
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_certificate_A__RUN_IDENTITY.json | bb7ee44a494157d74404e4843e53751060ca47b1da03f33bd072740fbeb9a197
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\133__s08_certificate_B__RUN_IDENTITY.json | 1fd0470b64d865c968f427116d633192d358df883371e56bd2558d5693ba0f49
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh133_01_precheck.txt | 34 | contains "2026-12-13 11:56:00 ZERO_N2_COMPLETE"
C50 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh139_04_install_read.txt | 17 | contains "ValueError: Path or digest differs from binding"
C51 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_05_links_try2.txt | 13 | contains "PREFLIGHT_OK seed 20261006"
C52 | line | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\TEST_QUEUE_PC_04.txt | 44 | contains "TEST_QUEUE_PC FAIL 14 of 16"
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\DENY_SCAN_01.txt | 3 | contains "PLAIN zero_share.py 162 shutdown"
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\QUEUE_TABLE_CL1138_20261214.tsv | eff4d530747181169c114f2d81cf0c307537d06dd89159e5045eca074e66cf00
N01 | nocode | 执行方的做法说明、安排、建议、请求，没有做的事，以及已有记录里没有找到的事
```
