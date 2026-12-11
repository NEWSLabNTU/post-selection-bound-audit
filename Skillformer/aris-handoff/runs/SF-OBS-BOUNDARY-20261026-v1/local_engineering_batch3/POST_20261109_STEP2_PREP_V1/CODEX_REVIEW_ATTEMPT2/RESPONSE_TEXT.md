<!-- Relayed by the user in the Claude Code session on 2026-11-09 (~21:30 local), pasted verbatim below. Reviewer as stated: gpt-6.1-sol, effort xhigh, same Codex review session as round 1; cross-family relative to the author. Request: CODEX_REVIEW_DISPATCH_V2.md. -->

**复审模型 `gpt-6.1-sol`，推理强度 `xhigh`。** Codex / OpenAI GPT 家族，对 Claude Opus 5.5 / Anthropic 的跨家族复审。

送审文件、参考文件、上轮回执及两份预热进程身份记录的 SHA 均已核对。服务器存档显示 `computeu2` 通过 21 项、跳过 1 项，`estimate2` 通过 4 项。预热停止自测覆盖了正常 TERM、错误身份和再次停止。两条真实预热进程的存证只核验了身份。本轮只读，未重跑测试、连接服务器、运行训练或修改文件。

**授权核对。** D1–D7 对应综合方案第六节的七项授权，保持了三学习率、三种子、三种 q、双臂和 codec-2 的规模。决定记录明确保留了预注册写入、Q 下 joint 身份变更、规模确认、删除和 B 给用户。L 的 `1e-3` 证据缺口、L-b 的拟议偏离、A4 与正式网格及回退的独立性，也已在草案 v2 中写明。以下阻断涉及执行路径、证据义务和登记口径，不重新选择已委托的方案。 [委托决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V1.md:16)

## 阻断项

1. **U 工具已修好，回读清单仍会调用旧版。** `compute_u_v2.py:92–141` 正确处理零分母，也正确区分“另一臂已不合格”和“仍待裁定”。计划 SHA 与 `READBACK_FINAL.json` 一致。但清单第 86 行仍写 `compute_u_v1.py`，会恢复上轮的整曲线拒绝。改成明确的 v2 命令，并写明遇到 `PENDING_RULING_ON_UNDEFINED_RATIO` 或 `U_UNDETERMINED` 时不得冻结 U。预算情景可照报。清单对 `verified.outcome`、reconcile 和 final check 的区分已修好，应保留。 [回读清单](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V2.md:76)

2. **预算 v2 改善了计时，但 Q 路线的 E 成本算错。** `estimate_grid_budget_v2.py:41–45,119–159` 固定按 L 的 **8 raw + 8 output_only + 5 joint** 计算 E。Q 的两段合计是 **9 + 9 + 3**，分段等待和回读也不同。工具还把所有 COMPLETE 的 B/L/Q 样本按 head 混合，且所谓 `observed_concurrency` 仍包含训练前准入及被拒绝的进程时段，不能当成训练并发。修正为按已选分支列 E 的工时和墙钟情景，将所选候选的已验收数据与跨候选敏感性情景分列，并把该指标标为准入占用并发。现有 `F=E−T`、失败样本不进速率、区间并集和 codec-2 串行计时都可保留。正式网格 **54 + 9 + 9** 的计数正确。 [预算工具](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v2.py:119)

3. **D4 把工程缺失状态写成了会覆盖已有反证的最终判定。** 决定记录第 76 行、草案第 93 行和设计 C8 都写“任一必需作业失败就判 C1 为 `indeterminate`”。预注册第 552–555 行另有明确的 `not_supported` 条件。例如 joint 失败可以阻止 `limited_support`，但不能把已依法取得、满足登记条件的反向区间抹掉。应将缺失状态单列，并保留原判定分支的优先关系。D2 同样应区分缺证据、点估计触发 2a、反向区间触发 `not_supported`，以及 2b 的两个相同数值 LR。缺种子没有正式均值、禁止幸存者均值、预先登记并列规则和数值失败后暂停，均可保留。数值失败禁重跑的措辞也应与已登记的基础设施重试范围区分。 [D4 决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V1.md:71) · [预注册判定](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:552)

4. **批次 E 的入口和判定存在循环依赖。** 设计第 12、25–33、49–51 行要求 E 通过正式 gate，使用已冻结网格。但 Q 的 E 第一段要用 `1e-3` 的结果决定最终网格。D3 又要求按 U 跑，同时直接引用要求 19,200 步的 §3.4 数值门。若 U 为 3,840，学习警报也没有任何晚于 3,840 的点。应写清工程入口如何预先获批两条条件路径、如何在 E 后锁定正式网格，以及 E 专用的完成步数、验证 cadence、低端学习门和告警口径，保留原 §3.4 不变。Q 第一段还须区分已验收的稳定性失败与未启动、传输或基础设施失败，并说明“停止并报告”后何时可进入第二段。D3 的并行确定性检查和 V0 非有限预测比例，也需要实际的对照、产物和预算，现有 E 清单与端到端测试都未落实。 [执行链设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V2.md:8)

5. **正式 worker、失败验收和暂停终态仍有断点。** C1–C7 已补上显式 attention、正式投影、joint 检查和 codec-2 身份设计。但 run v15 第 284–296 行仍要求开 recorder 就必须有诊断 variant，现有失败记录验收也只接受 B/L/Q 的 variant–attention 配对。照当前设计构造无诊断 variant 的正式请求，开 recorder 会被 worker 拒绝。C4 用 `exit 2` 识别数值失败也不足，stage v17 第 541–543 行会对配置、I/O 等错误返回同一码。应给正式与 E 明确的 recorder 成功及失败验收契约，以经核验的失败类型触发暂停，并补 `PAUSED_AFTER_FAILURE` 到 supervisor、readback、占用释放和未启动作业续排的端到端路径。C7 还应明确成功但发生重缩放时的日志、截断标记，以及每次独立回传的验收。320 MiB 是 recorder 整体峰值配额，不能当成每个文件各自可用的配额。 [C4–C7 设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V2.md:49)

6. **预热停止工具仍可在缺少新鲜证据或没有尝试记录时发信号。** `warm_stop_v2.py:90–94` 只检查 `CLEAR` 和 stdout SHA，不核验探测时间或原始探测回执。第 129–132、159–165 行先 SSH、后独占创建记录目录，还只凭 `RESULT` 文本判成功。重复调用可能先发信号才发现记录已存在，SSH 超时也可能在没有尝试记录的情况下留下不确定结果。另在第 49、64–72 行，进程列表管道失败可能表现为空，延迟后的 KILL 也只认数字组号，未复核存活成员仍属原预热组。应先核验并占用本次证据和记录位置，再发信号。扫描失败或身份无法确认时停止，成功须同时核对传输退出码、可验证的空组和独立复探。`t2048` 的 TERM 当即成功，未覆盖这些路径。 [停止工具](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/warm_stop_v2.py:46)

## 非阻断意见

- **咨询归因有两处需校正。** Fable 原文 SHA 尾段是 `1bcb`，决定记录写成 `cbcd`。两份咨询都支持先检查 Q 的 `1e-3`，但具体失败后切换到 `[3e-5, 1e-4, 3e-4]` 来自 Fable。可记为 Claude 综合后采纳的决定。L 的 joint 单点也变了，应披露复现配置的偏离。
- **串行分批的修订成立。** 按 q 分批、各 q 锁定 V0 选择后再跑 codec-2 output_only、保留各 LR 的 checkpoint 引用，以及 72 小时不保证完成，均与登记依赖相容。正式动作的限额和批准仍须分别落实。
- **D7 的“只读”应限定到已获准的证据。** 现有诊断 readback 不回传快照。若根因分析需要读取服务器快照、原始 D0 输入或在服务器上重放，委托决定本身不授权这些动作。草案已正确将 roadgraph 饱和记录为观测，未把它写成首个非有限值的已证实来源。

VERDICT: BLOCK
