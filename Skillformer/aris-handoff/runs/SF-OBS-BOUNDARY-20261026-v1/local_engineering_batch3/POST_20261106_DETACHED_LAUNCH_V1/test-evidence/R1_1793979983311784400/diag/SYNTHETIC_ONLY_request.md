# 诊断 raw 脱离式单次启动批准文本草案

状态为 DRAFT，待 Claude 复审和用户单独批准。新 task 为 `a4_raw_diag_task_20261106_v1` ATTEMPT1。草案 plan SHA-256 为 `364b5af2152367d2efc3f7c3d4caf794ac1c0d97f7f5a964029d21df4bf9b410`。

## 未满足的前置条件

- 旧 raw 经独立只读回读认证终态、完成 reconcile，解除该任务的远端占用。
- 新静态包 `a4_raw_diag_bundle_20261106_v1` 的 38 项 SHA 按 `DIAGNOSTIC_BUNDLE_PREREQUISITE_V1.json`（`ffc8350ae305d1d38dc3889854f3e74fdc5df71548406541ba0b9ff33103b41f`）独立批准上传并逐项验收，登记精确 upload PASS。
- 持续核对 D0/V0 角色 PASS 和已验收 codec-1 前驱。计划沿用原 raw 的训练参数、阶段计划和四份数据清单 pin，仅接入经审查的 B 诊断入口。

## 待用户签发的原文

满足上述前置条件后，我批准用 gate v9 和 runner v9 对上述新条目脱离式 launch 一次，`diagnostic_observation=true`。只读批准的 D0/V0 训练输入和 targets、既有 codec-1 产物及新包内经验证的文件。只写新 task 根目录。共卡 cap 7168 MiB，启动所需空闲显存 9216 MiB。资源限额为 36000 s、训练产物 44 MiB、任务结果 60 MiB。显存不足按原规则停止，不轮询、不抢占。SSH 仅用于一次 launch 握手，结束后按 open/close/record-result 门禁处理，远端占用保留至另批 readback 的认证终态和复扫。无自动重连、重试或清理。

诊断结果不参与 U，也不解锁 output_only。另批的诊断 readback 可申请回传原字节的 `progress/progress.jsonl`（2 MiB）和 `progress/nonfinite.json`（1 MiB），按 SHA 验收；`last_validation_state.pt` 不回传。此次 launch 批准不涵盖上传、回读、正式 raw 或 output_only。

## 签发时填写

- Claude PASS 原件及 SHA、最终 plan/spec/任务投影 SHA、批准原文、VPN 与时钟证据、现场真实截止和占用窗口。必须先有单独授权，方可在新文件中将 plan 和 spec status 改为 READY，设置 spec 的 per-task 授权，并填写任务专用投影的授权和服务器截止，再机械更新 pin。
- 确认本机保持唤醒、K 互斥已释放、另一主线没有 GPU 任务或等卡器，静默覆盖 gate 计算的全时限和余量。按事实填写 running 和五项共存字段。`read2-final-20261105-hold` 继续有效。
