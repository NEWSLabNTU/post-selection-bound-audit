VERDICT: PASS（读取一执行链 v4 交付复审，无 blocking）

这个 PASS 只针对交付本身。全量读取一的 upload 和 read 仍要用户分别批准，并且要等 d0b09 收尾、K 线禁令解除之后才能 init。

## 核对

1. **改动范围：** v3→v4 的 diff 只涉及 FILES、import 和 SHA 绑定。实质改动只有一处：`validate_approval` 先交给固定 SHA 的 evidence v1（`c51cd450…`）做 `validate_approval_fields`。`running=false` 时，五项必须全为 null；`running=true` 时，仍然固定原 T8 路径和 SHA。其余门禁一行没变。
2. **plans：** `FULL_V2_V4` 的两份 plan 和 B1 轮的 v3 plan 相比，只有 `chain_sha256` 不同，其他字段逐项相同。执行请求另存为 V4，旧文件都还在。
3. **测试：** `powershell -File run_tests_v4.ps1` 结果 12/12 OK，exit 0。
4. **真实 plan 走查：** 在 policy 副本上，用真实 `full_v2_upload_plan_v4.json` 走了一遍。plan 范围是 352 个父日志、3,295 个分片，reader 上限 4,500 s。
   - gate v4 init 和 open 都通过。批准按如实情况填写：`running=false`，五项全 null，使用 t8c1102b 时钟。
   - runner v4 走到 `ssh.exe`、`shell=False`、stdin 为 PIPE 的 `Popen`。全量 upload 的 payload 是 1,249,182 B，低于 2 MiB。
   - close 后状态为 `CLOSED_PENDING_RESULT`，再 open 被拒绝。
   - 真实 policy 没有变化，记录目录我重定向到了 scratchpad。

## Non-blocking

1. `verify_read1_d2_certificate_v2.py` 仍然 `import k_read1_common_v3`。v4 的 chain 绑定了 checker v2 本身，但没有绑定它导入的 common v3。checker 只用到 common v3 的 `require`、`read_pin`、`load_exact`、`canon` 和若干常量，没有用到 `validate_approval`，所以不会把 `running` 重新强制成 true。不过 common v3 的字节没有被 chain 固定。下次改 checker 时，建议把它的依赖一起绑定，或者改成按 SHA 加载。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。没有连接服务器，没有改真实 policy，也没有初始化任何条目。临时文件已删除。
