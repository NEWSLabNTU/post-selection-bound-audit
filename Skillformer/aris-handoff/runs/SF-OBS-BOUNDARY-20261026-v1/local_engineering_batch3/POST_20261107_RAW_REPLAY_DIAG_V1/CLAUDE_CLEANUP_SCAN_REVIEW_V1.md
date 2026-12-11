# Claude 复审：清理扫描修复与历史 occupancy reconcile 预演 V1

- 审查对象：`RAW_REPLAY_CLEANUP_SCAN_DELIVERY_REQUEST_V1.md`（`ac39eb08…`）、reconcile 设计（`47a97fbe…`）、manifest（`ebb5ad70…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS（无 blocking）

## 已复核

1. **文件完整性。** manifest 中 19 个文件的 SHA 全部一致；真实 policy 为 `1479ef79…`，与 manifest 一致。
2. **扫描逻辑（`a4_detached_supervisor_scan_v1.py`）。**
   - 保留了 v3 的 census 语义。只要出现 unknown，扫描就延长到 TERM 截止前，并预留写入回执的时间，TERM、KILL 和硬截止都没有延长。
   - 只对 matches 发送信号，unknown 和 excluded 一律不发；受保护的 cmdline 检查仍走 v3 的 `proc.send`。
   - unknown 只记录 pid、comm、ppid、starttime，最多 128 条；轨迹按 36 KiB 滚动。
   - supervisor v6 和 remote v7 都只改了 sweep 调用和文件名。
3. **reconcile 预演（`a4_raw_replay_cleanup_reconcile_v1.py`）。**
   - 三项条件同时成立才放行：watchdog `CLEARED` 且在硬预算内、早于 ATTEMPT2；ATTEMPT2 的独立扫描为 0/0/0；worker 输出 `REPLAY_COMPLETE`，且 SHA 与回传文件一致。我已用实际 ATTEMPT2 的回传逐项核对。
   - 只改两个字段：`remote_occupancy` 改为 RELEASED，新增 `cleanup_reconciled_by_evidence`。保留 `UNRESOLVED`，不伪造终态，hold 不释放；拒绝写真实 policy。
4. **本地复跑。** 用本机 Python 3.9 加 `-I -B` 运行 9 个测试，全部 OK；运行前后真实 policy 不变。

## Non-blocking

- **N11　Linux 生命周期尚未验证。** 这次只在 Windows 上用合成 `/proc` 测试过。supervisor v6 随下一个服务器 bundle 部署前，须在 WSL 上用真实 `/proc` 和真实的子进程生命周期跑一遍：子进程正常退出、出现 unknown 后又清掉、unknown 持续到 TERM。用服务器同款 conda Python 运行。
- **N12　授权范围的措辞。** 已批准的 `PROC_SCOPE` 写的是"only pid, comm, ppid, starttime for excluded processes"，对 unknown 没有明确说法。下一次 launch 的批准文本应写明：unknown 同样只保留这四项。
- **N13　还没有真实应用工具。** 预演工具按设计拒绝写真实 policy。真实的 reconcile 需要另一个应用工具（或同一工具的 apply 模式），它必须绑定用户批准、本复审的 SHA 和当前 policy 的 SHA。这需要再交付一次，复审后由用户批准执行。全程只在本地，不联网。
