VERDICT: PASS（通用时钟链 gate v7 / runner v8 / preparer v5 交付复审，无 blocking）

这个 PASS 只针对工具交付，不授权时钟测量或任何服务器动作。

## 核对

1. **改动范围：**
   - gate v7 仍按固定 SHA 加载 v5 状态机，只做两处改动：一是共存字段改用固定 SHA 的 evidence v1（`c51cd450…`）；二是另外核对决定 JSON 同目录下真实的 `OTHER_MAINLINE_REPLY_V1.md`，要求它的 SHA 与 JSON 里登记的一致，且大小 ≤1 MiB、是普通文件。
   - 任务名不再写死。`running=false` 时五项必须全部为 null。
   - 远端动作仍是 runner v6 原样执行的单次 `date`。超时、单次执行、不重试、active-hold 和 VPN 等事实检查都没有改。
   - runner v8 在 SSH 前调用同一个 `validate_coexistence`，会再核一次回复文件。
   - preparer v5 把决定 JSON 和回复文件复制到实例目录，并生成一个标明“未授权”的模板，不打开 policy，也不连接服务器。
2. **测试模式隔离：** `--test-records-base` 只能指向 `test-evidence` 下名为 `CLOCK_GENERIC_V1` 的目录，并且禁止和真实 policy 同时使用。真实记录根里仍只有 t8c1102a 和 t8c1102b，没有测试残留。
3. **复跑：** `run_tests_v1.ps1` exit 0，共 9 例：3 个正例（1 个 running=false、2 个 running=true）都走到了 SSH 的 `Popen`，结果 record PASS，之后再 open 被拒；5 个反例（false 带字段、true 全为 null、决定 SHA 错、任务名不符、回复文件 SHA 错）在 gate 和 runner 两处都被拒绝，`Popen` 一次都没调用；超时用例记录为 FAILED。测试记录根长度 109，生产根长度 108，最长证据路径 186 字符，都低于 240。旧版本未改动。

## Non-blocking

1. WK 的决定 JSON 要等用户的 WK 共存决定写定之后才能生成。preparer 会把另一主线的回复复制为 `OTHER_MAINLINE_REPLY_V1.md`，回复的 SHA 必须和原件 `37d21c65…378d` 一致。
2. 按另一主线的回复，WK 进入 B1 期间我们不能运行。时钟测量本身只是一次约 1 秒的 SSH，执行 `date`，负载可以忽略，但仍然要避开 WK 的 B1 时段，以及用户批准的 WK 状态读取时刻。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。没有连接服务器，没有改真实 policy。
