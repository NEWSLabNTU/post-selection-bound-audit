# MTR nuPlan：训完到留出接标签的链长估计（甲案、乙案）

Tier 1 - 估错的代价：负责人可能在甲、乙之间选错，损失 MTR nuPlan 或 Wayformer WOMD 08 几天的 A100 时间。恢复途径：实测吞吐后重算；WF WOMD 06 训完前 GPU1 的排法仍可改。本件只做估计，不启动、不占卡、不读标签。
Action: none

写于 2026-12-11 12:39，CL829 MTR nuPlan 原执行会话。台北时间。计算脚本 tools/chain_estimate_02.py [C01]，原样输出 records/chain_estimate_02_out.txt [C02]。台账快照 records/LEDGER_SNAPSHOT_20261211_1200.txt [C03]。v01 脚本与输出留在同目录，已由 v02 取代。

## 0 结论

1. 按现行规定，甲案和乙案下 MTR 接标签的时刻相同，所以按负责人 12:00 的规则维持甲案 [C04]。三颗种子的评估前向必须在同一卡型上做，首颗吞吐测量用 GPU1 [C06]。乙案只是把 MTR 07 的训练搬到 WF WOMD 08 的 GPU1 档期 [C05]，07 训完会提前到 12-16 23:26。但 07 训完后 GPU1 接着训 WF08，MTR 三颗的开发集前向仍要等 GPU1 空出。两案里 GPU1 要做的总量相同，所以前向做完和接标签的时刻完全一样 [C24][C41]。
2. 甲案能否赶上 12/29 [C07]，要看下面三件事，与选甲选乙无关：
   - 单动作证书账本能否按 8 进程并发跑；
   - GPU1 与 MIG 能否一起当评估卡；
   - 开发侧收尾（S1，见第 3 节）用多久。
   只用 GPU1、证书按 8 进程跑时，接标签落在 12-25 12:56 至 12-30 05:51，跨过截止 [C24]。证书单进程跑则赶不上 [C26]。GPU1 与 MIG 都可用作评估卡时，证书 8 进程和单进程两种跑法都赶得上 [C25][C27]。
3. 乙案只有一种做法能让 MTR 提前，我记作乙′：07 训完后 GPU1 先做完 MTR 三颗的开发集前向，再开训 WF08。只用 GPU1、证书 8 进程时，接标签提前到 12-24 02:17 至 12-26 22:09，整段赶得上。代价是 WF08 的完训从甲案的 12-14 20:30–12-15 09:42 [C41] 推到 12-23 10:53–12-24 00:05 [C28]。台账 11:33 条写的乙案不含这一步 [C05]，所以乙′要负责人另说。
4. 我的失职：派发 9b8671ff 的吞吐实测没有跑 [C08]。负责人 12-07 定的是 06 终态后启动 [C09]，r4 已在 142 部署（调用 #2284）。我把启动挂在会话内定时上，会话重启后定时丢失。06 于 12-08 05:07:43 结束 [C10]，GPU1 随后交给了 WF WOMD 06。142 上最后一次涉及吞吐启动的调用就是 #2284，其后的 302 次调用都没有涉及 [C11][C12]。因此，本件里每颗前向的卡时都借自 CL722 的微基准（未训练权重、内存样本、无读盘），没有 MTR 真实权重、真实管线的实测。
5. 建议：WF06 训完、WF08 开训之间（约 12/12 02:00）在 GPU1 上补跑这次测试。总占卡不超过 45 分钟 [C42]，WF08 会晚开约 1 小时，需要负责人同意。测出的正式账本速度和证书速度，正好决定上面第 2 条里证书那一项。

## 1 两张卡的训练段

| 段 | 卡 | 依据 | 卡时 |
|---|---|---|---|
| WF WOMD 06 训完 | GPU1 | 台账 11:33 条，约 12/12 02:00 | — [C05] |
| WF WOMD 07 训完 | MIG | 同条，约 12/13 16:00 | — [C05] |
| WF WOMD 08 | GPU1 | 同条，每颗 65.5–78.7 h | 65.5–78.7 [C05] |
| MTR 07 | GPU1 | 06 最近三轮均值 2.911118 h/轮 × 40 | 116.4 [C13] |
| MIG 验收 | MIG | 台账预排 60–90 分钟（推断） | 1.0–1.5 [C14] |
| MTR 08 | MIG | CL1004 短测 2.54–2.86 h/轮 × 40；短段、可能热缓存 | 101.6–114.4 [C15] |
| 交接间隔 | 各卡 | 假设，每换一件作业 1 h | 1 [C01] |

训练终点：

- 甲案：MTR 07 训完 12-19 17:56–12-20 07:08，MTR 08 训完 12-17 23:36–12-18 12:54，WF08 训完 12-14 20:30–12-15 09:42 [C41]。
- 乙案：MTR 07 训完 12-16 23:26，MTR 08 同甲案，WF08 训完 12-19 17:56–12-20 07:08 [C24]。

## 2 每颗开发集前向（E，卡时/颗）

| 项 | 依据 | 卡时/颗 |
|---|---|---|
| 正式账本，批 128 | 2,563,170 个动作 [C16] ÷ 328.36/s（CL722 B 段，批 128，内存装批再传卡，含损失的完整前向）[C17] | 2.17 |
| 单动作证书，8 进程 | ÷ 25.92/s（CL722 C 段，8 进程并发）[C18] | 27.47 |
| 单动作证书，单进程 | ÷ 10.75/s（CL722 C 段，1 进程）[C19] | 66.23 |

三档 E 值及其依据：

- E1 = 29.64：8 进程证书，不加开销。
- E2 = 68.40：单进程证书，不加开销。
- E3 = 102.60：单进程证书，乘 1.5 开销。1.5 是假设，用来覆盖真实管线里的读盘、编辑、NMS 和写出，以及窗口尾批（21,815 批，比整除多约 9%）[C16]。
- 三颗合计：E1 88.9、E2 205.2、E3 307.8 [C29]。

证书入口实际能否按多进程跑，我没有核。每颗的 F3 与正式→证书打分都在 CPU 上，可以在下一颗前向期间做完，只有最后一颗进关键路径，算在 S1 里。

## 3 最后一颗前向之后各段

| 段 | 在哪 | 依据 | 时长或卡时 |
|---|---|---|---|
| S1：最后一颗打分、锁 Delta_MTR、自有拟合与第一轮策略、D2、盲终拟合、7b 放行 | CPU | 假设，MTR 与 AutoBot 都没有这一段的实测；脚本里 S1 = (24.0, 72.0) [C01] | 24–72 h |
| S2：留出资格、MTR 留出输入构建与缓存 | CPU | 下界是 AutoBot 构建 13:48:21–23:54:40 [C45][C20] 加缓存 01:11:03–02:43:52 [C43]；上界是 AutoBot 盲终拟合接受（12-06 20:55）[C22] 到缓存完 | 11.65–29.81 h |
| HF：三颗留出正式账本 | 评估卡 | 留出动作数按开发集 K31/K14 比例推断为 4,765,240（AutoBot 留出 3,139,908 [C23]），乘 3 再 ÷ 328.36/s | 12.09 卡时（E3 档 18.14）|
| S4：封存、套用、单次接标签 | CPU | 下界是 AutoBot 套用 15:08:28–16:09:17 [C44][C30] 加接标签 17:22:50–18:39:59 [C31]；上界是 AutoBot 账本写完（06:49:18）[C21] 到接标签完 | 2.30–35.84 h |

AutoBot 从盲终拟合接受到接标签完，日历上共 69.75 h [C29]。

另有三项不在上面的主路径里：

- **留出证书**：MTR 计划写明留出证书的范围在 7b 里定 [C32]。若要做，三颗 8 进程共 153.2 卡时；只用 GPU1 时，这会把接标签再推后 6 天以上 [C29]。
- **噪声**：属 P1，登记为每颗 30,051,639 个输入 [C33]。按批 128 的速度算，每颗 25.4 卡时；按单样本 8 进程算，每颗 322.1 卡时 [C29]。若排在留出前向之前占 142，会直接加到链上。
- **接标签之后**：读数、配对带和论文段落未计。

## 4 情景结果（接标签完的时刻；区间两端分别取快训练加各段下界、慢训练加各段上界）

截止按 12/29 当天结束（12-30 00:00）判；跨线表示区间跨过截止。

| 评估卡 | E | 甲（与乙相同） | 乙′ | 乙′ 下 WF08 训完 |
|---|---|---|---|---|
| 只用 GPU1（现行） | E1 | 12-25 12:56–12-30 05:51，跨线 [C24] | 12-24 02:17–12-26 22:09，赶得上 [C28] | 12-23 10:53–12-24 00:05 [C28] |
| 只用 GPU1 | E2 | 12-30 09:20–01-04 02:15，赶不上 [C26] | 12-28 22:41–12-31 18:33，跨线 [C34] | 12-28 07:17–12-28 20:29 [C34] |
| 只用 GPU1 | E3 | 01-03 21:59–01-08 14:54，赶不上 [C35] | 01-02 11:20–01-05 07:12，赶不上 [C36] | — |
| GPU1 与 MIG | E1 | 12-22 13:15–12-27 06:12，赶得上 [C25] | 12-21 10:05–12-25 14:24，赶得上 [C37] | 12-22 02:32–12-22 22:23 [C37] |
| GPU1 与 MIG | E2 | 12-24 23:27–12-29 16:24，赶得上 [C27] | 12-23 20:17–12-28 00:36，赶得上 [C38] | 12-24 12:44–12-25 08:35 [C38] |
| GPU1 与 MIG | E3 | 12-27 05:48–12-31 22:45，跨线 [C39] | 12-26 05:38–12-30 06:57，跨线 [C40] | — |

只用 MIG 的结果在输出文件里，都介于上面两种之间 [C02]。

还算了乙″：WF08 连 MTR 留出前向也等。它的接标签比乙′ 最多早约 1.3 天，区间上端不变；WF08 则在各情景下都推到 12-23 20:14 以后，因此不推荐 [C02]。

## 5 会改变结论的读数

- **证书速度与并发**：E1 和 E2 之间，只用 GPU1 时相差约 5 天。补跑吞吐测试就能定下来。
- **MIG 能否当评估卡**：这是负责人或现有评估安排的事 [C06]。可以在吞吐测试里加一步，在两种卡上跑同一批动作、逐字节比对输出，作为裁定的依据；这一步要另行授权。
- **S1**：开发侧收尾 24–72 h 是假设。07 的 7b 准备现在开始，把 S1 和 S2 的脚本在 12/20 前备齐，才能靠近下界。
- **留出证书范围与噪声的位置**：两项都可能在关键路径上加上百卡时，宜早定。
- **训练与交接本身**：MTR 08 的 MIG 速度来自短测 [C15]；终态与归档交接没有单独计时。

## 6 建议

1. 维持甲案，即负责人 12:00 定的默认。按规则的字面，乙案在 MTR 链上没有优势 [C04][C24]。
2. 请负责人同意：WF06 训完后、WF08 开训前，在 GPU1 补跑已授权的 r4 吞吐测试（不超过 45 分钟）。
3. 请负责人定，或交给评估安排定：MTR 开发集与留出前向能否同时用 GPU1 和 MIG。只要能，甲案在证书 8 进程和单进程两种跑法下都赶得上 [C25][C27]。
4. 乙′ 只在“只用 GPU1、证书能并发”时比甲案明显提前。它的代价是 WF08 推后约 8.6 天，需要负责人权衡 Wayformer WOMD 线 [C28][C41]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\tools\chain_estimate_02.py | 5836c3b5e4630a7f5a3ec2a007295e3f76b646d87b9feb75a044d733f0aa65f6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | a743c1695868b53e9b4b665f536c2e767a80a6070040ed251d8e2814e7484d7e
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 16912e3182e32dccc829c75c516d0fc57835c98ab17fc90e56387bd216288fde
C04 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8540 | contains "默认甲案，142 GPU1 先训 Wayformer WOMD 08 再训 MTR nuPlan 07；只有 MTR 线的训后链长估计显示甲案赶不上 12/29 而乙案赶得上时才改乙案"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8475 | contains "乙案（Codex：MTR 07 换到 WOMD 08 的 GPU1 档期）"
C06 | line | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | 21 | contains "nuPlan三颗仍用同一卡型、同一软件栈；不能因为训练08用MIG就各随训练卡评估。首颗吞吐测量用GPU1"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8538 | contains "主实验约 12/20 收齐，12/29 硬截止"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7327 | contains "吞吐实测派发 9b8671ff"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\OWNER_RULING_20261207_R3.txt | 3 | contains "06 终态且第 40 轮回执齐后启动"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8493 | contains "结束记录 12-08 05:07:43"
C11 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\check_throughput_not_run_02.txt | regex ^2284_10\.2\.15\.142/request\.txt$ | exactly 1
C12 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\check_throughput_not_run_02.txt | regex ^302$ | exactly 1
C13 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7140 | contains "最近三轮均值2.911118小时"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7329 | contains "预排 60–90 分钟"
C15 | line | T5\cl1004_mtr_nuplan07_card_feasibility\REPORT_CL1004.md | 36 | contains "较慢的 NAS 一次约 68.56/s 折 2.86 h/轮"
C16 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex ^NUPLAN_DEV K=31 batch=128 ..actions.: 2563170, .*.batches.: 21815, | exactly 1
C17 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_B_20261129.md | 67 | contains "ram_collate_transfer \| native_forward_with_loss \| 3 / 12 \| 1536 \| 4.6778 \| 328.36"
C18 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 52 | contains "MTR \| 8 \| complete \| 23.9999 \| 622 \| 25.92 \| 27.47"
C19 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 50 | contains "MTR \| 1 \| complete \| 23.9999 \| 258 \| 10.75 \| 66.23"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 69 | contains "结束于 23:54:40"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 67 | contains "20261008 \| 22824 MiB \| 05:19:45–06:49:18 \| 4817 \| 3139908"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7499 | contains "2026-12-06 20:55（留出线7b）CL984 盲终拟合真实运行交付把关接受"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 65 | contains "20261006 \| 20042 MiB \| 02:43:56–04:02:49 \| 4817 \| 3139908"
C24 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙 +E1 O1 .*MTR07 12-16 23:26~12-16 23:26 .*join 12-25 12:56~12-30 05:51 .*WF08 end 12-19 17:56~12-20 07:08 .*straddles$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^甲 +E1 O3 .*join 12-22 13:15~12-27 06:12 .*meets$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^甲 +E2 O1 .*join 12-30 09:20~01-04 02:15 .*misses$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^甲 +E2 O3 .*join 12-24 23:27~12-29 16:24 .*meets$ | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙' +E1 O1 .*join 12-24 02:17~12-26 22:09 .*WF08 end 12-23 10:53~12-24 00:05 .*meets$ | exactly 1
C29 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^(segments: .*= 69\.75 h\|E1 .*3 seeds 88\.9; .*\|E2 .*3 seeds 205\.2; .*\|E3 .*3 seeds 307\.8; .*\|held-out certificate .*8 proc 153\.2 GPU-h.*\|noise per seed: batch-128 rate 25\.4 GPU-h, single-sample 8 proc 322\.1 GPU-h)$ | exactly 6
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 40 | contains "2026-12-08 16:09:17 +0800"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 8470 | contains "7b R2 正式运行 12-09 17:22:50–18:39:59 退出 0"
C32 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Held-out certificate scope decided there."
C33 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7149 | contains "30,051,639 evaluated inputs/颗"
C34 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙' +E2 O1 .*join 12-28 22:41~12-31 18:33 .*WF08 end 12-28 07:17~12-28 20:29 .*straddles$ | exactly 1
C35 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^甲 +E3 O1 .*join 01-03 21:59~01-08 14:54 .*misses$ | exactly 1
C36 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙' +E3 O1 .*join 01-02 11:20~01-05 07:12 .*misses$ | exactly 1
C37 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙' +E1 O3 .*join 12-21 10:05~12-25 14:24 .*WF08 end 12-22 02:32~12-22 22:23 .*meets$ | exactly 1
C38 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙' +E2 O3 .*join 12-23 20:17~12-28 00:36 .*WF08 end 12-24 12:44~12-25 08:35 .*meets$ | exactly 1
C39 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^甲 +E3 O3 .*join 12-27 05:48~12-31 22:45 .*straddles$ | exactly 1
C40 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^乙' +E3 O3 .*join 12-26 05:38~12-30 06:57 .*straddles$ | exactly 1
C41 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_02_out.txt | regex ^甲 +E1 O1 .*MTR07 12-19 17:56~12-20 07:08 MTR08 12-17 23:36~12-18 12:54 .*join 12-25 12:56~12-30 05:51 .*WF08 end 12-14 20:30~12-15 09:42 .*straddles$ | exactly 1
C42 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7330 | contains "总占卡上限 45 分钟"
C43 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 51 | contains "01:11:03 开始，02:43:52 结束"
C44 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_APPLY_FORMAL_RUN.md | 38 | contains "2026-12-08 15:08:28 +0800"
C45 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 43 | contains "开始于 13:48:21"
```
