# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`d035b9db5898bc7dbca0059556c5d5f37e3cae2f4aa55be946ad1311534aaf0c`。

按顺序的各项（[条件] 表示只在该条件成立后才可能轮到；每项只在 amended_state 于实时账本上恰好给出该项时启动；规格外的任何动作仍须单独批准）：
- 1. qraw1002 k=2
- 2. qraw1003 k=1
- 3. qout1001 k=1
- 4. qout1002 k=1
- 5. qout1003 k=1

不在批次内的 run 及原因：
- lout1001: L out
- lout1002: L out
- lout1003: definite_fail
- lraw1001: L out
- lraw1002: L out
- lraw1003: definite_fail
- qraw1001: pass

第 1 项的计划：
- launch: `a2da2ac7518d1a84c61aaf6e4f8b16a1c6dabc1da9c9ca9418b9e15fc34a244b`
- readback1: `7dfe09fa761cb65f3298f1afbe77703d7e52d42bb9b0ea3e8dd6dc1f43ba9e0b`
- readback2: `c0d012f0ed5716511e800876277437fd5abfafe61447261a8bedcab81cf6723f`
- readback3: `8102b510c37f4698844566c314cb3634a9420d298926c9c7db1a6e7079c21b2c`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-14T03:27:00+00:00；窗口确认：`a796d719741b41ad876685ff927b17bb395214dbf8185e8e71eb4ccf639a1db3`；批次有效期：窗口结束、回复后 7 天、固定截止时间（无）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`49e2bf155a9fc414e68fd48fdb70c0c22c5b5ea1252296cea8b9305afa35f9b6`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `d9ed64435b004439a34acb2121f5f4e1f410e6b5b11e76361f21206e0a8f6cde`；审查回复 `f894a287e2bb3b827b6a4fe6a001d307afe145f4114f06b27efaf63818e00f83`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 a3add0ff9c51`。任何其他回复都视为不批准。
