VERDICT: BLOCK

# Raw readback 执行绑定第八次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。这是已知跨家族复审，沿用原会话，非 fresh。

## BLOCKING

### B1　探针拒绝会永久占用同一条目的执行目录

`execute_delegated_action_v8.py:425–449,519–531` 在检查探针之前，用 `mkdir(exist_ok=False)` 独占创建 `EXECUTION_V8/<entry>`。如果探针仍看到 raw 任务进程，驱动在 gate 之前正确拒绝，但执行目录已经留下。目标退出后，即使用新的 CLEAR 探针和 VPN 证据再次进入本地驱动，也会在读取证据之前抛出 `FileExistsError`。policy 里此时连 readback 条目都没有，使用这一正式入口仍无法继续。

复现使用现有 v8 测试 fixture 和 policy 副本。第一次加入 watchdog 的进程行，得到探针拒绝，gate 和 runner 调用次数均为 0，副本字节不变。第二次换成新的 CLEAR 探针和 VPN 标签，同一入口仍抛出 `FileExistsError`。原始证据见 `test-evidence/R52b0jeh4/probe/out/a4_raw_readback_20261108_v1/METHOD_RECORD_V1.json`，两份探针在同一 fixture 的 `p/busy` 和 `p/clear`。

**分级。** 这项影响单次回读的执行边界。一次本地拒绝就能挡住未来唯一已绑定的服务器动作，超出了可选失败证据标签。

**建议。** 将探针校验和只读预检与正式的一次性执行目录分开。预检拒绝可写独立证据，正式目录在通过预检、即将 init 时才独占创建。一旦尝试 init，保留原有的一次性限制。增加同一目标「仍在运行 → 本地拒绝 → 退出后新探针通过 → 只发生一次 gate/runner 调用链」的回归用例。

### B2　reconcile 提交后子进程报错，方法记录把已释放的占用写成 unresolved

`execute_delegated_action_v8.py:609–639,680–689` 把 reconcile 的非零退出或审计检查失败直接写成 “the target occupancy unresolved”。`report/observe`（第 401–422、471–491 行）只读取 readback 条目，因此异常和中断路径都缺少目标占用及终态字段。真实 writer 先落审计，再原子替换 policy（`aris-handoff/tools/update_execution_policy_gate_v8.py:340–355`），子进程可能在替换之后才失败或被中断。

在 policy 副本上用真实 gate 和 runner、注入 SSH `Popen`，只在真实 reconcile 成功提交后把子进程回执注入为 exit 2。驱动退出 2，reconcile 恰好一次。policy 的目标占用实际为 `RELEASED`、终态为 `COMPLETE`，reconcile 审计的 after SHA 与副本完全一致。方法记录仍称占用 unresolved，且没有 `target_state`。证据见 `test-evidence/Clnt_7r0a/r/a4_raw_readback_20261108_v1/` 中的 `METHOD_RECORD_V1.json` 和 `POLICY_RECONCILE_AUDIT_V1.json`，对应副本为同一测试根的 `p.json`。补测还在现有 stub 上覆盖了提交后中断和错误审计。原交付的 `readback_reconcile_bad_audit_recorded` 已模拟提交，但断言只看退出和调用次数。

**分级。** 这项影响已认证终态和真实占用的交接。可选失败证据的标签规则不适用。

**建议。** 保留子进程失败或中断的退出语义，且绝不再调用 reconcile。记录时重新读取 readback 条目和目标条目，对照已有审计和当前 policy SHA，区分仍占用、已提交释放、状态无法核实。将实际观察到的占用和终态写进异常路径的方法记录，覆盖提交前拒绝、提交后报错和提交后中断。

## NON-BLOCKING

本轮无新增。fix4 已登记的两项离线证据标签问题沿用原分级。

## 四项专门判断

1. **readback 绑定通过。** 独立比较草案与最终 JSON，只改变 `/status`、`/payload/target_plan/path`、`/payload/target_plan/sha256` 和 `/payload/target_plan_sha256`。目标路径与 SHA 来自 live policy 中的 `a4_raw_task_20261108_v1`，状态及占用均为 `LAUNCHED`，SHA 为 `8d6c25c3…`。`RAW_READBACK_REQUEST.md` 中的固定批准段与 `APPROVAL_TEXTS.json` 一致，逐字包含 `PROC_SCOPE`、`UNKNOWN_SCOPE`、`LOG_SCOPE`。限额与读回范围沿用草案。见 `build_bindings_v7.py:38–42`、`a4_action_common_v20.py:487–493`。
2. **时钟绑定足够。** `execute_delegated_action_v8.py:362–381,554–579` 由同名、同目录、全锁的单次 PASS 条目确认 `SUMMARY.json`，再比对 measurement 与 summary 的 result，并将当前 measurement 字节的 SHA 交给门禁。用本地真实历史条目验证得到 `b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a`。这验证的是来源，时效仍由 gate 和 runner 校验，包括 86,400 s、往返时间和偏移。现有历史记录在台北时间 15:29 左右过期，过期后沿用独立审批的时钟测量流程即可。见 `a4_action_common_v20.py:464–478`、`a4_action_runner_v20.py:153–177`。
3. **占用预检与正常 reconcile 路径符合设计，异常收尾仍有 B2。** 活动占用集合必须恰好为本 readback 的目标，且全局无 open 条目。只有登记 `READBACK_PASS` 才调用一次 reconcile。gate 重新验收原始返回与目标绑定，最终检查要求 `RELEASED`、当前 readback 和 `RELEASE_OUTCOMES`。认证的 `FAILED` 作为负结果保留并释放占用，`RUNNING_BY_READBACK` 保留占用且 wrapper 不成功。见 `execute_delegated_action_v8.py:538–547,680–706`、`a4_action_gate_v20.py:54–80`。
4. **探针能挡住仍可见的任务进程，完整流程仍有 B1。** 对本次动作新取的同账户 `ps` 快照，任何非白名单进程都会拒绝，包括 watchdog 和 trainer。探针提供的是某时点的进程快照。即使没有任务进程，认证终态仍取决于回读的独立清零扫描与 watchdog 证据。设计中列名的 19 个测试键均在 `EXECUTOR_V8_TEST_RESULT.json.txt` 中，两条 readback 干跑也在 `DRY_WALK_EXECUTOR_V8_RESULT.json.txt` 中。已有未知进程拒绝用例确认单次拒绝，但没有检查拒绝后恢复本地入口。见 `execute_delegated_action_v8.py:246–289`、`test_execute_delegated_action_v8.py:773–826`、`a4_detached_remote_v14.py:253–276`。

## ARIS Phase 2.5 与实际重跑

- 请求和清单 SHA 与用户提供的值完全一致，清单中 40 个文件的 SHA 均匹配。V7 的 upload 与 raw launch 计划和 V6 逐字节一致。readback 增量沿用 v20，未改变训练种子、超参数、数据拆分、损失或 V0 对真实目标的评估。回读用原任务身份、结果目录及证据，未新增训练动作。
- Windows Python 3.9 `-B test_execute_delegated_action_v8.py` 退出 0，158 项通过，目录 `test-evidence/N131`。
- Windows Python 3.9 `-B dry_walk_executor_v8.py` 退出 0，A–H、R1、R2 通过，目录 `test-evidence/M014`。R1 经真实 gate 释放并记录 `COMPLETE`。R2 篡改曲线后登记 `READBACK_FAILED`，占用保持 `LAUNCHED`。
- 补充的本地 fixture 复现和真实 gate 故障注入均确认了上面的两个阻断。所有测试只使用副本和注入的传输或子进程结果。

本轮未连接服务器，未运行网络命令、真实 rasdial 或提权调用。真实 policy、预注册与合同的 SHA 前后相同。本复审不授权服务器动作。
