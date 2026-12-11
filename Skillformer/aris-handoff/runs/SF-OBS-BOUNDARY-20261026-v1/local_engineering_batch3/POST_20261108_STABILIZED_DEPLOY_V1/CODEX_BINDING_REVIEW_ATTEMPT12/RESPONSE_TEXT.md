VERDICT: PASS

# 静默窗口字段修复第十二次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。这是已知跨家族复审，沿用原会话，非 fresh。

## BLOCKING

无。第十一次复审 B1 已关闭。静默字段取自本次用户确认的剩余窗口，记录缺失或窗口不足时，驱动会在相应 gate 或 runner 步骤之前停止。

## NON-BLOCKING

**N1　请求文档引用了旧版批准模板。** `BINDINGS_V11/UPLOAD_REQUEST.md`、`RAW_LAUNCH_REQUEST.md`、`RAW_READBACK_REQUEST.md` 第 5 行都把 V11 的 `APPROVAL_TEXTS.json` 标成 V10 的 `5337bd8c…`，并只列出固定文本、R1 和 VPN 三段。实际 V11 SHA 为 `6824074896e92e94664eec5f1ae2383890af054f6e209d7ca47eabb8149140ea`，驱动还会追加静默句。三个文档第 12 行另有正确的静默句说明，第 10 行的历史引文时间范围仍停在约 17:50，却已包含后来的「至少4天」。机器清单绑定正确的 V11 字节，固定文本在请求和模板间逐字一致，R7 实际批准引用正确的静默确认并包含完整静默句。影响限于人工阅读和复核。建议下一版生成器在组装请求时使用新模板 SHA，把静默句写入同一段组装说明，并把本次答复单独标注时间。见 `build_bindings_v11.py:49–66`。

## 四项专门判断

1. **上一轮 B1 已关闭。** `QUIET_CONFIRMATION.json` 的字节与审查清单绑定。结构、正整数分钟数、非空问答和时区在 probe / VPN 认领前检查。读入时钟后，用 v20 相同的 margin 和动作限额计算所需整分钟，并把 60 分钟作为下限。用户窗口扣除已过时间后向下取整，未来起点或不足窗口会在 `INIT_CLAIM` 和 init 前拒绝。批准 JSON 的字段是该时刻的剩余分钟数。随后 init 前、open 前和 runner 前均按同一个截止点复核。open 后窗口不足的用例以未执行的状态关闭 gate 并登记 `NOT_RUN_NO_RETRY`。见 `execute_delegated_action_v12.py:432–454,609–624,687–704,714–760`、`a4_action_common_v20.py:447–477`。
2. **实际批准里的证据分工和措辞充分。** 探针记录当前进程，CL107 决定和转达回复支持与已有 CL107 并行，静默问答支持不启动新增 preflight 或 launch。新句包含确认记录 SHA、原话、起点、总分钟数、剩余和所需分钟数，明确排除 CL107 继续运行，并说明原 R1 只覆盖我方训练、本字段单独依赖本次确认。委托和 R1 原文仍作为历史引文保留。实际生成的 R7 批准包含上述各项。人工文档偏差见 N1。见 `build_bindings_v11.py:28–32`、`execute_delegated_action_v12.py:669–719`。
3. **窗口读法保守。** 本地逐字比对问答摘录和确认 JSON。4 天等于 5,760 分钟，记录以 2026-11-08 10:15 UTC 为起点，比记录中的约 10:17 UTC 收到答复更早。保守截止为 2026-11-12 10:15 UTC。用本机 UTC 扣除经过时间适用于这份用户确认，服务器时钟偏移仍用于原有的服务器期限换算。额外的内存边界检查确认，readback 在三个检查点均接受剩余 3,600 秒，剩余 3,599 秒均拒绝。见 `USER_QUIET_CONFIRMATION_VERBATIM_20261108_V1.md:5–11`、`execute_delegated_action_v12.py:447–452,690–709`。
4. **其余绑定和测试可核实。** 对比 v11 与 v12，增量为静默窗口和相应本地记录。三份计划、CL107 决定、转达回复及进程名单在 V10 和 V11 间逐字节相同。v20 文件和 v21 包装的固定 SHA 与上一轮一致，生产 readback 计划仍可通过原有链校验。结果文件中保留上一轮 196 个用例键，新增 19 个键逐条对应修复说明。A–H、R1–R7 都有结果。本次 R7 写入 5,737 分钟，落在本次测试时刻的计算范围 [5,736, 5,737] 内。送审结果中的 5,745 来自较早的测试时刻。见 `BINDINGS_V11/EXECUTOR_V12_TEST_RESULT.json.txt`、`BINDINGS_V11/DRY_WALK_EXECUTOR_V12_RESULT.json.txt`。

## ARIS Phase 2.5 与实际重跑

- 请求、清单及清单内 62 项 SHA-256 均匹配。训练参数、种子、数据拆分、损失和 V0 对真实目标的评估沿用已审计划。生产回读仍绑定原 raw 启动及进程读取范围，动作限额 300 s，回传限额 64 MiB。一次性认领、失败留痕、reconcile 和 hold 规则沿用原链。
- Windows Python 3.9 `-B test_execute_delegated_action_v12.py` 退出 0，215 项通过，证据目录 `test-evidence/G839`。
- Windows Python 3.9 `-B dry_walk_executor_v12.py` 退出 0，A–H、R1–R7 通过，证据目录 `test-evidence/F37f`。使用 policy 副本、真实 v21 gate 和 runner，注入 SSH `Popen` 和 VPN 转录。R7 登记 `READBACK_PASS`，目标 `RELEASED`，终态 `COMPLETE`。
- 补充的本地只读检查核对了问答原文、静默确认字节、三个新鲜度阈值和机器清单中的批准模板 SHA。

本轮无服务器连接、网络命令、真实 rasdial 或提权。真实 policy、预注册和合同的 SHA 前后相同。本复审结论仅适用于本次绑定。
