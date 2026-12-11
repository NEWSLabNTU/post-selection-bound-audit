# 诊断 raw v2 单次只读回读批准文本草案

状态为 DRAFT，待 Claude 复审和用户单独批准。新条目 `a4_raw_diag_readback_20261107_v1` ATTEMPT1，目标为已锁定的 `a4_raw_diag_task_20261106_v2` ATTEMPT1。目标 plan SHA-256 `dc1b9a452ecc807231360fb575d09facc6a0d8512330a10e2d86d9db3c505dc9`，握手绑定的 launch SHA-256 `44c4bc2cd5cd98f057289f7cfc972392f45aaecbf439aa6483a7bf582c4b5534`。本草案 plan SHA-256 `45f433271ebc087c93c209ee22d7acce2bbd2e5f0d55e88bef71bd159367fc8e`。

## 待用户签发的单次批准

我批准用 gate v11 和 runner v11 对上述目标的原任务根执行一次只读 task-readback。进程识别范围为以下原文。

`read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes`

目标训练请求为 `diagnostic_observation=true`。在原任务证据白名单之外，仅批准 R1 的下列可选诊断原字节。

`read progress/progress.jsonl (2 MiB) and progress/nonfinite.json (1 MiB) as optional diagnostic bytes`

回传时校验大小和 SHA。诊断文件的有无不参与任务终态判断。`last_validation_state.pt` 不读取或回传。原证据白名单包括目标身份与终态控制、既有 stdout/stderr、已有 GPU 观测，以及仅在 COMPLETE 验收路径下允许的三件训练产物。只读目标根及上述进程识别范围。无信号、GPU 查询、启动、重试、重连或清理。

回传总上限为 68 MiB（71,303,168 B），plan 动作时限为 120 s。沿用 v11 预算，远端传输时限为 447 s，本地 runner wall 为 492 s，审批窗口按 759 s 加时钟余量核对。

## 签发和验收

- 另存最终计划，只把 status 改为 READY_FOR_SEPARATE_USER_APPROVAL。绑定最终 plan、本文、Claude PASS 和用户批准原文。填写当次授权截止、VPN 和有效时钟证据、现场共存、静默、唤醒、占用窗口和互斥确认。
- 全锁 init 后 open，按原方法仅对这一条 runner 命令申请提权，执行一次。返回后先 close，再验收及 record-result。`READBACK_PASS` 表示传输和本地验收通过，目标结论按单独的 outcome 记录。
- 仅在现有 v11 规则认证终态且独立扫描命中、不可读、未知均为 0 时 reconcile 释放目标任务占用。运行中、未决、证据不合格或传输失败时保留占用。保留目标的原 launch 记录和证据，`read2-final-20261105-hold` 继续有效。诊断结果不参与 U，也不解锁 output_only。
