# CL829 nuPlan 无标签吞吐实测（尝试 a1，142 GPU1，highest）：正式报告

Tier 1 - 若读错，统筹会按错的前向卡时排 12/29 前的评估；恢复途径：原始输出与验收记录都在本目录，可以重算。
Action: none

写于 2026-12-12 10:12，CL829 MTR nuPlan 执行会话。派发 9b8671ff。收件：负责人，转审查（6）、科研（6）。

## 0 结论

1. **实测成立。** 验收 19 行全部 PASS [C01]。评估精度三处都是 highest [C02]，真实权重是 06 第 40 轮，不读标签。S4 未来字段核对通过，五段账本读回都一致 [C01]。
2. **证书比预估慢，成为关键路径：**
   - 正式账本，批 128：236.1 动作/秒 [C03]。
   - 单动作证书，单进程：7.33 动作/秒 [C04]。
   - 按 2,563,170 个开发动作折算 [C05]，每颗正式账本 3.02 卡时，证书 97.09 卡时，合计 100.10 卡时 [C06]。链长报告（80b1ef6b）里借用的是 2.17 加 66.23 卡时，偏乐观；那两个值用 medium 精度、在 MIG 上测。
3. **对 12/29 的影响（甲案，新锚点）：** 单进程证书、只用 GPU1，接标签在 01-03 17:33 至 01-07 23:08，赶不上。要赶上，证书须并发或多用一张卡，见第 3 节 [C07]。
4. **两条限制（负责人 12-06 要求在正式报告里标明）：**
   - 噪声 N1、N1b、N2 是替身构造，不是登记的编号与幅度 [C08]。读数只说明这类前向的成本。
   - 只有一个窗口（3,256 个动作）反复跑，是热缓存读数，不含逐窗读输入的开销 [C09]。全量会更慢一些，慢多少没测。

## 1 运行事实

- 起跑：CL1008 等待程序在 WF WOMD 06 训完、GPU1 空出后自动调用，时刻 00:14:44，启动脚本 rc 0 [C10]。
- GPU 段：00:14:49 至 00:46:53，共 1924 秒，硬上限是 2670 秒。tp_rc 0，回读 rc 0 [C11]。
- 释放：退出时 GPU1 上没有计算进程，显存 1 MiB [C12]。之后 GPU1 由 Wayformer WOMD 08 训练接上 [C13]。
- 取回：tar 摘要 c662d6d9…，142 上的文件未改 [C14]。

## 2 各段读数

速度为端到端：完成的动作数除以到最后一次写出的墙钟时间，含编辑、前向、写出。

| 段 | 批 | 重复 | 端到端动作/秒 | 只算前向 | 说明 |
|---|---|---|---|---|---|
| 正式账本 | 128 | 35 遍 × 3,256 | 236.12 [C03] | 259.95 | 真实管线写账本 |
| 单动作证书 | 1 | 1 遍 × 3,256，444 秒 | 7.33 [C04] | 7.36 | 单进程；再跑一遍会超出本段目标时长，所以只跑了一遍 |
| N1（替身） | 128 | 12 遍 × 3,224 | 236.90 [C15] | 259.53 | |
| N1b（替身） | 128 | 11 遍 × 3,224 | 203.61 [C16] | 262.94 | 编辑占的时间较多 |
| N2（替身） | 128 | 12 遍 × 3,256 | 239.65 [C17] | 263.60 | |

与 CL722（11-29，142 MIG，medium，未训练权重）比：
- 批 128：328.4 对 236.1；
- 单进程证书：10.75 对 7.33 [C18]。

差别可能来自精度（highest 用全精度 FP32）、卡（整卡对 MIG）、真实权重和确定性设置。这次没有拆开测，不能归到某一项。

噪声每颗登记 30,051,639 个输入 [C19]。按三路替身速度折算，约 34.8–41.0 卡时；三路各占多少输入，本次没有查。

## 3 对链长的影响

锚点用今早 142 的实际进度 [C20]：
- WF WOMD 06 于 00:13:22 训完；
- WF WOMD 08 已在 GPU1 上训到第 20 轮，外推约 12-15 00:52–02:45 训完；
- WF WOMD 07 外推约 12-13 14:34–15:25 训完。

| 开发集前向用的卡 | 证书跑法 | 接标签（快至慢） | 12/29 |
|---|---|---|---|
| 只用 GPU1 | 单进程（实测） | 01-03 17:33 至 01-07 23:08 | 赶不上 [C07] |
| GPU1 与 MIG | 单进程（实测） | 12-27 02:52 至 12-31 14:37 | 跨线 [C21] |
| 只用 GPU1 | 8 进程（推断） | 12-27 15:00 至 12-31 20:35 | 跨线 [C22] |
| GPU1 与 MIG | 8 进程（推断） | 12-23 13:37 至 12-28 01:19 | 赶得上 [C23] |

- “8 进程”的速度没有在 highest 下测过。它是把 CL722 的 8 进程与单进程之比（25.92/10.75）乘到实测值上推断的，约 17.7 动作/秒。
- MIG 上的速度也假定与 GPU1 相同，没有测。
- 若 7b 要求留出证书，三颗还要加 224.6 卡时（8 进程，推断）到 541.5 卡时（单进程）[C24]，12/29 前做不完。
- S1、S2、S4 的时长沿用链长报告 v02 的假设与 AutoBot 先例。

## 4 建议（需要负责人或统筹定）

1. **在 highest 下测一次证书并发。** 最近的空档是 MIG：WF WOMD 07 约 12-13 14:34–15:25 训完，之后、MTR 08 的 MIG 验收之前，用 8 进程跑单动作证书，不超过 15 分钟。需要放行。
2. **定 GPU1 与 MIG 能否一起做评估前向。** 两处同时用时，单进程证书的接标签落在 12-27 02:52 至 12-31 14:37，跨过截止 [C21]；只用 GPU1 则赶不上 [C07]。
3. **早定留出证书的范围。** 计划把它留在 7b 里定 [C25]；若要求，链上会多出 200 卡时以上。

## 5 记录

- 验收：records/accept_tp_a1_out.txt；各段结果：records/show_segments_a1.txt；取回文件：fetched_a1/。
- 等待与早晨回读：exec/gpu1_handover_cl1008_20261211/records/read_waiter_cl1008_morning.txt。
- 链长重算：exec/nuplan_chain_estimate_20261211/tools/chain_estimate_03.py 与 records/chain_estimate_03_out.txt。

```claims
C01 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\accept_tp_a1_out.txt | regex ^(SUMMARY rows=19 fail=\[\]\|T2\.id  PASS .*\|T1\.4   PASS .*"s4_pass": true.*)$ | exactly 3
C02 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\accept_tp_a1_out.txt | regex ^T1\.4   PASS .*"formal_precision": "highest".*"matmul_precision": "highest".*"torch_reported": "highest" | exactly 1
C03 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | regex ^formal .*"completed_repetitions": 35,.*"r_end_to_end_rows_per_s": 236\.12095493101373, "r_forward_only_rows_per_s": 259\.9538 | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | regex ^certificate .*"completed_repetitions": 1,.*"r_end_to_end_rows_per_s": 7\.333364218507721, "r_forward_only_rows_per_s": 7\.3621.*"stop_reason": "next_repetition_would_overrun" | exactly 1
C05 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex ^NUPLAN_DEV K=31 batch=128 ..actions.: 2563170, | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex ^E1p .*formal 3\.02 \+ certificate 97\.09 = 100\.10 GPU-h/seed | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex ^  E1p .* GPU1 only . dev forwards end 01-01 (10:45 . label join 01-03 17:33\|12:38 . label join 01-07 23:08) . after 12/29$ | exactly 2
C08 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\PREP_REPORT_TP_NUPLAN_20261206.md | 50 | contains "噪声段是替身构造"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\PREP_REPORT_TP_NUPLAN_20261206.md | 51 | contains "读数是单窗热缓存估计，不代表全量供数"
C10 | output | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\records\read_waiter_cl1008_morning.txt | regex ^\{"called": true, "event": "FINAL", "launch_rc": 0, .*"outcome": "CALLED" | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\records\read_waiter_cl1008_morning.txt | regex ^(t_start_unix: 1797005689\.639082980\|t_exit_unix: 1797007613\.814643307\|CHAIN_DONE\.json: \{"started": true, "tp_rc": 0, "readback_rc": "0"\}\|HARD_LIMIT_S 2670 ORIGIN none)$ | exactly 5
C12 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\accept_tp_a1_out.txt | regex ^T4\.2   PASS .*"apps_lines": \["pid, used_gpu_memory \[MiB\]"\].* 1 MiB, 21 %" | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\records\read_tp_results_01_out.txt | regex ^/home/thsxw/cl464/venv310/bin/python -B /home/thsxw/wf_train/entry/train_entry\.py --config /tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1 | exactly 1
C14 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\unpack_fetch_a1.txt | regex ^TAR bytes=276480 sha256=c662d6d919e7d1e6f91a9cc0e818d20d5c2d14f9533812eff64f25058a4409e5 | exactly 1
C15 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | regex ^N1 .*"r_end_to_end_rows_per_s": 236\.89611286717297, "r_forward_only_rows_per_s": 259\.5306 | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | regex ^N1b .*"r_end_to_end_rows_per_s": 203\.6078736978352, "r_forward_only_rows_per_s": 262\.9443 | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | regex ^N2 .*"r_end_to_end_rows_per_s": 239\.64604801476915, "r_forward_only_rows_per_s": 263\.5976 | exactly 1
C18 | output | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | regex ^. MTR . 1 . complete . 23\.9999 . 258 . 10\.75 | exactly 1
C19 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7149 | contains "30,051,639 evaluated inputs/颗"
C20 | output | T5\cl471_wayformer_training\remote\ssh142_log\2635_10.2.15.142\stdout.txt | regex ^(\{"batch_idx":2806,"epoch":91,"global_step":344897,\|\{"batch_idx":629,"epoch":20,"global_step":72849,\|-rw-r--r-- 1 thsxw users +1627 2026-12-12T00:13:22 run_end_record\.json) | exactly 3
C21 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex ^  E1p .* GPU1 \+ MIG . dev forwards end 12-25 (04:28 . label join 12-27 02:52\|12:31 . label join 12-31 14:37) | exactly 2
C22 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex ^  E8 .* GPU1 only . dev forwards end 12-25 (08:12 . label join 12-27 15:00\|10:05 . label join 12-31 20:35) | exactly 2
C23 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex ^  E8 .* GPU1 \+ MIG . dev forwards end 12-21 (15:13 . label join 12-23 13:37\|23:13 . label join 12-28 01:19) . before the end of 12/29$ | exactly 2
C24 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex held-out certificate 1 process 541\.5, 8 processes 224\.6 GPU-h$ | exactly 1
C25 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Held-out certificate scope decided there."
```
