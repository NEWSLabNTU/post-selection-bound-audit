# Claude 复审：A4 正式 raw 重跑 · readback 最终批准文本 V1

- 审查对象：`READBACK_APPROVAL_REQUEST_FINAL_V1.md`（`fc92d745…`）、最终计划 `READBACK_FINAL_V1.json`（`615b018b…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

VERDICT: PASS

## 已复核

1. **与已审草案的差异。** 我独立比对，共 5 处变化，与清单一致：
   - `limits.action_seconds` 从 120 改为 300（N18，允许的限额变更）；
   - status；
   - `target_plan.path`、`target_plan.sha256`、`target_plan_sha256` 改为指向已登记的最终 launch 计划 `3fd885f2…`。

   回传封套 64 MiB 和 gate overhead 60 s 均未改动。
2. **绑定。** launch 验收 `1e6b7d3d…`、launch 回执 `59c752e0…`（与磁盘上的 stdout.bin 及验收记录一致）、marker、launch 批准复审 `7ba095b1…`，全部一致。
3. **范围声明。** 三句范围声明与 gate v14 的 `PROC_SCOPE`、`UNKNOWN_SCOPE`、`LOG_SCOPE` 逐字一致，并放在代码块中。R1 覆盖 readback 窗口。
4. **occupancy 规则。** 只有拿到认证终态、且独立扫描三项（match、unreadable、unknown）均为 0，才释放 occupancy；其余情况一律保留，并如实登记。hold 不受影响。
