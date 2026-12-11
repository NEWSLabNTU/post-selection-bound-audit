# 重跑批准请求：qout1003（第 3 次预留）

请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：

- launch: `6ab99a0f4bf5a2c24b025ff989f831e8b04a1bb9b7c0dc3a7182ba04043157d7`
- readback1: `3dc69d086c14f68eed9f52bdddf149aafb6058365ba92e32b4c2ce669df17278`
- readback2: `32b8ca30b514faf0045750b1d129151af3d4cf5029f391973d55502b13bda3f6`
- readback3: `6e5fd2f4d4466ad9323b3a58e45c93797298237c80ab7e69f31a45a21aec69cf`

manifest SHA：`2fd427c4c99fb11319b688e4a17da5d487ad3d6fe2d32fc53ccbc12c5436c0ad`。窗口：GPU 等待余量 4.0 h，16 h 上限，动作上限 72660 s。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；写入范围：新 bundle 根目录（仅首次上传）和任务根目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_dr_qout1003_k3`。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

安静期问题：另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 2fd427c4c99f`。任何其他回复都视为不批准。
