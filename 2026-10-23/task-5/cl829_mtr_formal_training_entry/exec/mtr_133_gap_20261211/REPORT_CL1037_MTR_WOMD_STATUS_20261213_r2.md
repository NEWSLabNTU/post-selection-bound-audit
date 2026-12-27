# MTR WOMD 回报（CL1037）：133 上 06 的零幅核对通过、0.1 m 已算完；其余核对在等卡；两台预计 12-14 20:51 到 12-15 06:18 之间跑完，前提是先解决 133 的空间门槛

Tier 1 - 若写错，两台的排程会按错的时刻安排，或 133 的队列在空间门槛前停住没人知道；恢复途径：噪声段不读标签，从已落盘处接着算，主线账本没有碰 [N01]。
Action: none

写于 2026-12-13 10:48，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：把关 CL1037 第 3、4 节 [C01]。读数来自两台服务器上自己记录的快照（139 到 10:06，133 到 10:11），10:39 取回；139 的时钟比本机慢约 3.5 分钟。本件取代同目录未带 r2 的那一稿：门禁拒绝了它，因为两行程序摘要缺标签，内容没有变 [N01]。

## 0 要您定的一件事

**DenseTNT 08 主账本结束并验收后，请允许我把 133 噪声目录里给它预留的 29.0 GB 取消。**

- 不取消的后果：133 自己还剩 16 段。空间门槛一直要求另留这 29.0 GB，DenseTNT 写完以后也不扣减。按现在的剩余空间推算，第 16 段过不了门槛；DenseTNT 若再写到 29.0 GB，第 13 段起就过不了 [C02][C03]。
- 过不了时队列每 60 秒重试，不会报停，也不会去领共用的 80 段 [C04]。那时共用段只能由 139 独自做完，总结束要到 12-15 20:02 至 21:21 [C05]。
- 取消后 16 段约需 182 GB，133 现在剩 206.9 GB，放得下 [C02][N01]。
- 时限：最早约 12-13 18:00 就会碰到这个门槛 [N01]。
- 没选的办法：把 06 的 N2 0.01 m 在 133 的四段改由 139 算。它不动预留，但 139 要多做约 1 小时，而且要改已挂的队列 [N01]。
- 如果 DenseTNT 噪声随后也要用 133 的这块盘，请告诉我该留多少，我按您给的数改 [N01]。

## 1 三颗、两台的零幅 32 窗核对

| 种子 | 133 | 139 |
|---|---|---|
| 06 | **通过**：32 窗、11,603 个动作逐位相同，差异行 0，两个对照都按要求判出不同 [C06] | 还没跑，等 08 证书让出卡，约 12-14 02:08 至 03:27 [C07][C08] |
| 08 | 还没跑，等 DenseTNT 08 主账本结束 [C09] | 还没跑，排在 06 的 0.1 m 之后 [C07] |
| 07 | 还没跑，排在 08 的 0.1 m 之后 [C09] | 还没跑，排在 08 的 0.1 m 之后 [C07] |

06 的原始输出在 133 的 `/var/tmp/thsxw_mtr_womd06_133_curves_20261212/zero_reg_01.log`，本机副本在 `records\ssh133_82_fetch_now.txt`。

133 上 06 的 0.1 m 四段已全部算完（02:19），四段都过了核对，NAS 上都有副本 [C10][C11]。之后 133 按您定的次序给 DenseTNT 让卡，没有再起新段 [C09]。

## 2 正式段启动记录里的程序摘要

133 已完成的四段，启动记录里的两个摘要都与 CL1037 的 C20、C21 相同 [C12]：

- `noise_reg.py`：4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89 [C51]
- `noise_curve.py`：589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 [C52]

139 还没有正式段 [C13]。

## 3 新队列接手的那一行

133：`2026-12-13T00:08:39+08:00 SQ_TURN PART_END B done 3645` [C14]。

- 它是按 08 证书 B 段正常结束接手的，没有用手工文件。旧的 float32 队列随后在 00:18:45 因 HOLD 停下，没有起过任何段 [C15][C16]。
- 139 的新队列还在等证书，没有接手 [C07]。

## 4 08 证书的速度与结束时刻

133 的 B 段已在窗口 3645 按分界结束。0 到 3644 窗由 139 独自做，到 10:02 已存到第 1994 窗；两段合计完成 71.6% [C17]。

| 139 的时段 | 动作/秒 | 照此速度的结束时刻 |
|---|---|---|
| 12-12 17:00 到 12-13 10:02 | 15.64 | 12-14 01:57 [C18] |
| 12-12 18:15 到 12-13 10:02 | 15.43 | 12-14 02:10 [C19] |
| 12-13 08:03 到 10:02 | 14.29 | 12-14 03:27 [C08] |

**我用 12-14 02:08 到 03:27。** 我昨晚先报的 12-13 08:34 是错的：当时没有算进两台的分界已经定死。00:50 改报的 01:06 到 01:39 也偏早，因为夜里速度又降了一些 [N01]。

**两台的总结束时刻（外推，假设第 0 节的空间问题已解决）：**

| 情形 | 登记的噪声（0.1 m 与 0.01 m，三颗）全部算完 | 连曲线全部跑完 |
|---|---|---|
| DenseTNT 08 约今天 12:00 结束，133 照领共用段 | 12-14 12:06 至 13:25 | 12-14 20:51 至 21:31 [C20] |
| DenseTNT 08 在 12-13 22:06 至 12-14 06:22 结束，133 照领 | 12-14 12:06 至 14:23 | 12-15 01:41 至 06:18 [C21] |
| 133 做完自己的项目就改做 DenseTNT 噪声，共用段全由 139 做 | 12-14 13:55 至 15:14 | 12-15 20:02 至 21:21 [C05] |

- CL1023 的 12-14 17:28 至 21:43 用的是我旧的证书时刻，请以上表为准 [N01]。
- 第二行用 CL1023 的 20.4 到 28.4 小时，从它在 133 上开跑的 01:42 到 01:58 之间起算 [C22]。
- 第一行是推断。133 根分区在我们停写以后每小时少约 3.0 GB，到 10:11 已少 23.5 GB，而 07 那份主账本总共 29.0 GB [C23]。如果少掉的都是 DenseTNT 写的，它中午前后就会写满同样的量。我没有看它的目录，请您用那条线的进度核对 [N01]。
- 段的耗时用 07 的旧段推算；133 上 06 的实测只用了推算的 84%，所以实际可能更早 [C24]。

## 5 139 上 07 旧 float32 结果的路径

`/var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise`（139）

- 里面是四段 `seg_0000_0750` 到 `seg_2250_3000` 的收据与日志，共 41 个文件、2,234,891 字节，没有分片 [C25]。
- 分片数据在 NAS 的 `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments`，旁边已有作废说明 `SUPERSEDED_float32_20261212.json` [C26]。
- 我没有动它。您把路径加进可写范围后，我改名挪进作废目录，不删除 [N01]。

## 6 两问的答复

**问 1：MTR 的复现登记和 WOMD 附录。** 两份都**尚待制定**，没有生效版本。

- 现有的是已签字的设计页 `T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md` [C27]。它写明：MTR 自己的复现计划在签字之后写，第一个 MTR 标签之前冻结 [C28]；MTR 在 WOMD 上随 WOMD 的读数另行登记 [C29]。
- 冻结的 WOMD 附录 04 里没有出现 MTR，不覆盖它 [C30]。
- 按文件名找过：T5 下的 cl829（全部）、cl1017、cl1020、cl783、cl788、cl786、cl671、cl428、cl275、cl436 的 `k31_cl1027\mtr` [N01]。

**问 2：`scientific_ledger=false`。** 它是程序里写死的值，**不表示账本有问题，也不能用来判断一份账本是不是正式账本**。

- 来源是无标签预测入口 `entry.py` 第 148 行 [C31]；06、07、08 的 WOMD 生产程序都照抄了这一项 [C32][C33][C34]。
- nuPlan 线的写法不同：用途是生产才写 true [C35]，它的打分工具见到不是 true 就拒绝 [C36]。这些工具若搬到 WOMD，会拒收三颗账本。

| 种子 | 放行 | 正式账本回读 |
|---|---|---|
| 06 | 负责人 12-09 14:00 放行 [C37] | 5858 窗、3,150,786 动作，通过 [C38] |
| 07 | **没有找到放行原件** | 5858 窗、3,150,786 动作，通过 [C39] |
| 08 | 派发 CL1017：“发出即放行这两份账本” [C40] | 5858 窗、3,150,786 动作，通过 [C41] |

- 07 的账本 12-10 16:25 在 139 开跑 [C42]，那时由 Codex 接手，12-11 的清单已记过没有见到原件 [C43]。找过：cl829 的 `label_free_throughput_20261206\womd` 与 `server_todo_womd_20261211`、cl1017、cl1020、台账快照 12-11 15:30 至 12-12 17:39 [N01]。
- “哪一份记录确认这三颗可用于登记读数”：**没有找到**，找的是上面两处列出的目录 [N01]。
- 建议：不改账本头，因为摘要已被后面的文件绑定。由您在 MTR 的 WOMD 登记里按摘要点名三份正式账本，读取器核摘要和回读记录，不看这个字段。07 的放行请一并补认。需要的话，我先交一张三份账本的路径与摘要表 [N01]。

## 7 CL1023 另外要的

- **噪声进程的显存：** 最大读到 6,754 MiB（三次快照，每次 10 个读数；是抽样，不是严格峰值）[C44]。
- **12,288 MiB 的出处：** 我能查到的最早一处是 12-11 的交付第 17 行 [C45]。那是我定的工程数，没有推导。现在不必改：夜里别人在 139 上占得最多时，证书退出后仍会空出约 13,572 MiB [C46][N01]。
- **队列演练第一次没有全过：** 139 上三个案例失败 [C47]，原因是演练目录缺 08 证书的回读文件；补上后全过 [C48]，队列程序没有改。补充 34 的回报应当写而没写 [N01]。
- **补充 34 里“133 只能空等或插队”那句不准** [C49]，以 CL1023 的说法为准 [N01]。
- **给 DenseTNT 线的一条：** 它开跑后最多 37 分钟里，我的 06 最后一段还在同卡上跑，02:19 结束。它的首小时速度若偏低，请扣除这一段 [C22][C10]。

## 8 没有做的，和接下来

- 没有读标签，没有打分，没有删除服务器文件，没有给任何进程发信号，没有改队列和 HOLD 文件 [N01]。
- PC 在 03:29 左右自动重启，我设在 PC 上的 08:10 和 10:00 两次取数没有执行。服务器自己的记录没有中断，两台各 19 次快照都正常 [C50]。
- 下次读数：今天晚上和 12-14 早上各一次。零幅核对、核对 T 或段核对有任何一项不过，队列会自己停，我读到就立即报告 [N01]。

```claims
C01 | sha | T5\cl1037_gate_supp35_mtr_womd_noise_reg\GATE_CL1037_SUPP35_MTR_WOMD_NOISE_REG.md | e8df3891096fce20032260d635d2160e0f65a50a55f8f416fcd5f80d3980d346
C02 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_NOW_01.txt | 5 | contains "start 206.9 GB; 15 of 16 pass, stops before seed 06 N2 0.01 m 3000-3750"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_NOW_01.txt | 6 | contains "start 201.4 GB; 12 of 16 pass, stops before seed 06 N2 0.01 m 5250-5858"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\share_s34\share_queue_r1.sh | 88 | contains "NOISE_DRIVER_SPACE_LOW*) every "SQ_SPACE_LOW $row: $why"; sleep "$RETRY""
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 16 | contains "RANGE 139only dense_late registered noise 12-14 13:55 to 12-14 15:14; everything 12-15 20:02 to 12-15 21:21"
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | regex ^ZERO_N2_COMPLETE \{"actions": 11603, "all_windows_bitwise_equal": true, "argmax_probs_flips_total": 0, "controls_failed_as_required": true.*"windows": 32 | exactly 11
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_82_fetch_now.txt | 629 | contains "2026-12-13T09:10:24+08:00 SQ_WAIT the seed-08 certificate part (running)"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_03.txt | 9 | contains "rate 14.29 end 12-14 03:27"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 881 | contains "2026-12-13T09:19:12+08:00 SQ_WAIT card free_mib 31251 dense yes"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 166 | contains "2026-12-13T02:19:01+08:00 SQ_ITEM_COMPUTED 06 reg_0p1m"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 934 | contains "COMPUTED 4 CLAIMED 0 VERIFIED_LOCAL 4 NAS_COPIES 4"
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | regex ^START_CODE \S+ noise_curve\.py:589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18 noise_reg\.py:4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89 $ | exactly 4
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_82_fetch_now.txt | 668 | contains "COMPUTED 0 CLAIMED 0 VERIFIED_LOCAL 0 NAS_COPIES 0"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 19 | contains "2026-12-13T00:08:39+08:00 SQ_TURN PART_END B done 3645"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 939 | contains "NQ_STOP seed 06: NOISE_DRIVER_HOLD next seg_5250_5858"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 963 | contains "OLD_QUEUE_SEGMENTS 0"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_03.txt | 2 | contains "A at 12-13 10:02 window 1994 actions 1135810 left 896065 both parts 71.6 %"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_03.txt | 3 | contains "rate 15.64 end 12-14 01:57"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CERT_END_A_03.txt | 4 | contains "rate 15.43 end 12-14 02:10"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 11 | contains "RANGE both dense_early registered noise 12-14 12:06 to 12-14 13:25; everything 12-14 20:51 to 12-14 21:31"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 8 | contains "RANGE both dense_late registered noise 12-14 12:06 to 12-14 14:23; everything 12-15 01:41 to 12-15 06:18"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 29 | contains "DenseTNT ledger started on 133 between 12-13 01:42 and 01:58 and takes 20.4 to 28.4 h"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\SPACE_NOW_01.txt | 4 | contains "USED since 02:28: 23.5 GB; the whole seed-07 ledger directory of DenseTNT is 29.0 GB"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\PROJECTION_NOW_02.txt | 1 | contains "measured loops 7712 s, model 9188 s, ratio 0.84"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_71_now.txt | 25 | contains "SUB /var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise files 41 shards 0 bytes 2234891"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_71_now.txt | 49 | contains "s07_noise_0p1m_20261212: segments SUPERSEDED_float32_20261212.json"
C27 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C28 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 261 | contains "在本页签字之后写，第一个 MTR 标签之前冻结"
C29 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 302 | contains "MTR on WOMD is registered with MTR's WOMD readings"
C30 | output | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | regex MTR | exactly 0
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\label_free_entry\work\entry.py | 148 | contains "'scientific_ledger': False"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | 91 | contains ""scientific_ledger": False"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\womd_production_s07_139_20261210.py | 111 | contains ""scientific_ledger": False"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\womd_production_s08_r2_TEMPLATE.py | 108 | contains ""scientific_ledger": False"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\chain_r3\noise\ledger_4090_r3.py | 417 | contains "'scientific_ledger': job['purpose'] == 'production'"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\delta\delta_mtr_lock.py | 57 | contains "header['scientific_ledger'] is not True"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR_WOMD06_PRODUCTION_WALK_EVIDENCE_20261209_EN.md | 3 | contains "2026-12-09 14:00:46 Taipei"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh241_s06_mainline.txt | 8 | contains "READBACK_PASS formal 5858 3150786"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_03_size_stdout.txt | 9 | contains "READBACK_PASS formal 5858 3150786"
C40 | line | T5\cl1017_ndp08_243_and_118_reuse\DISPATCH_CL1017_MTR_WOMD08_LEDGERS.md | 11 | contains "发出即放行这两份账本"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_41_formal_A.txt | 15 | contains "READBACK_PASS formal 5858 3150786"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_03_size_stdout.txt | 8 | contains "LEDGER_STAGE_START formal 2026-12-10T16:25:12+08:00"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md | 75 | contains "139 的 07 账本，放行原件本会话都没有见到"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh133_82_fetch_now.txt | 99 | contains "NOISE_PROCESS_MEMORY readings 10 largest_mib 6754"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\DELIVERY_CL1017_07_STEP1_ZERO_20261211.md | 17 | contains "卡上空闲不到 12,288 MiB 时就等"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_82_fetch_now.txt | 88 | contains "24982 MiB, 7128 MiB"
C47 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_63_share_job.txt | regex ^QCASE Q\d+ FAIL  | exactly 3
C48 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_64_share_job.txt | regex ^SHARE_QUEUE_REHEARSAL_ALL_PASS$ | exactly 1
C49 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP34_SHARED_QUEUE_RECORD_20261212_r2.md | 33 | contains "只能空等或插队"
C50 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_82_fetch_now.txt | regex ^SNAPSHOT_END \d+ rc 0$ | exactly 19
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reg_s35\noise_reg.py | 4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\noise_curve.py | 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18
N01 | nocode | 执行方对风险、恢复途径、外推、取舍与建议的判断；没有做的事的说明；搜索范围
```
