VERDICT: PASS（R1 已关闭；两份草案都可以提交用户审批，0 blocking）

## 核对

1. **manifest。** 61 项 SHA 全部一致。真实 policy 为 `3906a2b9…`，测试前后不变。
2. **R1。** 只有当本地 training request 和远端 training request 都声明 `diagnostic_observation=true` 时，才读取以下两个文件：`progress.jsonl`（≤2 MiB）和 `nonfinite.json`（≤1 MiB）。读取发生在原任务判定之后，只作为可选证据，不改变任务结论；逐级拒绝 symlink；`last_validation_state.pt` 不在许可范围内。legacy 任务和普通任务都不读这两个文件。
3. **legacy readback 草案（`6ed49e5e…`）。**
   - 回读对象是原 task `a4_raw_task_20261106_v1`，原 plan 为 `083274ee…`；回读写入新条目 `a4_raw_legacy_readback_20261106_v1`。
   - 进程识别范围已明确写入 plan 的 payload 和批准文本：读取本账号全部进程的 environ，只保留命中项和计数。
   - 只读取以下文件：stdout/stderr 各 1 MiB，两份 GPU 观测各 16 KiB，三份控制文件各 64 KiB；另外只核对 completion 是否存在。
   - 回传上限 64 MiB，plan 时限 120 s。
4. **诊断 launch 草案（`364b5af2…`）。**
   - 新条目 `a4_raw_diag_task_20261106_v1`，`diagnostic_observation=true`。
   - 训练参数与原 raw 完全一致：full q、raw_waypoint、seed 1001、lr 3e-4、U=19,200、codec-1 `6a315eaf…`。四个数据 pin 与原来相同。
   - 代码集合包含 boundary v5/v6、run v5/v6、s6 v2/v3。
   - 限额：cap 7168 MiB / 36,000 s / 44 MiB / 60 MiB。
   - 草案写明“不参与 U，不解锁 output_only”。
5. **复跑。** Windows 端 `test_a4_detached_r1_v1.py` exit 0，证据 SHA 与交付一致（`e1997a96…`）；WSL 端 `--remote-local` exit 0，证据 SHA 也一致（`369413b1…`）。

## 还缺一份草案（不阻断）

诊断 launch 需要先上传新的诊断静态包 `a4_raw_diag_bundle_20261106_v1`（38 项，见 `DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json`，`ffc8350a…`）。这一步还没有 upload plan，也没有批准文本草案。请 Codex 按以往 upload 的做法生成这两份，限额沿用 120 s / 2 MiB，并在 policy 副本上走到 SSH Popen，然后交给 Claude 做快速核对。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；会话不是 fresh；本次只读本地文件并复跑了测试。
