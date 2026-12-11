<!-- Relayed by the user in the Claude Code session on 2026-11-09 (~21:40 local), pasted verbatim below. Reviewer as stated: gpt-6.1-sol, effort xhigh, same Codex review session as rounds 1-3; cross-family relative to the author. Request: CODEX_REVIEW_DISPATCH_V4.md. -->

**复审模型 `gpt-6.1-sol`，推理强度 `xhigh`。** Codex / OpenAI GPT 家族，与作者 Claude Opus 5.5 / Anthropic 跨家族。沿用前轮会话。15 份送审及参考文件的 SHA-256 均匹配，第 3 轮存档也已核对。本轮只读审查了源码和存证，未重跑测试、连接服务器或修改文件。

第 3 轮第 **1 项已关闭**。D4 恢复了 `limited_support` 的全部登记条件，也保留了证据充分时的 `not_supported`。缺失必需作业只阻止 `limited_support`。其余五项各有修复，但下面的路径仍会影响实际放行、终态验收或信号范围。 [D4 决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V3.md:125) · [预注册判定](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:552)

## 阻断项

1. **E 的 U 裁定和 Q 第一段仍有未定义的分支。** D3 第 54 行要求工具状态必须是 `COMPUTED_PENDING_STAGE2_BUDGET`，同时又允许待裁定或未确定状态附用户裁定。对 `U_UNDETERMINED`，`qualifying_t_k` 为空，现有文字没有说明合法裁定如何进入 gate。普通路径还应明确核对用户确认的是预算内**最小**合格值。另一个反例是 Q 第一段有一条配置或 I/O 失败，已成为 `FAILED_ACCEPTED`，但没有 OOM 或断连证据。它既不触发 Q-b，也不符合重试条件。应明确规定 Q-a 须六条均 `COMPLETE_ACCEPTED` **且通过工程门槛**。非稳定性失败无法按登记规则收尾时，停下报告。 [D3 决定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/DELEGATED_DECISIONS_V3.md:50) · [Q 第一段判定](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V4.md:46) · [登记的 U 规则](D:/Codex/Skillformer/aris-handoff/config/preregistration.json:403)

2. **E-det 的合计吞吐缺少共同计时口径。** 设计第 55–62 行定义了单条速率，却没有定义并行对的分母。假设单跑耗时 100 秒，两条同起点的并行 run 分别耗时 100 和 240 秒。相加各自速率会得到 13.6 步/秒，超过单跑 9.6 步/秒的 1.2 倍，但这对作业实际是 1,920 步除以 240 秒，即 8 步/秒。应规定用同一训练墙钟窗口计算并行对的吞吐，记录实际训练重叠。无法证实重叠时，维持单条。学习门覆盖参照 run、C10 的三类 checkpoint 和两项辅助预算均已补齐。 [E-det 设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V4.md:54)

3. **C7 仍缺两段验收之间的状态约定，以及早期失败的证据约定。** 第一段释放占用后，现有驱动要求 `task-readback` 的目标恰好仍有活跃占用，照用会拒绝第二段。应写明第二段是针对**已释放且终态已登记**的目标的独立只读动作，按首段登记的文件清单和 pin 取回证据，无须再次 reconcile。另需规定合法缺档如何验收。现有 trainer 在第 0 步评估成功后才写对应记录，评估本身遇到非有限预测时，可以有有效失败记录却没有 step-0 行。第二段须区分这种合法缺档和本应存在但缺失、截断或校验失败的文件，否则一个真实数值失败可能永远无法成为 Q-b 所需的 `FAILED_ACCEPTED`。五种 NUMERIC 和两个收尾阶段已列全。 [C7 设计](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V4.md:132) · [现有占用前检](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/execute_delegated_action_v13.py:667) · [step-0 写入顺序](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_RAW_STAB_DIAG_V1/formal_s6_train_v6.py:500)

4. **探测在 warm-stop 内已做到跨目标、跨模式单次消费，但与现有执行驱动各用一套记录。** `warm_stop_v4.py` 独占创建 `SERVER_SANITY/probe_claims/<probe>`，执行驱动只检查和创建探测目录里的 `USED_BY.json`。同一份合格探测可以先被一个工具消费，再被另一个工具接受，与清单的“一份探测只能用于一个动作”冲突。应共用现有的独占消费标记，补测两个方向的复用拒绝。标签、命令和目标路径核对已补齐。 [停止工具消费路径](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/warm_stop_v4.py:205) · [执行驱动消费路径](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/execute_delegated_action_v13.py:648)

5. **`warm_stop_v4.py` 的信号路径仍不能按现有边界放行。** `startof()` 将任何 `/proc/<pid>/stat` 读取失败都当作 `none`。如果扫描看见成员而其 `stat` 读失败，第 91 行会跳过该成员，第 101 行仍对整个组发 TERM。收尾时第 143 行也可能把同类读取失败当成快照成员已消失。KILL 虽增加了起始时间复核，第 134 行最终仍向数字 PID 发信号，复核和送达之间可以换进程。应区分已退出与无法核实，遇到后者拒绝发信号或宣告清场。发信号时可沿用本线已有的 pidfd 绑定，在绑定后复核身份和受保护命令行。传输标签和过滤器非零退出的修复已成立。 [v4 信号与清场路径](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/warm_stop_v4.py:69) · [本线 pidfd 实现](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_DETACHED_LAUNCH_V1/a4_detached_process_v3.py:235)

## 历史 V0 停止动作

**按存证，未见进程范围越界。** 用户委托覆盖 V0。停前记录的四个成员都在 V0 warmer 的组和会话 `4114459`，TERM 后立即清空，未进入 KILL。停止与独立复扫的 SSH 均退出 0。两份探测中，D0 warmer 的 PID 集合和能识别为另一主线的七个 PID 均一致。流程上，执行发生在 v3 的第 3 轮回执之前。这次成功记录只证明实际走过的 TERM 路径。 [停止记录](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/SERVER_SANITY/warmstop3_stop_w0728_v0stop_20261109T204052/METHOD_RECORD.json) · [停前探测](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/v0stop_20261109T204052/stdout.txt) · [停后探测](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/v0stopchk_20261109T204057/stdout.txt)

## 非阻断

记录器封套的逐文件字节预算、第二段的具体字段名，以及 E-det 时间戳的序列化方式，可以在实现和代码复审阶段核对。预算工具的两并行情景按理想的 `/2` 折算，建议标明这一假设，并在取得 E-det 实测后更新。清单已正确记下 V0 已停，无须再执行一次。 [预算情景](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v4.py:134) · [回读清单](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261109_STEP2_PREP_V1/READBACK_CHECKLIST_V4.md:35)

VERDICT: BLOCK
