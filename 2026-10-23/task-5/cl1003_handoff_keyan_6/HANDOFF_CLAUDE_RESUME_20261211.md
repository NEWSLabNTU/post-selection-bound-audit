# Claude 复工交接｜科研（6）统筹｜2026-12-11

Tier 1 - 如果交接漏项，可能重复计算或误判验收；先回读各线原始回执即可纠正。本文只交接状态，不是派发、签核、启动或发布许可。
Action: none

## 先读这三件事

- 台账是实验计划和裁定的准据。[假设与推理台账](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit)｜[研究日志](https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit)。本稿接在原《科研（6）》统筹交接 [C01] 后；各执行会话接回自己的原目录，不覆盖产物。先用 research-core，数值解读再用 research-analysis。
- **7b 全部正式计算已结束；优先接回结果解读。不要再读留出标签。** 正在运行的作业只要正常就不要动，先回读终态。完训、账本写完、证书或验收通过、归档交付是不同状态。
- 主实验希望约 12/20 收齐，12/29 是硬截止。优先处理会阻挡下游的实际问题；不增加无关测试、守护代码或泛化式补丁。保留冻结设计，一次动作一次前向不为提速改 batch。设备只需要剩余显存够用；不杀其他人的进程。机器/路径变化先核同窗一致性与断点，已归档窗口不重算。台账与日志中的日期、时点均为台北时间。以下服务器数字为 12/11 上午最后已核实快照，不保证打开本文时仍是最新。

## 1｜AutoBot nuPlan：留出线 7b 与「留出套用连接」

- **已完成**：12/9 18:39 在 241 CPU 正式正常退出，18:48 回读确认正式接标签一次、4,817 窗、退出码 0。22 项登记输出和补充分析已封存。原关键路径的最后计算就是正式接标签与评分；不是只完成 G4 演练，也不是已写完总结。 [N01]
- 工程历史仅用于解释回执：原入口误把覆盖回执的摘要当统计表；R2 从已绑定回执取覆盖计数，原窗口和假设不变。修正版只读预跑停在标签边界，随后按新版单次许可正式运行。原路径：T5/cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/formal_join_review_20261209；绑定新版单次派发回执 [C02]。**[C02] 证明这次派发身份，不单独证明运行成功。**
- **Claude 接手**：从已封存的登记汇总及补充汇总开始，逐项对应原登记与限定条件，区分主要结果、补充分析和不可判定；写收尾稿，再由统筹记入台账。不重跑，不重开标签，不把计算结束写成已经结案，不授权发布。用户明确把解释留给 Claude。

## 2｜MTR WOMD（不是同名的 nuPlan 作业）

| 线 / 主机 | 交接时观察 | 下一步与边界 |
|---|---|---|
| 07 训练 / 241 | 12/10 13:01 完训 40/40，退出码 0；原 NAS 检查点副本已验。 | 无需重训。不要把下面 139 的 07 证书误叫仍在训练。 |
| 08 训练 / 241 GPU1 | 12/11 10:35 读到第 18/40 轮、32,513 步；当前为 a0002。原额已用，从第 8 轮完整检查点恢复；额外一额度已启用、尚未使用，tmux 每 10 分钟检查。[C03] | 按当前速度估 12/12 下午完训。只读确认结束码、40 轮和 NAS 副本；不另加额度或手动重启。 |
| 06 证书 / 241 → 133 | 241 原连续前缀 718 窗保留；133 已验收独立尾段 750 窗、399,982 动作。另由 133 接中段零基 [718,5108)，共 4,390 窗、2,318,044 动作。10:29 主机日志显示中段计算达到 1,059 窗，其中首个 809 窗分段已归档验收，其余 250 窗只见计算进度。 | 最初「约 20 小时」已失效。不动既有三段；终态验中段 S06_MIDDLE_DONE、各段 ARCHIVE_VERIFIED.json，再核三段覆盖 5,858 窗、无洞无重叠；不能凭单段 PASS 宣布整份交付。133 活动日志根 /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210。 [N02] |
| 07 账本与证书 / 139 | 跨机同窗核对曾通过。正式账本已验收 5,858 窗、3,150,786 动作，证书在账本通过后自动接上；10:25 主机读到证书 3,085/5,858 窗。按夜间平均估 12/12 凌晨 1 点算完，验收另计。 | 原目录 /var/tmp/thsxw_mtr_womd07_139_20261210。等证书 READBACK_PASS、LEDGER_DONE 及两个 READBACK.json；只读聚合元数据，不打开预测值或标签，不重复提交。 |

## 3｜NDPNet / DenseTNT WOMD

| 线 / 主机 | 交接时观察 | 下一步与边界 |
|---|---|---|
| NDPNet 07 训练 / 118 GPU0 | 12/10 21:48 完训 32/32、387,904 步；最终权重验过，卡交给 DenseTNT 08。 | 不重训。与 243 上的 07 账本区分。 |
| NDPNet 08 训练 / 118 GPU1 | 10:35 活跃，348,000/387,904 步；按夜间增量估 12/11 20:00–21:00。 | 原日志 ~/ndpnet_womd_prep_20261202/formal_08/20261008.log。先核原终态与最终权重；不自动上 08 正式账本。 |
| DenseTNT 08 训练 / 118 GPU0 | 12/10 已批准和启动 [C08]；10:29 已完成 7/30 轮，实测约 103 分钟每轮，估 12/13 凌晨 1–2 点完训。06/07 的主账本已分别完成，各 5,858 窗和 3,299,254 行，不等于第三颗已完训。 | 原日志 ~/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008.log；终态核退出码 0、30 轮、727,320 步和原顺序摘要。 |
| NDPNet 06 正式账本 / 243 | 约 10:35 取得 SQLite 只读边界：5,294/5,858 窗、2,984,903/3,299,254 动作，写入进程仍活。[C04] 按夜间速度估 12/11 16:15 写完，验收另计。 | 旧作业保留机械盘原位置；写锁期间不拿 DB 体积估速度。看原退出码及 CPU 验收，不另起一次 GPU 证书。 |
| NDPNet 07 正式账本 / 243 NVMe | 用户已批准与 06 并跑，不依赖 06 完工。10:25 主机日志确认提交 898/5,858 窗、550,866/3,299,254 动作。[C05] 夜间速度估 12/13 傍晚写完，随 06 结束后实测更新。 | 读 ~/ndpnet_densetnt_evalprep_20261203_s07_20261210/runtime_s07_formal_20261210/run.log 的 NDP_LEDGER_PROGRESS（只在成功提交后写累计窗数与动作数）[C05]。收尾核退出码、正式 receipt 和 NDP07_FORMAL_READBACK_COMPLETE。07/08 热读和活动 SQLite 用 243 NVMe，验收后才按约定归档至机械盘；08 未放行。 [C05] |

NDPNet、DenseTNT 正式计划都是 06/07/08 三颗，但训练、主账本、证书/验收和后续评分各有独立准入，不要由种子数推导已放行的任务。原协调路径：T5/cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep。

## 4｜Wayformer：142 的 WOMD 与 CL807 nuPlan 分开

- WOMD 06：10:28 正在第 122/150 轮、第 121 轮检查点完整，无结束回执；暂估 12/12 凌晨结束。[C06] P1/P5/P6/P7 目前只准备，没有启动评估。先核 P1 原 run_end 和最后完整权重摘要，再核后续所需绑定与放行。241 的 20 份冻结评估分片只核了清单和存在性，未打开内容。
- WOMD 07：10:35 正在第 43/150 轮、163,129 步；第 42 轮检查点完整，同种子数据清单一致。[C07] 按已跑均速约 12/13 下午结束。07 已经占用 142 GPU0 对应 MIG；此前 08 完成后的转交已执行，不再启动一次。WOMD 08 未启动。
- CL807 nuPlan 08：20/20、退出码 0、最终清单已经写成。[C06] 这是生成任务跑完，不等同于 WOMD 08 训练，也不等同于已评分。原「CL462 接续」认终态；「Wayformer 07/08 打分准备」按已有签核及绑定推进，不从本稿取得打分或标签许可。

## 5｜PMSD：ML 与上海两路；既有 GitHub 是结果主档

- [双架构开发试验](https://github.com/YatmingLuk/Hidden-Trajectory-Overconfidence-Under-Synchronized-View-Loss/blob/f7443b550c93b1218e37b21f339ab1b96e9420ca/docs/pedroam_calibration/PMSD_DUAL_DEV_PILOT_20261211.md)：小改为匹配容量的双流 additive/product，大改为读原生事件时标的 QueryBridge [N03]。现有 3 组、28 个物理窗只是开发数据。小改有分数改善，但相对匹配加法的优势不稳；大改学习中心出现跨趟反转。没有满足独立整趟验证，也没有证明同步丢失效应。 [N03]
- [掩码复算](https://github.com/YatmingLuk/Hidden-Trajectory-Overconfidence-Under-Synchronized-View-Loss/blob/c026db607a60ded0ffe4755f91699c8c53b1dc95/docs/pedroam_calibration/PMSD_PILOT_MASK_CONTRAST_20261211.md)｜[固定中心运动上下文原型](https://github.com/YatmingLuk/Hidden-Trajectory-Overconfidence-Under-Synchronized-View-Loss/blob/b6d6637a0deb56fb99e8104ec1a9fc648e92e931/docs/pedroam_calibration/PMSD_FIXED_CENTER_CONTEXT_NEXT_20261211.md)｜[时钟对照与上海时间误差](https://github.com/YatmingLuk/Hidden-Trajectory-Overconfidence-Under-Synchronized-View-Loss/blob/5f791d33191568dbaaa7ad1f4e4f10737d716d75/docs/pedroam_calibration/PMSD_CLOCK_CONTROL_AND_SHANGHAI_TIME_MARGIN_20261211.md)。ML 下一步：找合格独立行程，先验原生时标、同趟独立参考和可比较窗；两种架构继续并行，用同窗、强位置基线、相同值序与固定中心，区别格内时钟和重分格影响，同时看区间分数、覆盖与两尾。南特 A8 是一次性、已使用队列，24 窗旧模型未胜过位置插值；不要重开，不再拿旧窗反复拟合以追结果。
- 上海只做现有原速两片的路线事件对照。[YouTube](https://www.youtube.com/watch?v=m8g004WReRs&t=266s)：3:03 平地、4:12 仍在茂名北路、4:22 转弯、4:29 跨进吴江路路口、5:16 楼梯正门、5:17 电梯口。[Bilibili](https://www.bilibili.com/video/BV1hU4y1D727/)：1:55 平地、2:42 转弯仍在茂名北路、2:50 到吴江路、3:21 楼梯、3:23 电梯口。下一步找双方可见的同一固定入口线，分别标最后明确线前与第一帧明确线后；未核好不做双侧过线结论，不拿转弯代替，用户不在上海，不请其补录。上海路线证据不是 ML 独立预测验证。
- v3 跨家族复审的批准已用完；新调用先展示确切材料包再授权。包应含实际模型代码、配置和损失、冻结数据角色、结果和失败记录，不发只有文字的摘要；上次设置输出上限 80,000，没有截断，不代表下次自动获批。PMSD 用户要求 2 分钟复盘、1 分钟接下一轮，以实质增量为准；成果只入原私有 GitHub，聊天给链接。

## 接手顺序

1. 「留出线7b」先做封存汇总解读与结案草稿。
2. 「科研（6）」对接各执行会话：优先核 243 NDPNet 06、118 NDPNet 08、142 Wayformer 06、139 MTR 07 证书的终态；同时保留 133 MTR 06 的分段口径与 241 MTR 08 已有一次额度。本文不会取消或增设任何服务器监控。
3. 然后再排 08 的账本和 Wayformer 训后各阶段。已通过的读验不重复；需要另签的正式运行不提前做。PMSD 不必等算力主线，ML 与上海照既定两路推进。

## 证据索引与读取边界

T5 指 D:/Codex/2026-10-23/task-5。见下列本机原回执的摘要。读过中央台账定向条目、相关运行日志和回执字段；133/139/118 的本轮实时聚合读数没有被写成独立回执，本稿将其当有时点的监测记录。未读封存标签、预测数组、7b 统计值；未变更服务器或交付目录。若更新冲突，取任务自己的已绑定最新终态，而非本稿估算。 [N04]

```claims
C01 | sha | T5\cl1003_handoff_keyan_6\HANDOFF_CL1003_KEYAN_6.md | be64b74ae54e9563a9d0702c988781f3422cc54108e722f773d1e96671585495
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\HO7B_DISPATCH_COVERAGE_R2_ONCE_RECEIPT.json | e013816f1435ec9944ca8942b03aaa560c773d753e9fa47536260b2e3c7f524e
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6745_10.4.42.241\stdout.txt | 0fecfcbe0320314d294e533f634a9bf8940d607c240253b56c7f2cb515afde0f
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6746_10.4.42.243\stdout.txt | e7d181a6684258a31e6f7373c6302ea202f6835ad24397666033fed9517b0dba
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6743_10.4.42.243\stdout.txt | ba4ca7cdc1291458027ba61a17272d1eb2a773ff5f00cb24373ea5ef84ad1847
C06 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2582_10.2.15.142\stdout.txt | fef94827c6168955faa9570f5822fcacb2062bd5649a964b4c7537c22c557798
C07 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2583_10.2.15.142\stdout.txt | 2cf37282c24b863603517b9bce5bde748dcf06acf8895dab71aa03c1f9d3b489
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\launch_two_20261202\RUN_DENSETNT_S08_GPU0_20261210_READBACK.txt | 5a69db7e2731709d455274661bfcf3ced5b9279f4d57918bf5da23130ed2195a
N01 | nocode | observed 7b terminal and follow-up reads already reported in the project conversation; status summary, not a new claim about code
N02 | nocode | terminal archive observation and live 133 segment counters; no new acceptance or numerical parity claim
N03 | nocode | summary of the linked private GitHub development experiment and aggregate; not an acceptance assertion about code
N04 | nocode | evidence inventory and declared reading scope for this handoff
```
