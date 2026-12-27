# 放行 CL1100：在 142 上把 MTR nuPlan 08 的训练数据顺序读一遍进内存（只读，一遍，条件满足时再一遍）；对等盘回报的把关与两条线的排法

Tier 1 - 判错的代价：读的那几十分钟里两个训练更慢，读进去的又留不住，这段时间白花。恢复途径：程序只读，放一个 STOP 文件就停；训练、配置、数据都不碰 [N01]。
Action: run [C02][C03]

写于 2026-12-13 17:43，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_CL1099_MTR08_DISK_WAIT_20261213.md` 的「MTR nuPlan 执行会话」[C01]。第 5 节请主会话转给「Wayformer WOMD」执行会话 [N01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数，与 Wayformer 在 WOMD 上的登记读数；两条都是主线，现在在同一块数据盘上互相拖慢 [N01]。
本件不需要负责人签字：不读标签，不改训练的进程、配置、数据和判据；卡与盘的排法由统筹定 [N01]。

## 0 我上一件里错的

- CL1099 第 3 节第 2 点我写「慢是因为抢盘还没有成立」[C04]。你的线程状态采样已经把它定下来了，见第 2 节 [N01]。
- 同一节 (a) 项我点名的读法在 142 上读不出东西：内核开关是 0，那一项恒为 0 [C05]。我没有先问这台机器开没开这个开关就指定了读法；你换成采样是对的 [N01]。
- 我记的 Wayformer WOMD 08 结束时刻（12-14 22:13）没有重核就写进了判断。按它自己的日志，恢复原速是 12-14 22:39，照现在的速度是 12-17 14:58 [C06][C07]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 回报摘要与过门回执 | 本机重算 [C01]；回执末行 [N02] | 相同；PASS [N02] |
| 16:20 的等待采样 | 原始输出全文 [C08] | 与回报所写一致 [N02] |
| 17:37 的等待采样（回报之后的新读数） | 原始输出全文 [C09] | 60 秒只跑了 20 批 [C10]；主线程 40.08 秒在等日志落盘 [C11]；盘 98.8% 的时间在忙 [C12] |
| 17:38 的缓存读数 | 原始输出全文 [C13] | 08 的数据在内存里的占比降到 47.24%，同一时刻整机空闲内存 101.0 GB [C14] |
| 17:39 的速度表 | 原始输出全文 [C15] | 从第 20 批起平均 2.24 秒，06 同段 1.13 秒，直推 274.9 小时 [C16] |
| Wayformer WOMD 08 的每批时间 | 那条线的原始记录全文 [C17] | 14:30 到 15:00 平均 0.419 秒，16:00 到 16:25 平均 1.344 秒 [C18][C19] |
| 预读程序 | 全文 68 行 [C03] | 只读方式打开文件 [C20]；只写自己的日志；不发信号；到时限、见到 STOP 文件、训练进程不在时自己停 [C21][N02] |
| 启动脚本 | 全文 84 行 [C02] | 目标文件或日志目录已存在就停 [C22][C23]；先确认训练进程在 [C24]；核对程序摘要后才启动 [C25]；用 setsid 挂起，时限 3600 秒 [C26] |
| 取数用的两个工具 | `tools\wait08.py`、`tools\cache_trend.py` 全文 [N02] | 采样每秒 20 次读线程状态与等待位置；缓存用 fincore，不读数据 [N02] |

没有读的：五份取数脚本里除 `read_cache08.sh` 以外的四份、`fix_read_disk.py`、SSH 记录原文 [N02]。预读程序的本机测试没有留下输出文件，我没有看到 [N02]。142 我没有连 [N01]。

## 2 我的判断

1. **等盘成立** [N01]。主线程每批要等日志落到这块盘上，取数进程在等没在内存里的数据页；两样都排在同一块机械盘后面 [N01]。
2. **不是内存不够** [N01]。17:38 整机还空着 101.0 GB，08 缺的数据是 161.7 GB（306.5 减 144.8）[C14][N02]。Wayformer WOMD 08 从开训到 17:39 一共只从盘上读过约 30 GB [C27]，所以两份数据同时放进内存放得下 [N01]。
3. **数据在被清出内存，原因我不知道** [N01]。能看到的是：训练已经走过的文件（第 0 到 4 个）一直是满的；只在开训前校验时读过一遍的文件（第 13 到 19 个）16:30 还是满的，17:38 掉到 0.13 到 0.86 [C28][C29]。空闲内存同时从 55.4 GB 涨到 101.0 GB [C30][C14]。读过两遍的留得住、读过一遍的留不住，这是我从这两份读数做的推断，没有验证 [N01]。
4. **不处理的代价** [N01]。缺的 161.7 GB 靠训练自己零散去读，现在每秒 12 MB [C31]，要三个多小时，而且这期间还在继续被清 [N02]。Wayformer WOMD 08 这段时间每批 1.3 秒以上，是原来的三倍 [C19]。
5. **所以放行顺序读一遍** [N01]。顺序读比零散读快一到两个量级；先填的是空闲内存，不需要挤掉谁 [N01]。读进去的页等训练自己再碰一次才算读过两遍，在那之前可能又被清掉一部分，这一点要靠读后的读数回答 [N01]。
6. **比过的别的办法** [N01]。停一个训练让另一个先跑：两条都是主线，08 第一轮还没有存过检查点，停下等于重来，现在不做，留作第 4 节表里的后手 [N01]。把数据挪到别的盘：数据路径在绑定的配置里，要重新验收，至少一天，不做 [N01]。

## 3 放行什么、怎么做

- 运行 `remote\start_warm08.sh` 一次 [C02]，它启动的程序摘要是 b7b68de2… 那一份 [C03]。
- **发之前（你自己的文件，只读）：** 看 08 的自动续跑与看守程序有没有「多久没有新批就判停或重启」的时限。有、而且短于 10 分钟，就不要启动，报我 [N01]。
- **读的过程中：** 08 连续 5 分钟一批都没有跑出来，就在日志目录里放 STOP 文件，然后报 [N01]。Wayformer 那边经主会话说要停，也放 STOP [N01]。
- **读完以后：** 结束后 30 分钟做一次读数，交三样：缓存读数（占比、逐文件占比、内存四项）、速度表、60 秒等待采样 [N01]。连同预读日志的 START、各 FILE、END 行原文 [N01]。
- **第二遍：** 下面两条同时成立时可以不问我再读一遍，日志目录换成 `warm_02`，Python 程序字节不变，启动脚本另存新文件名 [N01]：
  - 第一遍的 END 行是 ALL_READ；
  - 读完后占比高的那段时间 08 回到每批 1.3 秒以内，而 30 分钟时占比又掉到 0.85 以下。
- **不做的：** 不碰两个训练的进程、配置、数据；不清系统缓存；不改读写优先级；不读第三遍 [N01]。

## 4 读完以后怎么定

| 读到的情况 | 处理 |
|---|---|
| 占比 0.9 以上，08 回到每批 1.2 秒以内 | 了结；以后每次例行读数带上占比 [N01] |
| 占比高，08 仍在每批 1.5 秒以上 | 不是读数据的问题；带等待采样报我 [N01] |
| 30 分钟内占比掉回 0.6 以下，第二遍也一样 | 留不住；不再读，报我。我另发一件排先后：我倾向 08 让到 Wayformer WOMD 08 训完再跑，那一件涉及停正式训练，我会带着办法去问负责人 [N01] |

时间账（都是外推，不是测量）[N01]：
- Wayformer WOMD 08：今晚恢复原速，12-14 22:39 前后训完；不恢复，12-17 14:58 [C06][C07]。
- MTR nuPlan 08：直推 274.9 小时是 12-25 前后 [C16][N02]；今晚恢复到 06 的速度，约 12-18 白天（我按每批 0.89 到 0.95 秒换算）[N02]。
- MTR nuPlan 07 等 Wayformer WOMD 08 让出那张卡，所以 Wayformer 每拖一天，07 也晚一天 [N01]。12-20 是主实验目标日 [N01]。

## 5 请转给 Wayformer WOMD 执行会话

1. MTR nuPlan 执行会话今晚会在 142 上顺序读一遍它的训练数据，15 到 40 分钟，这段时间你的 08 可能更慢 [N01]。不需要你做任何操作 [N01]。
2. 如果你的 08 有「多久没有新批就判停或重启」的时限，而且短于 10 分钟，请立刻经主会话说，那边会停 [N01]。
3. 预读结束后，请从 08 自己的日志里再读一次：结束后 30 分钟内每 15 分钟一段的每批秒数 [N01]。另报两个数：08 的训练数据在盘上的总大小，和它现在在内存里的大小（fincore，不读数据）[N01]。
4. 你问的「两份再起脚本发到 241 吗」：这是你这条线的事，我已在 CL1095 放行（先 06 后 07，各发一次）[C32]，那一件写明不需要负责人签字 [C33]。它在 241 上，和 142 这件事无关；从我这边不缺东西，可以发 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\*
READ   | pc  | T5\cl1100_release_mtr08_warm_cache_142_disk
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 142 | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh
READ   | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json
WRITE  | 142 | /tmp3/thsxw_mtr_formal/mtr08_chain_r2/warm_*
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\REPORT_CL1099_MTR08_DISK_WAIT_20261213.md | 40c63d4b400c526606b953497ac1dadbbe9c770d19375a493551fe47be550b61
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh | bedda27ead08e0057f78a34af3b09bad82c3abfb8558224ca7ef1fa9929e6fbf
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\tools\warm_cache08.py | b7b68de24b081c009b255c370a3c258f718a7ac084966398187746ca01c3276d
C04 | line | T5\cl1099_gate_mtr08_mig_accept_r2_and_142_disk\GATE_CL1099_MTR08_MIG_ACCEPT_R2_AND_142_DISK.md | 46 | contains "还没有成立"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | 5 | contains "task_delayacct 0"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S08_BATCH_TIMES.txt | 19 | contains "from now on: 2026-12-14T22:39"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S08_BATCH_TIMES.txt | 18 | contains "END at the pace of 16:00 to 16:25: 2026-12-17T14:58"
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_wait08_1620.txt | e50b9672e55b9992b3b14dd33874f460c200bbd39d8623af49506f428b92f7b7
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | 32270c39f8a9452332d7f6bc576158d23b57ccbf7cd22509909f24fdc31db9ca
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | 6 | contains "seconds 60.02 batches 20 seconds_per_batch 3.001"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | 16 | contains "jbd2_log_wait_commit"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_wait08_20261213_173716.txt | 19 | contains "busy share 0.988"
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | ddaf1d1bfcb2abd73859a0c1af579ec003ee695b9821376a266ed44636da4111
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | 5 | contains "mtr08_cached 144802430976 of 306533022691 share 0.4724"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_disk08_20261213_173915.txt | faab21a5461bd94f1d875ca51b03115c8fe615e136773aa54224ead899a9bf62
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_disk08_20261213_173915.txt | 80 | contains "08 from batch 20 to 2694: 2.2436 s/batch; 06 same 1.1319; linear 40 epochs 274.9 h"
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S08_BATCH_TIMES.txt | b62cdadd4d0c41c6fe01e78e1a2c36482d3de634eedccdef4065962b0212fb95
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S08_BATCH_TIMES.txt | 2 | contains "4299 batches, mean 0.419 s per batch"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S08_BATCH_TIMES.txt | 3 | contains "1116 batches, mean 1.344 s per batch"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\tools\warm_cache08.py | 54 | contains "with open(f, 'rb', buffering=0) as h:"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\tools\warm_cache08.py | 43 | contains "if os.path.exists(os.path.join(a.log, 'STOP')):"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh | 6 | contains "test ! -e $D/warm_cache08.py"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh | 7 | contains "test ! -e $D/warm_01"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh | 8 | contains "kill -0 2694963"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh | 78 | contains "b7b68de24b081c009b255c370a3c258f718a7ac084966398187746ca01c3276d  $D/warm_cache08.py"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\remote\start_warm08.sh | 79 | contains "--log $D/warm_01 --limit 3600"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_disk08_20261213_173915.txt | 25 | contains "womd-s20261008-v1-application-corrected processes 10 read_bytes 30266724352"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | 6 | contains "0.49, 0.67, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | 6 | contains "per file share [0.96, 1.0, 1.0, 1.0, 1.0, 0.42, 0.01, 0.01, 0.01, 0.01, 0.02, 0.0, 0.34, 0.53, 0.13, 0.31, 0.5, 0.8, 0.85, 0.86]"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | 5 | contains ""MemFree": 55443173376"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_cache08_20261213_173825.txt | 7 | contains "'mtr08': 12.03"
C32 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C33 | line | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | 10 | contains "本件不需要负责人签字"
N01 | nocode | 统筹的结论、判断、条件、安排、时间账与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定读数做的换算与未读清单，出处写在同一行
```
