# NDPNet / DenseTNT 关键路径表：WOMD 两格到每颗一次真值读取，nuPlan 两格到摸查

Tier 1 - 负责人按此表排卡、定范围；一个时间写错会让卡空等或两条线抢同一张卡，代价是卡时，不动任何运行。每行写出处，并标实测、推断、估计或估不了。
Action: none

2026-12-06 15:18，NDPNet/DenseTNT 统筹会话写，回应科研（3）14:40 的统一格式问询 [C02]。只读，不改任何运行；我不连服务器，服务器状态全部是执行方读数，注明读数时刻。时间为 UTC+08。

标注：**实测** = 执行方读数或已存输出；**推断** = 由实测速率外推；**估计** = 本线没有同类实测，写依据；**估不了** = 写缺什么。

## 0 服务器状态（执行方读数）

| 主机 / 卡 | 读数时刻 | 读数 | 出处 |
|---|---|---|---|
| 118 GPU0，RTX 4090 | 12-06 11:27:36 | 已用 22,587 / 24,564 MiB，91 %；NDPNet 06 训练 | [C05][C03][C46] |
| 118 GPU1，RTX 4090 | 12-06 11:27:36 | 已用 11,894 / 24,564 MiB，55 %；DenseTNT 07 已完 11/30 轮 | [C04][C06] |
| 133 RTX 5090 | 12-06 14:58:16 | 空 5,883 MiB；他人进程 3643790 占 26,206 MiB；`/mnt/p5plus` 可用 91,250,331,648 B | [C07][C08][C47][C09] |
| 133 RTX 5090 | 12-06 15:00:37 | DenseTNT 06 全量账本 pid 631115 在跑，已提交 9 窗、1,549 行 | [C10] |
| 139 RTX 5090 | 12-06 14:51:34 | 空 16,922 MiB，另有他人两进程；无 `/mnt/p5plus` | [C11][C12] |
| 243 | 本线无读数 | 由 nuPlan 摸查单 Part A 取 | [C42] |

118 与 133 的新读数也由摸查单 Part A 取。

## 1 WOMD：训练与第三颗（118）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| T1 NDPNet 06 | 118 GPU0 | 在跑 | 推断：3.0204 h/轮 × 32 轮 ≈ 96.7 h（06 实测速率）[C13] | 12-02 22:47:56（已开始） | 约 12-06 23:27 [C14] |
| T2 NDPNet 07 | 118 GPU0 | T1，原串行脚本自动接 | 推断：96.7 h | 约 12-06 23:27 | 约 12-11 00:06 [C14] |
| T3 DenseTNT 07 | 118 GPU1 | 在跑 | 推断：余 19 轮 32.29–33.16 h [C15][C16] | 已开始 | 12-07 19:30–20:23 [C17] |
| P1 第三颗启动器准备 | 执行方：PC 本地替身演练，118 只读 | 负责人转发准备单 [C41] | 估计 4–8 h；依据：九条性质加一次本地演练，本线无同类实测 | 转发即开始 | 估计 12-07 上午 |
| P2 过闸，写 WALK、EVIDENCE、放行单 | PC，统筹 | P1 交付 | 估计 2–3 h；依据：今日三份文件过闸各用时 | P1 交付后 | 估计 12-07 中午 |
| P3 负责人签放行单 | — | P2 | 负责人定 | P2 后 | 须早于 T3 完成（12-07 19:30） |
| P4 部署不限时、分离的等候器 | 118 | P3 | 估计 1 h 以内 | P3 后 | 须早于 12-07 19:30 |
| M1 交卡实测（可选，放行单定） | 118 GPU1 | T3 完训回执；P3 含此项 | 估计约 1 h：两段 20 分钟加两次加载 [C40] | 12-07 19:30–20:23 | 约 12-07 20:30–21:23 |
| T4 NDPNet 08 | 118 GPU1 | T3 回执 exit 0、30 轮、30 × 24,244 步 [C39]；P4；含 M1 时在其后 | 推断：96.7 h | 12-07 19:30–20:23；含 M1 推后约 1 h | 12-11 20:09–21:02 [C18]；含 M1 推后约 1 h |
| T5 DenseTNT 08 | 118 GPU0 | T2 完成、监督进程退出、GPU0 空；P4 | 推断：51.0–65.0 h [C19] | 约 12-11 00:06 | 12-13 03:05–17:06 [C18] |

P3 若晚于 T3 完成，GPU1 从 T3 完成空等到签字为止。

## 2 WOMD：主账本（两模型 × 三颗，共六份）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| L1 DenseTNT 06 主账本 | 133 RTX 5090，与他人进程共卡 | 已在跑；本线无对应放行文件（见第 7 节） | 推断：按 15:00:37 初速 14.76 次/秒，3,299,254 次前向约 62.1 h [C20]；初速含加载、窗大小不一、共卡，不稳 [C21] | 12-06 14:58:52（已开始） | 约 12-09 05:00（不稳） |
| L2 NDPNet 06 终态传输与 133 样例 | 118 → 133 | T1；另写派发，负责人放行 [C22] | 估不了：NDPNet 未在 133 跑过；DenseTNT 06 同类样例经一次失败 [C23]、一次 GPU 推迟 [C24] 后才通过 [C38] | 约 12-06 23:27 之后 | 估不了 |
| L3 NDPNet 06 主账本 | 133 同卡，或另一张空卡 | L2；放行（条件见笔记第 3 节 [C40]）；显存够 | 估不了：NDPNet 无推理吞吐实测；M1 或首个 133 读数后可用脚本 [C43] 算 | 同卡时不早于 L1 结束，约 12-09 05:00 | 估不了 |
| L4 DenseTNT 07 主账本 | 133，或 118 训完后的空卡 | T3；传输、样例按放行；盘 | 推断：约 62 h（同 L1 速率，不稳） | 12-07 19:30 之后且卡空 | 估不了：排队位置未定 |
| L5 NDPNet 07 主账本 | 同上 | T2 | 估不了 | 约 12-11 00:06 之后 | 估不了 |
| L6 NDPNet 08 主账本 | 同上 | T4 | 估不了 | 约 12-11 20:09 之后 | 估不了 |
| L7 DenseTNT 08 主账本 | 同上 | T5 | 推断：约 62 h | 12-13 03:05 之后 | T5 完成后约 62 h（推断） |

- 合计（推断，DenseTNT 初速）：三颗 DenseTNT 主账本 186.3 卡时 [C48]；NDPNet 估不了。
- 盘：DenseTNT 每颗账本按 40.54 GB 级估 [C25]；133 的 `/mnt/p5plus` 14:58 可用 91.25 GB，约够两份，且共享盘起伏大 [C26]。账本收尾后移到实验室盘的步骤要在放行单里写。

## 3 WOMD：噪声

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| N0 噪声入口（K31 的 N1、N1b、N2 扰动输入与账本）设计与实现 | 执行方：PC 加一台服务器 | 负责人放行；合同 r3 写定 K2 逐条对应（A1） | 估不了：本线目录未见噪声入口代码（笔记第 2 节 [C40]） | 现在可派 | 估不了 |
| N1 读法要用的子集，每颗 12,591,428 次 [C44] | 待定卡 | 该颗主账本；N0；负责人按稳定吞吐定范围 | 推断：DenseTNT 每颗 237.0 h（不稳初速）[C20]；NDPNet 估不了 | 估不了 | 估不了 |
| N2 其余三个幅度，每颗 17,978,760 次 [C45] | 待定卡 | N1；负责人可在任何噪声输出出来前删 0.3、1.0、3.0 m 三条曲线 [C49] | 推断：DenseTNT 每颗 338.4 h [C20] | 估不了 | 估不了 |

- 三颗 DenseTNT 主账本加读法子集 897.2 卡时，一卡 37.4 天、两卡 18.7 天、三卡 12.5 天（推断，不稳初速）[C27]。

## 4 WOMD：C-train、合同、读取器 S5/S6、每颗一次真值读取

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| C1 训练 SDC 的 C-train 表（同颗 SDC 误差与切分）[C28] | 执行方，GPU 前向 | 该颗训完；设计派发 | 估不了：训练 SDC 窗数本线未数 | 各颗训完后 | 估不了 |
| A1 分析合同 r2 → r3：并入 E8 三颗、K2 逐条对应、S5 = 5、S6 = 6 | PC，统筹 | 负责人 14:39 已同意 [C29] | 估计 1 天；本线无同类实测 | 现在 | 估计 12-07 |
| A2 跨模型族复审与冻结 r3 | PC，另一模型族 | A1 | 估计 1 天 | A1 后 | 估计 12-08 |
| R1 新模型读取器：items18 按 K31 改写 [C30]、item 12 后挂 S5/S6 钩子、读取器规格新增行 | 执行方 | A2 | 估不了：尚无设计；K14 的旧路径不能照抄 | A2 后 | 估不了 |
| R2 真模式分支的桩演练，及全链条演练（真实无标签输入加合成真值、一次性根目录、用真跑的启动器） | 执行方，真值所在主机 | R1；该颗主账本，读法要用时加 N1 | 估不了 | 不早于首份账本完成（L1，约 12-09 05:00） | 估不了 |
| R3 WALK、EVIDENCE、跨族终审、负责人放行、真值访问日志登记 | PC | R2 | 估计 1 天 | R2 后 | 估不了 |
| V 每颗一次真值读取，两模型 × 三颗 | 估不了：取决于读取器部署与评估真值所在主机 | R3；该颗主账本；N1（读法要用）；C1（W3 要用） | 估不了 | 不早于该颗账本与 R3 | 估不了 |

- 汇总：三颗齐之前任何两颗汇总标“阶段性（two-seed interim）”，只进内部材料 [C50]。

## 5 nuPlan 两格（写到摸查为止能估的部分）

| 步 | 在哪 | 前置 | 时长 | 最早开始 | 最早完成 |
|---|---|---|---|---|---|
| U1 只读摸查：118、243、133 各卡占用、显存、可用盘；243 场景字段 | 执行方：三机只读，243 用 CPU | 负责人转发摸查单 [C42]；执行方能连 243 | 估计 1 天以内；本线无同类实测 | 转发即开始 | 估计 12-07 |
| U2 适配器设计文件 | 执行方，PC | U1 | 与 U1 同一交付 | U1 中 | 估计 12-07 至 12-08 |
| U3 适配器实现与核对 | 执行方，CPU | U2；负责人定种子数与主机 | 推断 3–5 天；依据：WOMD 上从决定到首颗开训约 5 天 [C31] | U2 后 | 估计 12-11 至 12-13 |
| U4 建库 | 243 或训练主机，CPU | U3 | 推断：小时级；WOMD 上 NDPNet 100 片逐片耗时合计 2.993 h（4 进程）[C32]，nuPlan 规模约 1.45 倍 [C33] | U3 后 | 估计 U3 后 1 天内 |
| U5 训练 | 卡待摸查 | U4；负责人放行 | 推断：NDPNet 约 140 h/颗，DenseTNT 74–94 h/颗 [C33] | 只用 118：12-13 17:06 后 [C35] | 只用 118、每卡一模型、种子串行：一颗时 NDPNet 约 12-19 13:24、DenseTNT 12-16 19:05 至 12-17 15:24 [C36]；三颗时 NDPNet 约 12-31 06:00 [C51] |
| U6 nuPlan 账本、噪声、读取器、真值 | — | 两模型的 nuPlan 分析合同未写 | 估不了 | 估不了 | 估不了 |

## 6 本线占用或排队的卡，及争用

- 118 GPU0：NDPNet 06 在跑 → NDPNet 07 自动接，到约 12-11 00:06 → DenseTNT 08 待签，到 12-13 03:05–17:06。
- 118 GPU1：DenseTNT 07 在跑，到 12-07 19:30–20:23 →（可选 M1 约 1 h）→ NDPNet 08 待签，到 12-11 20:09–21:02 → 之后空。
- 133 RTX 5090：DenseTNT 06 主账本在跑，约 62 h（不稳），与他人进程 3643790 共卡；其余主账本排队，未放行。
- 争用：
  1. 118 两卡：GPU1 约 12-11 21:00 后空出，GPU0 约 12-13 后空出；WOMD 其余账本、噪声与 nuPlan 训练三者争这两张卡。
  2. 133：与他人进程共卡、共盘；NDPNet 账本的显存未测，与 DenseTNT 账本同卡并行估不了。
  3. 243：nuPlan 场景在此，MTR 线的 nuPlan 输入已在 243 建完 20/20 批 [C37]；本线现在不占 243 的卡，摸查后再定。
  4. 241、142：本线不占。
  5. 审查人手：第三颗放行（P1–P3，12-07 19:30 硬期限）与合同 r3（A1–A2）同在 12-07；先做前者。

## 7 关键路径判断与需负责人定的事

- 训练端最后一颗是 DenseTNT 08，12-13 03:05–17:06（推断）。
- WOMD 读数端：真值读取的最早时刻取决于三件现在估不了的事：新模型读取器（R1、R2）、噪声入口（N0）、NDPNet 推理吞吐。按 DenseTNT 初速，只靠 133 一张共享卡，读法子集不可行 [C27]。
- 需负责人定：第三颗放行单在 12-07 19:30 前签；噪声范围在稳定吞吐出来后定（笔记第 4.2、4.3 节 [C40]）；118 训完后的两卡先给 WOMD 账本与噪声，还是先给 nuPlan 训练。
- 改主意的条件：133 约 1 h、6 h 的两次读数或 M1 的速率与 14.76 次/秒相差一倍以上时，第 2、3 节各行用脚本 [C43] 重算。
- 本线记录：DenseTNT 06 全量账本 14:58:52 开跑，本线没有对应的放行文件；进度由负责人转来，我视为负责人的决定，只记此事实。

## 8 读了什么

- 全读：`SCHEDULE.txt`、`TRAINING_ETA.txt`、`NUPLAN_SCHEDULE.txt`、`LEDGER_TOTAL_DENSETNT_1500.txt`、`full_preflight.txt`、`full_progress_02.txt`、`survey139.txt`；`status_once_20261206.txt` 第 1–26 行（每行前 230 字）[C13][C06][C35][C20][C07][C10][C11][C05]。
- 部分：方案 `PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md` 第 13–41、81–106、122–158 行；合同 r2 第 80–100 行；`BUILD_TIMES.txt` 第 1–12 行 [C31][C28][C32]。
- 本表其余依据是今日已过闸的三份文件 [C40][C41][C42]。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7090 | contains "2026-12-06 14:40 科研（3）"
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 3 | contains "0, GPU-24d17003-cd42-7adc-fa80-2da689e6f151, 22587 MiB, 24564 MiB, 91 %"
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 4 | contains "1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, 11894 MiB, 24564 MiB, 55 %"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 2 | contains "OBSERVATION 2026-12-06T11:27:36"
C06 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\TRAINING_ETA.txt | regex ^DenseTNT seed 20261007: epochs_done=11/30 | exactly 1
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 1 | contains "2026-12-06T14:58:16+08:00"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 4 | contains "5883 MiB, 26229 MiB, 57 %"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 3 | contains "91250331648"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_progress_02.txt | 1 | contains "pid": 631115, "live": true, "exit_code": null, "committed_rows": 1549, "committed_windows": 9"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\survey139.txt | 1 | contains "2026-12-06T14:51:34+08:00"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\survey139.txt | 4 | contains "32607 MiB, 16922 MiB, 15188 MiB"
C13 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^NDPNet rate 3.0204 h/epoch from BEGIN 2026-12-02T22:47:56\+08:00 .* seed 96.7 h$ | exactly 1
C14 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^NDPNet 06 end ~12-06 23:27; NDPNet 07 end ~12-11 00:06$ | exactly 1
C15 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\TRAINING_ETA.txt | regex ^  mean_all: remaining 19 epochs ~ 33.16 h | exactly 1
C16 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\TRAINING_ETA.txt | regex ^  mean_last3: remaining 19 epochs ~ 32.29 h | exactly 1
C17 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^DenseTNT 07 end ~12-07 19:30 to 12-07 20:23$ | exactly 1
C18 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^Option B: NDPNet 08 on GPU1 end ~12-11 20:09 to 12-11 21:02; DenseTNT 08 on GPU0 end ~12-13 03:05 to 12-13 17:06$ | exactly 1
C19 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^DenseTNT seed range 51.0-65.0 h | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_1500.txt | regex ^DenseTNT rate 14.76 fwd/s: per seed main 62.1 h, subset 237.0 h, rest 338.4 h, all 637.4 h$ | exactly 1
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_1500.txt | 1 | contains "executor's rough rate 14.76/s; unstable"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7037 | contains "NDPNet 06 完成后的终态传输与 133 样例需另写派发"
C23 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\DELIVERY_DENSE06_SAMPLE_FAILURE.md | 25 | contains "No module named 'numpy._core'"
C24 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\DELIVERY_CPU_PASS_GPU_DEFERRED.md | c7e8ffae00a9a939d525bac04e0fbca75080b0c3ed3ca7a0b4fca3dd0e1a8ebc
C25 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md | 12 | contains "40.54 GB per seed"
C26 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\HANDOFF_NDPNET_DENSETNT_COORDINATION_2.md | 14 | contains "Shared disk capacity changes substantially"
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_1500.txt | regex ^DenseTNT 3 seeds, main \+ noise reading subset: 897.2 card-hours; 1 card\(s\) 897.2 h = 37.4 d; 2 card\(s\) 448.6 h = 18.7 d; 3 card\(s\) 299.1 h = 12.5 d$ | exactly 1
C28 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 88 | contains "Pending same-seed SDC errors/cuts"
C29 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C30 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 89 | contains "CL436 items18 has a reshape using 14"
C31 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 132 | contains "3–5 天"
C32 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\BUILD_TIMES.txt | regex ^  elapsed_seconds n 101 sum_h 2.993 | exactly 1
C33 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^nuPlan scale 1.4509; NDPNet nuPlan seed ~140 h; DenseTNT nuPlan seed ~74-94 h$ | exactly 1
C35 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^118 only, from 12-13 17:06$ | exactly 1
C36 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^  1 seed\(s\) serial: NDPNet ~12-19 13:24; DenseTNT ~12-16 19:05 to 12-17 15:24$ | exactly 1
C37 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\LEDGER_SNAPSHOT_20261206_1300.txt | 3863 | contains "nuPlan 243 已建 20/20 批"
C38 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\readback.txt | 2 | contains "PASS"
C39 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 17 | contains ""updates_per_epoch": 24244"
C40 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\NOTE_LEDGER_PAUSE_RELEASE_THROUGHPUT_20261206.md | 3fa9d00ef1be7548311b28654ced85f6b01706a9397d249f03d5fbca5933918b
C41 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_118_SEED08_LAUNCHER_PREP.md | 200c9c2eaf2f69165693c587b504a8cca0ef0c01672a85ece19e46dd16719e38
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DISPATCH_NUPLAN_READONLY_SURVEY_ADAPTER_DESIGN.md | e7f3bde16d203646af6043ce63efeed241a1fb663328e16c5a8dcd6fd1d0b294
C43 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\tools\ledger_total_r2.py | 5f00e6a035a7319b4821a09a706002c29b7f9c317ade6a1f95f796f119d5ce0d
C44 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^reading-bearing subset \(N1, N1b at 0.1 m; N2 both eps\) 12591428 ratio 3.8164$ | exactly 1
C45 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^remaining deltas \(N1, N1b at 0.3/1.0/3.0\) 17978760 ratio 5.4493$ | exactly 1
C46 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 15 | contains "NVIDIA GeForce RTX 4090"
C47 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_preflight.txt | 5 | contains "3643790, 26206 MiB"
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\outputs\LEDGER_TOTAL_DENSETNT_1500.txt | regex ^DenseTNT 3 seeds, main ledgers only: 186.3 card-hours | exactly 1
C49 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 84 | contains "删 0.3、1.0、3.0 m 三条曲线"
C50 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 20 | contains "阶段性（two-seed interim）"
C51 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\NUPLAN_SCHEDULE.txt | regex ^  3 seed\(s\) serial: NDPNet ~12-31 06:00 | exactly 1
```
