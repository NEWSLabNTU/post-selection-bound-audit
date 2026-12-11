# 脱离式 launch 与 readback V3 · 独立设计复审

**VERDICT: BLOCK。** C 停在设计复审，交 Claude 修订。两项阻断均在 B5 的 watchdog 终止和证据发布路径。

审查者为 fresh OpenAI Codex 子智能体 `/root/raw_detached_design_v3_review`，未继承作者或执行会话。派发参数为 GPT-6-Astra / high，实际 served-model 标识未获独立核验。相对设计作者 Claude Opus 5.5（Anthropic）为 cross-family，相对 Codex 执行者为 same-family provisional。本记录由执行会话归档。

- V3 SHA-256 为 `db1dbc4158a2f63dcfe349bb5a8626842481ae2e303016e35644387b9a7d466d`。
- V2 复审 SHA-256 为 `2835245c937282c58f693f9f55edcadff3920745ec00cb5b9c1c3d4a7dce2980`。

## Blocking

1. **B5 · watchdog 会命中自己的 KILL 规则。** V3 第 10 行让 watchdog 继承 task marker。第 26 行在 TERM 阶段排除自己，KILL 阶段却要求 SIGKILL 剩余的所有 marker 命中进程。按设计字面执行，watchdog 会杀死自身，无法复扫或原子写出 `watchdog.json`，第 28 行的 `WATCHDOG_KILLED` 认证路径因此不成立。设计须明确 watchdog 在终止和内部复扫中的自我例外、证据落盘后的退出顺序，以及独立 readback 如何最终确认包括 watchdog 在内的零存活。
2. **B5 · 监督进程正常返回不足以撤销 watchdog。** V3 第 26 行允许监督进程发通知后，watchdog 立即登记 `NOT_NEEDED` 并退出。若 stage 被杀、监督进程正常处理失败并返回，spawn worker 仍可能存活。实际 spawn 见 `aris-handoff/tools/formal_data_supervisor_v3.py:30`，原清理依赖 stage 执行 finally（同文件第 55–61 行）。V3 第 25 行只定义 child_hard 时的孤儿清理。readback 的 `UNRESOLVED` 能保留占用，却无法替代硬时限回收。只有确认工作进程已全部退出并回收后，才可接受正常撤销通知，否则 watchdog 须继续履行既定截止。测试须覆盖「stage 异常退出、监督进程正常返回、spawn worker 仍活」。

## 其他设计项

| 项目 | 结论 |
|---|---|
| B1 · 终止认证 | 环境匹配修复了原 cmdline 遗漏 spawn worker 的问题。无法读取时保留占用合理。 |
| B3 · 在途互斥 | V3 第 13 行明确快速终态或握手本身不能释放占用。释放规则在设计层通过，整体运行仍受 B5 阻断。 |
| B2、B4 · 单一 startup 与 readback 证据 | 继承 V2，设计层 PASS。保持 stage 单一创建者、readback 独立身份、失败封套及历史记录不可改写。 |
| B 诊断接入 | 分派、版本化授权集合与固定 producer/consumer 差异表已给出可实现路径。须按下列范围核对运行时闭包和数据授权。 |

## 实现验收要求与溯源修正

- **纠正旧 raw 的实际版本。** 本地 `POST_20261106_SHARED_GPU_V1/A4_ACTIONS/a4_raw_task_20261106_v1/ATTEMPT1/METHOD.json` 记录 runner v6，该 runner 内嵌 remote v6。V3 第 12 行引用 remote v7 属非阻断性溯源错误。remote v6 的 `child_environment` 已设置 task-root HOME/TMPDIR，匹配方案仍有源码依据。历史未知字段继续记 unknown，本地 SSH stderr 和远端任务 stderr 分开。
- **保留完整的运行时代码 SHA 闭包。** `POST_20261106_RAW_DIVERGENCE_V1/formal_training_run_v6.py:13` 和原 run v5 仍导入 boundary v5。诊断授权集合替换 boundary 版本时，新的 REVIEWED 闭包仍须保留原 boundary v5 的确切 SHA，并同时固定 boundary v6。不得以修改旧文件字节接通诊断。沿用原 codec producer 的证据和原训练代码绑定。
- **保持数据授权和 raw 范围。** 原样传递已经验真的 `scope["data"]` 和 `scope["hashes"]`，真实 loader 会再次校验。现有 B worker 只接受 raw，因此诊断开关须限于本次 raw，output_only 保持原有范围。诊断结果不进入 U，正式 raw 仍需另行决定与批准。
- **认证同一进程实例并测试有界清场。** 扫描后发送信号须绑定同一进程实例，避免 PID 复用时命中其他任务。测试要覆盖清场期间产生的新后代、进程消失及无法认证的情况。尚未证实的零残留保持未知。未来 readback 若要读取其他任务进程的 environ 以判断归属，须把实际读取范围列入单独批准。

本轮只有本地只读复审和本记录归档。未开始实现或 WSL 测试，未连接服务器、读取服务器文件或启动任务。真实 policy 前后核对，hold 继续有效，U 未冻结。
