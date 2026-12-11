VERDICT: BLOCK

## 复审者

Codex（OpenAI / GPT-6 家族）。实现者为 Claude Opus 5.5（Anthropic），属于已知跨家族复审。本次使用现有 Codex 会话，非 fresh。已核对请求及其清单的两个 SHA-256，清单中的 33 个文件也逐项匹配。以下按用户采用的分级原则判定。

## BLOCKING

### B1 — 中断在首次 close 调用之前发生，仍能跳过关门

**位置。** `main()` 在原执行段的异常处理器里写记录，随后才进入单独的 finalization try。进入 `finalize()` 后，又在调用 close 前做 policy 读取和 `relock_observed` 写入。此时即使是首次 Ctrl+C，也会落入统一的 `interrupted_finalization` 分支，该分支记录后直接抛出，没有尝试 close。若在原执行段的异常处理器写记录时再次中断，甚至可以跳过第二个 try。 [execute_delegated_action_v5.py:312](../execute_delegated_action_v5.py#L312)、[execute_delegated_action_v5.py:497](../execute_delegated_action_v5.py#L497)

**复现。** 只读内存探针使用真实 `main()`、`finalize()` 和 `finish()`。模拟 runner 已返回，policy 观测为 `OPEN_ONCE`，仅在 `relock_observed` 的 `_write_steps()` 注入一次 `KeyboardInterrupt`。实际没有调用任何 gate 子进程，方法记录给出 `gate_left_open=true`，随后抛出中断。这里尚未启动 close，因此仍有一次本地关门机会。

**分级与修复。** 这会让 operational 授权继续开启，超出只影响标签的范围。把首次 close 的保障放在 open 已尝试后就生效的收尾边界内，隔离关门前的非必要记录写入，并区分「close 尚未调用」与「close 已调用、提交结果不明」。给前者补一个回归，验证只调用一次 close。后者维持下面第 3 点的不重试决定。

### B2 — 复审验过请求文档，却仍能运行另一个计划

**位置。** 驱动按现场文件计算计划 SHA，`check_review()` 只比对执行驱动和请求文档。用于生成批准原文的 `APPROVAL_TEXTS.json` 在其后读取，也没有参加该次比对。v20 允许某些合法范围内的限额变体，并且只要求 approval 的 `plan_sha256` 等于实际计划，未检查固定批准文字中的旧计划 SHA 是否仍与实际计划相同。 [execute_delegated_action_v5.py:200](../execute_delegated_action_v5.py#L200)、[execute_delegated_action_v5.py:297](../execute_delegated_action_v5.py#L297)、[execute_delegated_action_v5.py:370](../execute_delegated_action_v5.py#L370)、[execute_delegated_action_v5.py:411](../execute_delegated_action_v5.py#L411)、[a4_action_common_v20.py:347](../a4_action_common_v20.py#L347)、[a4_action_common_v20.py:428](../a4_action_common_v20.py#L428)

**复现。** 保持真实复审文件清单、请求文档和批准模板，在内存中把 upload 计划的 `limits.action_seconds` 从 120 改成 240，并提供符合格式的合成 PASS 回执。真实 `load_plan()`、`check_review()` 和 `validate_approval()` 均接受变体，固定批准原文仍含原来的 120 s 计划 SHA。未调用 gate 或 runner。

**分级与修复。** 这是未复审限额可以进入真实授权链的问题，超出只影响标签的范围。复用 `REQUEST_RECORD.json` 已有的两个最终计划与 `APPROVAL_TEXTS.json` 条目，在接受复审和生成批准前核对实际使用的字节。给替换计划限额及替换批准文本分别加开门前拒绝用例。 [REQUEST_RECORD.json](REQUEST_RECORD.json)、[UPLOAD_REQUEST.md](../BINDINGS_V4/UPLOAD_REQUEST.md)

### B3 — VPN 证据无条件声称已单独提权

**位置。** 委托记录保留现有 VPN 方法。该方法要求单独对无参数 `rasdial` 申请 `require_escalated`。驱动实际通过通用 `subprocess.run` 调用 `rasdial`，并无条件把 `require_escalated=true` 写入证据。v20 把这个布尔值作为开门前置条件使用。驱动没有接收独立提权调用的证据，运行方式也未能证明按方法做了独立提权。 [委托决定](../DELEGATED_DEPLOY_DECISIONS_20261108_V1.md)、[既有 VPN 方法](../../POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md)、[execute_delegated_action_v5.py:135](../execute_delegated_action_v5.py#L135)、[execute_delegated_action_v5.py:401](../execute_delegated_action_v5.py#L401)、[a4_action_common_v20.py:455](../a4_action_common_v20.py#L455)

**复现。** 在 policy 副本的干跑中注入普通成功的 `rasdial` 返回，整个路径没有提权调用。真实 wrapper 仍生成 `require_escalated=true`，随后真实 gate 接受。合成测试本可模拟已提权结果，但目前生产代码也没有接收、核验或区分该结果的路径。 [干跑 VPN 记录](../test-evidence/Tc99/o/a4_stab_bundle_20261108_v1/VPN_EVIDENCE_V1.json)

**分级与修复。** 此字段控制真实授权，超出只影响标签的范围。沿用已有独立无参数检查，将其实际执行的方法记录作为 wrapper 输入，在开门前核对并继续应用现有新鲜度约束。若拟改变为整条 wrapper 获得提权，需要用户明确决定，且记录应如实描述提权对象。

## 四个特别判断

1. **上轮 B1 部分关闭。** open 提交后子进程报中断、runner 在有或无记录目录时中断，这些已覆盖并通过。首次 close 前的收尾中断仍能绕过关门，见本轮 B1。
2. **上轮 B2 的两条写入故障路径已关闭。** `finish()` 先保存最后一版步骤，再判定成功。最后一次 STEPS 写入失败使 exit 为 2，方法记录中的 `wrapper_success=false`。方法记录写入失败也使 exit 为 2，打印值为 false。两项均在本次复跑中通过。 [execute_delegated_action_v5.py:173](../execute_delegated_action_v5.py#L173)、[test_execute_delegated_action_v5.py:373](../test_execute_delegated_action_v5.py#L373)
3. **同意 close 子进程本身已被调用而中断时不自动重试。** `gate_close_interrupt` 的已知开门状态应明确保留 `gate_left_open=true`，`gate_close_commit_interrupt` 已观测到关门则保留 `CLOSED_PENDING_RESULT`，两者都停止并保留证据。若读不到 policy，应明确记录门禁状态未知，不能从 `gate_left_open=false` 推断已关闭。任何后续手动处置由用户决定。这和 B1 的首次 close 尚未尝试是两种情况。
4. **修复说明列出的用例在结果文件中均有对应项。** 已核对 4×8 矩阵、runner 与 rasdial 中断、两项记录写入故障、12 个合成复审拒绝、3 个真实复审拒绝、4 个接受形式、16 个 probe 检查及所列门禁前置用例。干跑结果含 A–G，A 和 E 各两个子例，F 和 G 的真实关门结果可追溯。矩阵里的 `bad_audit` 仅注入 before-SHA 错误，未宣称覆盖其他审计字段。SystemExit 测试注入的是 9，并在测试进程内检查重抛类型。 [修复说明](../BINDINGS_V4/BINDING_REVIEW4_FIXES.md)、[故障结果](../BINDINGS_V4/EXECUTOR_V5_TEST_RESULT.json.txt)、[干跑结果](../BINDINGS_V4/DRY_WALK_EXECUTOR_V5_RESULT.json.txt)、[矩阵注入](../test_execute_delegated_action_v5.py#L148)

## NON-BLOCKING

- 当前复审请求规定第一行必须完全匹配，历史 parser 有意接受开头空行和加粗首行，且有正例。它仍拒绝 BLOCK 加引述 PASS 或有条件 PASS。建议让格式说明、parser 与测试采用同一规则。 [REQUEST.md](REQUEST.md)、[execute_delegated_action_v5.py:200](../execute_delegated_action_v5.py#L200)
- v20 已登记的 N1、N2 继续沿用可选失败证据离线重判。当前两份计划与 V3 字节相同。按 Phase 2.5 核对了 raw 的 19,200 步、seed 1001、lr 0.0003、q full、GPU cap 7,168 MiB 和 9,216 MiB 启动门槛，执行绑定未改 trainer。数据角色为 D0/V0，V0 ADE 对 V0 真值计算。上传使用 120 s / 2 MiB，raw 使用 36,000 s / 44 MiB 输出 / 60 MiB 回传及独立的前缀存储限额。 [RAW_LAUNCH_REQUEST.md](../BINDINGS_V4/RAW_LAUNCH_REQUEST.md)、[trainer](../DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py#L131)、[评估器](../DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v2.py#L37)

## 实际重跑与写入

- 指定 Windows Python 3.9 `-B test_execute_delegated_action_v5.py`，101/101，exit 0，输出目录 `test-evidence/Ucdf`。
- 原样运行 `-B dry_walk_executor_v5.py`，本机无参数 `rasdial` 返回 exit 0 但输出无 NEWSLAB442，预检拒绝，首个正例断言使脚本 exit 1，未进入 gate。 [预检拒绝记录](../test-evidence/Tf19/o/a4_stab_bundle_20261108_v1/METHOD_RECORD_V1.json)
- 用相同干跑入口补测，仅额外注入本机 VPN 查询结果，真实 gate 在 policy 副本运行，SSH Popen 仍按原测试注入。A–G 均通过，exit 0，输出目录 `test-evidence/Tc99`。 [F 记录](../test-evidence/Tc99/oF/a4_raw_task_20261108_v1/METHOD_RECORD_V1.json)、[G 记录](../test-evidence/Tc99/oG/a4_raw_task_20261108_v1/METHOD_RECORD_V1.json)
- B1、B2 的额外验证用 Windows Python 从 stdin 执行，只在内存注入。未连接服务器。live policy、预注册和合同 SHA 复验一致。持久写入仅为本回执和测试自动生成的证据目录。本复审不解锁服务器动作。
