# MTR WOMD（241 线）：12/29 前还要在服务器上做的事（清单）与三颗种子的训练状态

Tier 1 - 若写错，统筹会按错的工期或错的前置排卡；恢复途径：本件只读，各行附依据，实测一出即可替换。
Action: none

写于 2026-12-11 15:28，CL829 MTR WOMD 执行会话。收件：科研（6）。

范围：只读、不占卡、不读真值 [N01]。今天的服务器读取共六次，都只看进度、进程和目录 [N01]：
- 241：#6795（15:14）、#6796（15:18），走 ssh_log 包装器 [C06][C40]；
- 139：一次（15:17）[C19]；
- 133：三次（15:18、15:19、15:23）[C42][C15]。

139 和 133 不在包装器的主机表里，所以用 ssh 直连，输出存在本目录 records\ 下 [N01]。

“本线”只指 MTR WOMD，MTR nuPlan 由另一个执行会话负责 [N01]。12-09 至 12-11 上午，本线的续跑和账本生产由 Codex 接手 [C36]。本会话今天读了它留下的记录和服务器现状，没有逐步核它的过程 [N02]。时间都是台北时间 [N01]。

用时依据分四种 [N01]：
- **实测**：本线自己的读数 [N01]；
- **推断**：由别的读数换算 [N01]；
- **估计**：假设 [N01]；
- **估不了**：写明缺什么 [N01]。

## 1 三颗种子的训练状态

| 种子 | 状态 | 卡 | 结束时间 / 预计结束 | 依据 |
|---|---|---|---|---|
| 20261006 | 已完成，40/40 轮，步 76040；a0016 退出码 0 [C01][C02] | 241 GPU1（已让出） | 12-07 21:14:03 结束 [C01] | 实测 [C01] |
| 20261007 | 已完成，40/40 轮；第 8 次尝试 a0008 退出码 0，seed_complete 已写 [C03] | 241 GPU1（已让出） | 12-10 13:01:45 结束 [C03] | 实测。前 7 次尝试都以退出码 1 停，都从最后归档的检查点续跑 [C04][C05] |
| 20261008 | 在训：15:14 读数为第 22 轮第 2807 批、全局步 40623，前 21 轮已完成；当前是第 2 次尝试 a0002 [C06][C07] | 241 GPU1 | 不再停：12-12 10:58 至 13:25 [C07]；中途再停：不确定 [N03] | 推断：最近六轮每轮 64–71 分钟（看守日志，10 分钟分辨率）；a0002 含启动的平均为每轮约 71 分钟；剩 35417 步，约 19 轮 [C07] |

- 08 第 1 次尝试 a0001 于 12-10 23:11 在第 9 轮停，退出码 1 [C08]。12-10 23:18 起，a0002 从第 8 轮检查点（步 15208）续 [C08][C39]。
- a0001 的停因本会话没有读 [N02]。续起它的看守程序，本地副本只在 CUDA 启动超时时续跑 [C09]。
- 08 还会停几次、停在哪里，估不了 [N03]。参照：07 在 40 轮里停了 7 次 [C04][C05]，08 已训 21 轮、停 1 次 [C08]。
- 每停一次要多花两部分 [N04]：
  - 最多一轮重算，约 1 小时 10 分；
  - 加续跑间隔。07 的续跑间隔：看守程序续起的 2–8 分钟；人工续起的 10 与 31 分钟；夜里无人一次 537 分钟（12-09 02:59 至 11:56）[C10]。
- 241 上 08 还剩一次自动续跑额度：extra 看守在跑、额度未用；原看守的那一次已经用掉 [C11][C38]。

## 2 各颗无标签账本的现状

| 种子 | 正式账本（批 128） | 证书账本（单动作） |
|---|---|---|
| 06 | 已完成并验证，241 GPU0，5858 窗、3150786 动作 [C40] | 分三段 [C41][C42][C15]：<br>- 241 前缀：零基 [0,718)，已存 718 窗；241 上的运行两次被终止（退出 143），最后一次在 12-10 19:52。<br>- 133 尾段：[5108,5858)，750 窗、399982 动作，已归档验收。<br>- 133 中段：[718,5108)，第 1、2 段已验收，第 3 段在跑。 |
| 07 | 已完成并读回，139 GPU0，5858 窗、3150786 动作 [C19] | 在跑，139 GPU0，15:14 已存 4033/5858 窗 [C19] |
| 08 | 未开始（训练未完）[C06] | 未开始 [C06] |

## 3 12/29 前还要在服务器上做的事

| # | 做什么 | 哪台机、哪张卡 | 前置条件 | 预计用时及依据 | 读真值 / 签字 |
|---|---|---|---|---|---|
| 1 | 08 训练跑完余下约 19 轮 [C07] | 241 GPU1；15:14 另有 11255 MiB 空 [C12] | 在跑 [C06] | 推断：不再停时 12-12 10:58 至 13:25 结束 [C07] | 不读真值；不需新签字 [C13] |
| 2 | 08 再停时续跑：先用 extra 看守的那一次额度 [C11] | 241 GPU1 | 停因是 CUDA 启动超时、检查点已归档、GPU1 空出至少 22528 MiB [C09][C43] | 每次：最多一轮重算约 1 小时 10 分 [N04]，加续跑间隔 2–8 分钟（实测，07 由看守续起的三次）[C10] | 不读真值；额度用完后若再停，怎么办见第 4 节第 1 条（两份记录不一致）[C13][C14] |
| 3 | 08 终态核对：退出码 0、40 轮、第 1–40 轮链、NAS 副本回执 [C14]；两个 tmux 看守见到终态后自行退出 [C44] | 241 CPU | #1 | 估计：分钟级 [N05] | 不读真值；不需签字 [N05] |
| 4 | 06 证书中段 [718,5108) 跑完 [C15] | 133 GPU0 | 在跑 [C15] | 推断：剩 1200364 动作；按已跑三段的实测速度 14–31 动作/秒，需 10 h 36 min 至 23 h 47 min，即 12-12 01:47 至 14:58 [C16]。三段速度相差一倍多，原因本会话没查 [N06] | 不读真值；在跑，放行原件本会话没有见到 [N07] |
| 5 | 06 证书整份验收：241 前缀 718 窗、133 中段、133 尾段合起来覆盖 5858 窗、3150786 动作，无洞无重叠 [C18][C41] | 主机未定 [N08] | #4 | 估不了：拼合与整份验收的程序本会话没有见到 [N08]。参照：06 正式账本在 241 CPU 整份验证用 21 分钟（实测）[C17] | 不读真值；交接写明“不能凭单段 PASS 宣布整份交付”[C18] |
| 6 | 07 证书跑完并验收 [C19] | 139 GPU0 | 在跑 [C19] | 推断：余 1825 窗，按窗口数线性外推需 9 h 18 min 至 9 h 35 min，即 139 时钟 12-12 00:32 至 00:49 [C20]。验证另计；07 正式账本连验证共 1 h 38 min（实测）[C20] | 不读真值；在跑，放行原件本会话没有见到 [N07] |
| 7 | 06 证书中段与尾段、07 两份账本从 133、139 迁到长期存放处，并与 241 上的评估分片会合 [N09] | 139 /var/tmp、133、241 [C45][C15] | #4、#5、#6 | 估不了：缺搬运路线，也缺主机间的实测速度 [N09]。体量推断：设计页按每颗两份约 90 GiB [C21] | 不读真值；路线要定。WOMD 评估分片不离开 241 [C22] |
| 8 | 08 正式账本（批 128）[N10] | 卡未定。台账排 241 GPU1 在 MTR WOMD 08 训完后优先给 AutoBot WOMD 多对象前向，133 GPU0 在证书算完后由统筹排 [C23] | #3；08 的生产入口绑定（可照 07 在 139 的做法）[C24]；生产放行 | 实测参照：06 在 241 GPU0 为 2 h 28 min 加验证 21 min [C17]；07 在 139 连验证 1 h 38 min [C20] | 不读真值；须负责人放行 [N10] |
| 9 | 08 证书账本（单动作）[N10] | 同 #8 | #8 | 推断：单进程 27 h 18 min（133 尾段速度）至 30 h 46 min（139 的 07 证书速度）；按 133 中段最慢的一段算，62 h 26 min [C25]。241 GPU0 上 06 证书实测只有 3–5 动作/秒 [C26]，放在 241 估不了 [N11]。06 有分段并跑的先例 [C15] | 不读真值；须负责人放行 [N10] |
| 10 | 08 账本迁到 241 [N09] | — | #8、#9 | 估不了（同 #7）[N09] | 不读真值；不需签字 [N09] |
| 11 | MTR WOMD 噪声 N1、N1b、N2 的无标签预测，三颗 [C28] | 卡未定 [N12] | 12-07 台账记“WOMD 噪声先拿吞吐再定”[C27]；12-09 吞吐实测之后的决定，本会话没有见到 [N12] | 推断：文档基准每颗 36420498 个输入 [C28]，按 241 GPU0 短测的 442–475 行/秒 [C29]，每颗 21 h 18 min 至 22 h 53 min，三颗 63 h 55 min 至 68 h 38 min [C30]。短测在高负载的 241 上测得，而 241 上的证书生产比短测慢得多 [C26]；噪声会不会同样变慢，不确定 [N11] | 预测不读真值；须负责人放行 [N10] |
| 12 | MTR WOMD 打分：每颗一次读取，噪声在同一次里 [C31] | 241 CPU [C22] | 该颗正式、证书、噪声预测都已在 241；MTR WOMD 读法登记与读取器的冻结状态本会话没有核 [N13]；访问放行与访问日志 [N13] | 估不了：没有 MTR WOMD 打分的计时 [N13] | 读 WOMD 真值；须负责人签字放行 [N10] |

## 4 不确定处

1. **08 第二次再停时怎么办，两份记录不一致** [C13][C14]：
   - 12-07 19:4x 用户规则：“遇到 CUDA 启动超时就从最后一个已归档的检查点续跑，绝不重跑”，并且“不必逐次请示，事后记录即可”[C13]；
   - 12-11 交接对 08 写的是“不另加额度或手动重启”[C14]。
   
   本会话照哪一条办，须统筹定 [N14]。
2. **08 的结束时间：** 只在不再停时成立 [N03]。
3. **06 证书中段的速度：** 三段实测分别为 14、15、31 动作/秒 [C16]，所以 #4 项给的是区间 [N06]。
4. **139 的时钟：** 比本机慢约 3 分钟 [C34]。#6 项的时刻按 139 时钟写。
5. **241 GPU0：** 15:14 时的两个计算进程都不是本账户的，利用率 100 [C35]。
6. **放行原件：** 133 的 06 证书中段、139 的 07 账本，放行原件本会话都没有见到 [N07]。这两项是在 Codex 接手期间开的 [C36]。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\night_watch_20261207\NOTE_20261207_2115_06_DONE_07_STARTED.md | 5 | contains "prev_seed_exit exit_code 0 at 2026-12-07T13:14:03Z (21:14:03 local)"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\READINESS_20261209.md | 2 | contains "Seed-06 a0016 terminal reports finished 40/40, step 76040"
C03 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^WORK 20261007 \{"child_alive": false, "child_exit": \{"exit_code": 0, "observed_utc": "2026-12-10T05:01:45\.215860\+00:00"\}.*"seed_complete": true.*"work": "f708"\}$ | exactly 1
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^WORK 20261007 \{"child_alive": false, "child_exit": \{"exit_code": 1, | exactly 6
C05 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\EVENT_20261208_1802_S07_A0001_TIMEOUT.md | 12 | contains "a0001 child 3177161 exited 1 at 2026-12-08T10:02:57.77Z (18:02:57 local) in epoch 16"
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^(NOW_UTC 2026-12-11T07:14:04\.608885\+00:00\|ATTEMPT \{"attempt": "cl829-mtr-womd-s20261008-a0002", "first_step": \{"batch_idx": 0, "epoch": 9, "global_step": 15208\}, "last_step": \{"batch_idx": 2807, "epoch": 22, "global_step": 40623\}.*) | exactly 2
C07 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_01_out.txt | regex ^(S08_RECENT_6 mean 1\.106 min 1\.060 max 1\.180 h_per_epoch\|S08_END_NO_STOP avg_incl_start h_per_epoch 1\.191 end 12-12 13:25\|S08_END_NO_STOP recent_min h_per_epoch 1\.060 end 12-12 10:58\|S08_REMAINING steps 35417 epochs 18\.63 completed_epochs 21)$ | exactly 4
C08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^(WORK 20261008 \{"child_alive": false, "child_exit": \{"exit_code": 1, "observed_utc": "2026-12-10T15:11:10\.273043\+00:00"\}.*\|WORK 20261008 \{"child_alive": true, "child_exit": null, "child_launch": \{"observed_utc": "2026-12-10T15:18:32\.138854\+00:00"\}.*\|ATTEMPT \{"attempt": "cl829-mtr-womd-s20261008-a0001", "first_step": \{"batch_idx": 0, "epoch": 1, "global_step": 0\}, "last_step": \{"batch_idx": 5182, "epoch": 9, "global_step": 16503\}.*\|CLAIM nas_s08_a0001 once_s08\.claim \{"seed": 20261008, "attempt": "s08_a0002", "origin_epoch": 8, "step": 15208, .*)$ | exactly 4
C09 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\watch_s08_once_r2_20261210.py | 95 | contains "if e['type']!='AcceleratorError' or 'launch timed out' not in e['message']"
C10 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_01_out.txt | regex ^S07_GAP .*gap_min (10\.0\|537\.4\|30\.9\|6\.3\|7\.3\|2\.4)$ | exactly 6
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^(mtr08_extra_once_1210: 1 windows .*\|mtr08_once_1210: 1 windows .*\|CLAIM nas_s08_a0001 once_s08\.claim .*)$ | exactly 3
C12 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^1, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, 20896, 11255, 0$ | exactly 1
C13 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md | 5 | contains "遇到 CUDA 启动超时就从最后一个已归档的检查点续跑，绝不重跑。遇到第一个 batch 就爆显存、没留下新检查点的，等 GPU1 空出足够显存后从同一个检查点再续。这些都属工程处理，不必逐次请示，事后记录即可。"
C14 | line | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 23 | contains "只读确认结束码、40 轮和 NAS 副本；不另加额度或手动重启。"
C15 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_03_stdout.txt | regex ^(S06_MIDDLE_SEGMENT_VERIFIED 718 1527 449985\|S06_MIDDLE_SEGMENT_VERIFIED 1527 2371 448872\|S06_MIDDLE_PART_START 2371 3214 449198\|S06_PART_PROGRESS 400 218823)$ | exactly 4
C16 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^(S06_MID_END fastest_part actions_per_s 31 hours 10 h 36 min end 12-12 01:47\|S06_MID_END slowest_part actions_per_s 14 hours 23 h 47 min end 12-12 14:58\|S06_MID_REMAINING actions 1200364 of 2318044\|S06_MID_PART 718-1527 .*actions_per_s 14\|S06_MID_PART 1527-2371 .*actions_per_s 15\|S06_MID_CURRENT 2371-3214 .*actions_per_s 31)$ | exactly 6
C17 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^S06_FORMAL_241 gpu 2 h 28 min verify 0 h 21 min total 2 h 48 min$ | exactly 1
C18 | line | T5\cl1003_handoff_keyan_6\HANDOFF_CLAUDE_RESUME_20261211_R2.md | 24 | contains "再核三段覆盖 5,858 窗、无洞无重叠；不能凭单段 PASS 宣布整份交付"
C19 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh139_01_stdout.txt | regex ^(READBACK_PASS formal 5858 3150786\|LEDGER_STAGE_START certificate 2026-12-10T18:03:41\+08:00\|NPZ_COUNT certificate 4033\|\s*64594 .*production_s07\.py certificate full_inputs production)$ | exactly 4
C20 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^(S07_CERT_END recent hours 9 h 18 min end_139_clock 12-12 00:32\|S07_CERT_END whole_run hours 9 h 35 min end_139_clock 12-12 00:49\|S07_FORMAL_139 formal\+verify 1 h 38 min\|S07_CERT_139 .*remaining 1825)$ | exactly 4
C21 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 251 | contains "WOMD 约 90.1 GiB"
C22 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 143 | contains "评估分片不离开 241"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8540 | contains "241 GPU1 在 MTR WOMD 08 训完后优先给 AutoBot WOMD 多对象的前向；133 GPU0 在证书算完后由统筹排"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\womd_production_s07_139_20261210.py | 1 | contains "CL829 seed 07 WOMD formal and single-action certificate on 139; no labels or scoring."
C25 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^S08_CERT_EST at_133_tail_rate 27 h 18 min at_133_middle_slowest 62 h 26 min at_139_whole_run_windows 30 h 46 min$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^(S06_CERT_241_RUN1 .*actions_per_s 5\|S06_CERT_241_NVME .*actions_per_s 3\|S06_CERT_133_TAIL .*actions_per_s 32)$ | exactly 3
C27 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7843 | contains "WOMD 噪声先拿吞吐再定"
C28 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 61 | contains "噪声分别30051639、36420498输入/颗"
C29 | output | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR_WOMD06_GPU0_THROUGHPUT_20261209_EN.md | regex ^\S (N1 .* 467\.749\|N1b .* 474\.804\|N2 .* 442\.231) \S$ | exactly 3
C30 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\todo_eta_womd_02_out.txt | regex ^NOISE_PER_SEED (N1 rate 467\.749 hours 21 h 38 min three_seeds 64 h 53 min\|N1b rate 474\.804 hours 21 h 18 min three_seeds 63 h 55 min\|N2 rate 442\.231 hours 22 h 53 min three_seeds 68 h 38 min)$ | exactly 3
C31 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7835 | contains "WOMD 各线每颗一次读取且噪声在同一次里（MTR 登记第 267 行"
C34 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh139_01_stdout.txt | regex ^(PC_START 2026-12-11T15:17:27\+0800\|2026-12-11T15:14:40\+08:00)$ | exactly 2
C35 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^(0, GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 6797, 25354, 100\|\s*(438149\|2953981) (?!thsxw )\S+\s.*)$ | exactly 3
C36 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8513 | contains "补记 12-09 12:21 至 12-11 10:39 之间的终态（这两天由 Codex 接手"
C38 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6795_10.4.42.241\stdout.txt | regex ^\s+\S+ S08_EXTRA_PROGRESS .*"claim_used": false.*$ | exactly 3
C39 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6796_10.4.42.241\stdout.txt | regex ^S08EV 2026-12-10T15:22:13\.544484\+00:00 S08_RESUME_VERIFIED \{"epoch": 8, "step": 15208\}$ | exactly 1
C40 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6796_10.4.42.241\stdout.txt | regex ^(READBACK_PASS formal 5858 3150786\|LEDGER_VERIFY_EXIT formal 0 2026-12-09T17:09:28\+08:00)$ | exactly 2
C41 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6796_10.4.42.241\stdout.txt | regex ^(NPZ_COUNT certificate 718\|LEDGER_GPU_EXIT certificate 143 2026-12-10T11:37:54\+08:00\|LEDGER_GPU_EXIT certificate 143 2026-12-10T19:52:02\+08:00)$ | exactly 3
C42 | output | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\records\ssh133_01_stdout.txt | regex ^(S06_PART_DONE 5108 5858 750 399982\|S06_133_ARCHIVE_VERIFIED\|S06_133_TAIL_EXIT 0)$ | exactly 3
C43 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\watch_s08_extra_once_20261210.py | 112 | contains "if int(free)<22528:"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\watch_s08_extra_once_20261210.py | 162 | contains "report('S08_EXTRA_FINISHED',attempt=rid)"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\run_womd_s07_139_20261210.sh | 4 | contains "cd /var/tmp/thsxw_mtr_womd07_139_20261210"
N01 | nocode | 本件的范围、读取方式与依据分类说明，是写法约定，不是事实陈述
N02 | nocode | 本会话没有读的内容（Codex 期间的逐步过程、a0001 的停因原文）照实写为未读
N03 | nocode | 08 还会停几次、停在何时，现有读数推不出；只给不再停时的推断
N04 | nocode | 一轮重算的上限按最近每轮 64–71 分钟取整写约 1 小时 10 分，是推断
N05 | nocode | 终态核对用时是估计；不读真值、不需签字是本项性质
N06 | nocode | 133 中段三段速度不同的原因本会话没有查
N07 | nocode | 133 中段与 139 的 07 账本的放行原件本会话没有见到，照实写
N08 | nocode | 06 证书拼合与整份验收的程序本会话没有见到，主机也未定，所以估不了
N09 | nocode | 搬运路线与主机间速度没有实测，体量只能用设计页的推断
N10 | nocode | 08 账本、噪声与打分都要另外放行，这是现行流程的要求，不是新增条件
N11 | nocode | 241 上生产比短测慢得多，原因未查，所以 241 上的用时估不了
N12 | nocode | 噪声的卡与放行没有定，12-09 之后的决定本会话没有见到
N13 | nocode | MTR WOMD 读法登记与读取器状态本会话没有核，打分没有计时，所以估不了
N14 | nocode | 两份记录不一致，须由统筹定照哪一条，本会话不自行选
```
