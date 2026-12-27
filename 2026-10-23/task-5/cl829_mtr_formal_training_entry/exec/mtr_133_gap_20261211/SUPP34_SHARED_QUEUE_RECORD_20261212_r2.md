# CL1020-34 乙节回报：重试改为 60 秒，133 与 139 共用领段表，新队列已在两台启动

Tier 1 - 若写错，噪声段会漏算、重复算或让显卡空着；恢复途径：噪声段可重算，不读标签，主线账本没有碰 [N01]。
Action: none

写于 2026-12-12 18:21，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（7）。对应补充 CL1020-34 乙节 [C01]。139 的时钟比本机慢约 3.5 分钟，服务器时刻都是该机时钟。

## 1 现状

- **已做：** 新队列 `share_queue_r1.sh` 已在 139 [C02] 和 133 [C03] 启动，等 08 证书段算完后接上。08 证书段照常在跑，没有动。
- **133 写 NAS 的办法可用：** 用 6 个线程并行写，一整段用时是同一段前向的 34% [C04]，预计不会拖慢前向。
- **预计 139 和 133 在 12-14 09:33 到 10:23 之间一起跑完** [C05][C06]。若只用 139，要到 12-15 00:54 到 01:44 [C05][C06]。两台的下一项请按这个时间安排。
- **还没有的结果：** 零幅 32 窗核对要等显卡，仍是每颗种子的第一步；写 NAS 的新程序也还没有在真实显卡上跑过，只用 CPU 替身模型演练过 [N01]。
- 现在没有要您裁定的事 [N01]。

## 2 改了哪些等待

旧队列文件不改写，另写新队列替换，所以下表左边是旧文件的行，右边是新文件的行。

| 等待 | 旧 | 新 |
|---|---|---|
| 显存不够、DenseTNT 在跑时的重试 | 300 秒：`reg_queue_r1.sh` 第 22 行 [C07]，`curve_queue_r1.sh` 第 19 行 [C08] | 60 秒：`share_queue_r1.sh` 第 25 行 [C09] |
| 空间不够时的重试 | 一小时：第 80 行 [C10]、第 84 行 [C11] | 60 秒，同一行 [C09] |
| 前一项算完，后一项起跑 | 等前一项全部核对完，才起下一项 [C12] | 核对在后台做，下一段直接起；哪段核对不过，下一段之前就停下报告 [C13] |
| 133 等 08 证书 | 等 B 段拷到 NAS 并读回之后 [C14] | B 段一算完就接上，拷贝不占显卡 [C15] |
| 起跑条件 | 一次读数 | 间隔 5 秒的两次读数都满足就起跑 [C16] |

- **保留的：** 显存门 12,288 MiB，133 上有 DenseTNT 账本进程就让卡 [C17]。
- **等别人退出、等别人测速：** 噪声和曲线这几份队列里原来就没有这样的等待，所以没有可撤的 [N01]。

## 3 共用领段表

- **表的内容：** 80 段 [C18]，先是 08 的 N2 0.01 m 八段，再是曲线 07、06、08。您只点了曲线段；我把 08 的 N2 0.01 m 也放进来，因为补充 CL1017-35 定了它排在曲线之前，否则 133 只能空等或插队 [N01]。
- **领法：** 表和领取记录放在 139 本地盘。两台都调用同一个领取脚本，它先加锁，再用“文件已存在就失败”的方式建记录，所以一段只有一个主人 [C19]。133 经 ssh 去领；回答丢了就用同一个号再问，得到的还是同一段。
- **实测：** 两台同时去领 80 段，139 领到 74 段，133 领到 6 段，没有重复，没有漏 [C20]。
- **139 上的曲线段：** 仍要等 08 证书读回之后才领 [C21]，这是我们自己主线的排序。
- **一台中途停下：** 它已领的那一段不会自动转给另一台，队列会写报告行 [N01]。

## 4 133 写 NAS

源文件是已作废的 07 float32 段（窗口 3000–3749 的 N1、N1b），858 个文件，12.2 GB [C22]。

| 写法 | 用时 | 占同一段前向 1232 秒（按行数折算）的比例 |
|---|---|---|
| 像现有程序那样逐个写 | 703.7 秒 [C22] | 57% [C04] |
| 6 线程并行写，账本先记在本地 | 413.5 秒 [C23] | 34% [C04] |

- 并行写完后从 NAS 读回，858 个文件没有一个不同，账本也相同 [C24]。
- 133 领到的段因此用新程序 `noise_share.py` [C25]：前向和构造输入的函数照旧，只换写盘方式。三颗种子各用 8 个窗口与现有程序比对，文件逐字节相同 [C26]；中途写失败后续跑，结果也相同 [C27]。
- 生产时每段都记录显卡等写盘的时间。超过该段用时的 5%，133 就不再领新段，并写报告行 [C28]。
- 段先写在 `writing_133` 子目录，核对通过才改成正式名字 [C29]。
- **这些段只有 NAS 上一份**，133 本地没有副本 [N01]。

## 5 时间表（外推，不是实测）

折算办法同补充 CL1017-35 的回报；每段另加 45 秒用于建模型和门槛检查 [C30]。没有计入别的用户负载的变化。

- **起点：** 08 证书按 18:15 的进度外推，12-13 06:59 到 07:46 让出显卡 [C31][C32]。比上次回报的范围窄，落在它靠后的一端。
- 下表按 07:00 起排；若 07:50 才空出，全表后移 50 分钟。

| 内容 | 139 | 133 |
|---|---|---|
| 06、08、07 的 0.1 m | 12-13 07:00–15:03 [C33] | 07:00–14:48 [C34] |
| 07、06 的 N2 0.01 m | 15:03–16:58 [C35] | 14:48–16:40 [C36] |
| 08 的 N2 0.01 m，两台合领 | 12-13 16:40–17:51 [C37] | 同左 |
| 曲线 07、06、08，两台合领 | 12-13 17:41 至 12-14 09:33 [C38][C05] | 同左 |

- 共用的 80 段里，139 约领 42 段，133 约领 38 段 [C05]。
- **空间：** 133 本地盘仍是 249 GB，不增加；133 直接写到 NAS 约 431 GB；139 本地约 755 GB [C05]。

## 6 显存对策

- **133：** 现在空闲 25,621 MiB [C39]，够用。
- **139：** 另有两个别人的进程，占 5,622 [C40] 和 8,902 MiB [C41]。08 证书退出后约空闲 17,476 MiB，比门槛多约 5,200 MiB [N01]。若别人再多占这么多，139 会每 60 秒重试一次，这期间 133 照样从同一张表领段，活不会停 [N01]。

## 7 旧队列的处理

- 上一版的两个等待队列用 `HOLD_REG` 和 `HOLD_CURVES` 停住 [C42][C43]。**这些文件和四个 `HOLD_NEW_SEGMENTS` 都要一直留着**，移除会让同样的段再算一遍 [N01]。
- 最早的 float32 队列在证书结束后，会先做一次它自己的 06 零幅核对，然后停在 HOLD 上退出。这会短暂占用显卡，我没有去停它 [N01]。

## 8 没有做的事

没有删除服务器上的文件，没有向服务器上的任何进程发信号，没有动 08 证书，没有读标签，没有打分。测速和演练的文件约 24 GB 留在 NAS 的 `nas_write_test_20261212` [N01]。

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 03b967d1d27a7965a156cc7bfa2d781cfea853840c69b936c4d3b985c6464765
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_65_share_start.txt | 4 | contains "SQ_START host 139"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_67_share_start.txt | 4 | contains "SQ_START host 133"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 24 | contains "FORWARD 133 segment 3000-3750, N1 and N1b: 1232 s (its share of the seed-07 0.1 m run); the same segment written to the NAS: serial 703.7 s = 57 %, 6 threads 413.5 s = 34 %"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 23 | contains "END both 12-14 09:33 (139 alone it would be 12-15 00:54); shared segments 139 42, 133 38; disk 139 755 GB, 133 249 GB, straight to the NAS 431 GB"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 47 | contains "END both 12-14 10:23 (139 alone it would be 12-15 01:44)"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 22 | contains "RETRY=${RQ_RETRY:-300}"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\curve_queue_r1.sh | 19 | contains "RETRY=${CQ_RETRY:-300}"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 25 | contains "RETRY=${SQ_RETRY:-60}"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 80 | contains "sleep "${RQ_SPACE_S:-3600}""
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\curve_queue_r1.sh | 84 | contains "sleep "${CQ_SPACE_S:-3600}""
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\reg_queue_r1.sh | 77 | contains "a finished segment did not verify within $VERIFY_S s"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 12 | contains "# curves: the seed's program); a difference stops the queue. The next segment starts while the previous one is being checked; a"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\noise_s06_s08\noise_queue_r1.sh | 50 | contains "ok='RUN_RETURNED 0$'"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 4 | contains "#   1 start when the certificate part of this host is computed: "PART_END B done" (133)"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 56 | contains "ready && sleep "$GAP" && ready && return 0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 53 | contains "ready() { ! dense_alive && [ "$(gpu_free)" -ge 12288 ]; }"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\SHARE_TABLE.txt | d9d693d3355884687853fe93e99e97393449fe08e02480bbf30c5be2875a7af9
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\claim_r1.sh | 80afbb9c76436d84c058661c53cd289a0565c0e81625a516138c3d8d8085cf33
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_63_share_job.txt | 56 | contains "CLAIM_TEST rows 80 by 139 74 by 133 6 tokens 80"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 111 | contains "&& f=n2"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | 2 | contains "NAS_WRITE_TEST windows 429 shards 858 bytes 12155075807 write_s 703.7"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | 9 | contains "NAS_WRITE2 windows 429 shards 858 bytes 12155075807 wall_s 413.5"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_66_share_job.txt | 10 | contains "NAS_READBACK2 differing_shards 0 ledgers_equal True"
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share.py | a6ec922a1995c5ce64318f355ceb9906b76c2dfda31c7809f3716384f09d6e5b
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_63_share_job.txt | regex ^SHARE_SAME shards 8 kinds [12]$ | exactly 6
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_63_share_job.txt | regex ^SCASE resume PASS$ | exactly 3
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 14 | contains "holds the card up (write_wait_s + write_drain_s above 5 % of the loop), 133 claims nothing more: report."
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\noise_share_driver.sh | 1026224425c3311c1492e08e70e4a2e3de9b760bb8c74301299a309c386beab7
C30 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\project_s34_r2.py | 16 | contains "OVER = 45"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_RANGE_02.txt | 1 | contains "12.7 h left, card free about 12-13 06:59"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_RANGE_02.txt | 2 | contains "13.5 h left, card free about 12-13 07:46"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 4 | contains "OWN 139 seed 07 reg_0p1m: 12-13 12:22 to 12-13 15:03"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 9 | contains "OWN 133 seed 07 reg_0p1m: 12-13 12:12 to 12-13 14:48"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 6 | contains "OWN 139 seed 06 reg_n2_0p01m: 12-13 16:01 to 12-13 16:58"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 11 | contains "OWN 133 seed 06 reg_n2_0p01m: 12-13 15:44 to 12-13 16:40"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 12 | contains "SHARED seed 08 reg_n2_0p01m: 12-13 16:40 to 12-13 17:51"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\S34_PROJECTION_01.txt | 13 | contains "SHARED seed 07 amp1_0p3m: 12-13 17:41 to 12-13 19:38"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_69_cert.txt | 4 | contains "6492 MiB, 25621 MiB"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_69_cert.txt | 4 | contains "5622 MiB other"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_69_cert.txt | 5 | contains "8902 MiB other"
C42 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_65_share_start.txt | regex ^PARKED \S+: CL1020-34: replaced by share_queue_r1\.sh | exactly 2
C43 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_67_share_start.txt | regex ^PARKED \S+: CL1020-34: replaced by share_queue_r1\.sh | exactly 2
N01 | nocode | 执行方对风险、恢复途径、时刻与取舍的判断；没有做的事的说明
```
