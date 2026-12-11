VERDICT: BLOCK

# Raw readback 执行绑定第九次跨家族复审

复审者为 Codex（OpenAI / GPT 家族），实现者为 Claude Opus 5.5（Anthropic）。这是已知跨家族复审，沿用原会话，非 fresh。

## BLOCKING

### B1　独立运行目录修好了预检恢复，但放开了同一条目的重复 init

`execute_delegated_action_v9.py:482–491,572–598,637–640` 为每次调用创建新记录目录，只独占认领各自的 probe 和 VPN 证据。两次调用用不同的合格证据时，可以分别通过「条目不存在」检查。gate 的 before-SHA 和条目检查在写入之前进行。底层 writer 用普通存在性检查判断 pending 路径，在原子替换 policy 前没有再次比较当前字节（`a4_action_gate_v20.py:36–46,81–97,162–165`，`aris-handoff/tools/update_execution_policy_gate_v8.py:312–332,340–355`）。原子替换因此仍可写入基于旧 policy 的完整快照。

**本地复现。** 用两个 v9 调用、各自的新 probe 和 VPN 证据、同一份 policy 副本和真实 gate。在调用 A 的 init 已通过全部检查、即将写审计时暂停 A，让 B 走完 init、open、注入 SSH 的 runner、close、record-result、reconcile。B 登记 `READBACK_PASS`，将目标释放并写入 `COMPLETE`。随后恢复 A，A 的 init 也成功，把 policy 覆盖回 readback `LOCKED_NOT_STARTED`、`attempts_started=0`、目标 `LAUNCHED`，擦除了已经登记的终态。A 随后的 open 被已有结果目录拒绝。整个复现只有一次注入的 SSH `Popen`。

证据位于 `test-evidence/Ttwa_shup/`。在 `r/a4_raw_readback_20261108_v1/` 下，A 为 `R20261108T034747934_82ed`，B 为 `R20261108T034749885_1631`。两个 `POLICY_INIT_AUDIT_V1.json` 的 before SHA 相同。B 的 reconcile after SHA 为 `f84002fd…`，最终 `p.json` 的 SHA 为 `efa4ff7c…`，与 A 的 init after SHA 相同。两份方法记录和 A 的 `STEPS.json` 保存了上述结果。补充的顺序测试 `test-evidence/Jez6t59dx/one/` 还确认，第一次已经调用 init、但 init 在提交前返回 2 时，换证据能再次调用 init。这也越过了第八轮提出的「gate 前可恢复，尝试 init 后仍一次性」边界。

**分级。** 此缺口影响授权链和已认证终态，能够回滚 policy 中的真实登记语义，超出只影响本地可选失败证据标签的范围。

**建议。** 保留每次调用的独立日志。在只读预检通过后、首次 init 之前，按 policy 和条目独占创建一份共享的执行认领。进入 init 的认领保留，即使子进程报错或未提交。用两份独立合格输入加交错 init 回归测试，要求第二份调用到不了 gate，且已登记的终态和占用不被覆盖。保留原有 gate 和输入认领规则。

## NON-BLOCKING

本轮无新增。fix4 已登记的本地离线标签问题沿用原分级。

## 四项专门判断

1. **上一轮 B1 部分关闭。** R4 证明，任务仍在运行时的本地探针拒绝不会消耗条目。新证据合格后能走完一次真实 gate 链。顺序情况下，已登记条目也会拒绝再次调用。不同合格证据的调用仍可在 init 前重叠，且未提交的 init 也能再次尝试，见上面的阻断。
2. **上一轮 B2 的原复现已关闭。** `execute_delegated_action_v9.py:427–470,659–690,734–763` 从 policy 读取目标，方法记录同时保存 gate 条目、目标条目和 reconcile 状态。单次 reconcile 的四种判定符合本链的提交语义。`NOT_COMMITTED` 要求当前 policy 仍为上次确认的 SHA、目标仍处于原先活跃状态、无匹配提交审计。`COMMITTED_RELEASED` 要求审计 after SHA 命中、目标已释放且终态指向本 readback。`COMMITTED_RUNNING_BY_READBACK` 同样要求 after SHA 命中，目标仍在运行且无终态。其余或 policy 不可读记为 `UNVERIFIABLE`。R3 实测提交后注入 exit 2，wrapper 仍失败，方法记录正确写出已提交释放。提交后中断仍重抛。审计链失败与当前可见的提交状态各自保留。上面 B1 的并发写入缺口仍须处理。
3. **缩短目录名合适。** 时间戳加短随机后缀便于定位，独占创建保护旧记录。在本机重跑中，单测最长审计文件路径为 243 字符，干跑最长文件路径为 244 字符，其中最长审计路径为 237 字符，均在本次测试的 260 字符限制内。实际测量范围大于修复说明中的约 228 字符。
4. **修复说明的测试声明均有对应结果。** `BINDINGS_V8/EXECUTOR_V9_TEST_RESULT.json.txt` 的 167 个结果包括两条 busy→clear 用例、已登记条目的重复调用拒绝、10 条 reconcile 故障、8 条时钟检查和 32 条 gate 矩阵。真实入口 R3/R4 及既有 A–H、R1/R2 都可在 `BINDINGS_V8/DRY_WALK_EXECUTOR_V9_RESULT.json.txt` 定位。现有重复调用用例是在第一次已经登记后启动第二次，未覆盖两个 init 的交错。

## ARIS Phase 2.5 与实际重跑

- 请求、清单和清单内 43 个文件的 SHA 全部匹配。V8 与 V7 的三份计划和字段差异文件逐字节相同。本轮改动在本地执行与记录层，训练种子、超参数、数据拆分、损失及 V0 对真实目标的评估沿用原绑定。readback 仍绑定原目标和原限额。
- Windows Python 3.9 `-B test_execute_delegated_action_v9.py` 退出 0，167 项通过，证据在 `test-evidence/L5fa`。
- Windows Python 3.9 `-B dry_walk_executor_v9.py` 退出 0，A–H、R1–R4 通过，证据在 `test-evidence/K285`。真实 gate 和 runner 使用 policy 副本，SSH `Popen` 与 VPN 转录均为注入。
- 交错 init 补测的驱动脚本起初多断言了 A 能再次 open，实际被结果目录拒绝。随后独立核对了两份 init 审计、B 的 reconcile 审计、两份方法记录及最终副本 SHA，确认阻断是已登记终态被覆盖。顺序补测也复现了 init 未提交后可再次调用。

本轮没有服务器连接、网络命令、真实 rasdial 或提权。真实 policy、预注册和合同的 SHA 前后相同。本复审不授权服务器动作。
