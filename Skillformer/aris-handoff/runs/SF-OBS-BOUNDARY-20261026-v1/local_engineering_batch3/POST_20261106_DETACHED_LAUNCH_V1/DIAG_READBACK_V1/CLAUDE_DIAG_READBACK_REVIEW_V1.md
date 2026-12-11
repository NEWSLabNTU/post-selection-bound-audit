VERDICT: PASS（诊断回读草案，0 blocking）

- **manifest**：13 项全部一致。真实 policy 为 `780f6100…`；目标条目 `a4_raw_diag_task_20261106_v2` 当前为 `LAUNCHED`，marker 是 `…:5c41170c…`。
- **plan 草案**（`45f43327…`）：
  - 新条目为 `a4_raw_diag_readback_20261107_v1`，非 legacy。
  - target 绑定原 plan `dc1b9a45…`，remote_root 为原任务根。
  - 进程识别范围采用扫描修订后的原文。
  - 回传上限 68 MiB，动作时限 120 s。
- **批准文本草案**：写明了 R1 的两个诊断文件，且不读取 `last_validation_state.pt`。终态认证与释放占用沿用 v11 的规则。
- **复跑**：`test_a4_diag_readback_draft_v1.py` 退出码为 0。两条预期拒绝（未 record 就 reconcile）都已出现；真实 policy 前后没有变化。
- **预期结果**：用户手动查看过 state，状态为 `FAILED`（child_exit 2），result 和 watchdog 文件都已存在，因此回读应能认证为 FAILED，并释放占用。

审查者：Claude Opus 5.5（Anthropic，cross-family，会话不是 fresh）。
