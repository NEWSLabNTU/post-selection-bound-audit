# D 的安全执行方法

当前 v1.0 scheduler PID 和 dev PID 都在运行。不要现在执行关闭，不要给任何进程发信号，也不要替换运行中代码。

## 何时执行

仅在以下条件同时满足后执行：

1. 当前 dev 已正常完成并完成其 reservation 提交或保留；
2. v1.0 scheduler 已正常退出；
3. 新开只读命令确认没有 `production_entry.py ... serve` 指向 v1.0；
4. v1.1 以新代码目录、原 production config、原 SQLite 启动成功。

旧 scheduler 的 socket 若异常残留，v1.1 会拒绝启动；不要自动删除，暂停并报告。

## 启动 v1.1

建议并列部署代码目录：

`/mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_1`

继续使用原配置：

`/mnt/disk1/thsxw/unitraj_av2_v1/configs/task_C_cross_stage_ledger_v1_0/production.json`

启动后先运行 `status`，确认下列 HELD 行仍精确存在：

- token：`7b3c59de99244229871ea6af6c805d06`
- task：`task-d-dev-smoke16-v1`
- output：`/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_smoke_2026-10-23_v1`
- reserved：`1073741824`

然后调用：

```text
python3 -B <v1.1>/production_entry.py \
  --config /mnt/disk1/thsxw/unitraj_av2_v1/configs/task_C_cross_stage_ledger_v1_0/production.json \
  close-held \
  --token 7b3c59de99244229871ea6af6c805d06 \
  --expected-task-id task-d-dev-smoke16-v1 \
  --expected-output-root /mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_smoke_2026-10-23_v1
```

该 v1.0 遗留任务没有已登记 PID，因此命令会使用 `LEGACY_UNBOUND_PATH_QUIESCENCE`：调度器忽略本次只读 RPC 客户端本身，拒绝其他任何引用该树的进程，并要求两次树快照稳定。若 D 能从可信 launch receipt 找回原 PID/start ticks，可同时提供 `--worker-pid` 和 `--worker-start-ticks`，改用精确进程身份退出证明。

成功响应必须满足：

- `state == CLOSED_RESIDUAL`；
- `files_modified_or_deleted == false`；
- `committed_residual_bytes` 等于当时重新测得的实际分配字节；
- `released_unused_bytes == 1073741824 - committed_residual_bytes`。

2026-10-23 16:55 UTC 的只读快照为 765,952 字节，仅作预期值，不可替代执行时复测。完成后再次 `status`，确认该行不再计入 reserved，而同额残留已增加到 scenes committed。
