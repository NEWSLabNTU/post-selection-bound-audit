# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`df57cd042e941d9d35600f75e3fc780182c7d32da950a7c96e5be1469796a6ef`。

按顺序的各项（[条件] 表示只在该条件成立后才可能轮到；每项只在 amended_state 于实时账本上恰好给出该项时启动；规格外的任何动作仍须单独批准）：
- 1. lraw1002 k=1
- 2. lraw1003 k=1
- 3. qraw1001 k=1 [L out]

不在批次内的 run 及原因：
- lout1001: pass
- lout1002: pass
- lout1003: pass
- lraw1001: pass
- qout1001: pass
- qout1002: pass
- qout1003: pass
- qraw1002: pass
- qraw1003: pass

第 1 项的计划：
- launch: `e8774c36e53151c2d63283611b0f1fcd66c8d3d5294f657e71cb5c4a490735bf`
- readback1: `1dd86f33c99e428de50dd4ab3ef901c34c6e8fd5bc05dff85973183d4b49b3b0`
- readback2: `39e451f008705769ce6db88ff9a280e895d8c6349de1069b29f08b0682987095`
- readback3: `7b7b27b910fb67e05f275cdbf8a34439c7dfaf59c52c668b053f3770d9d42eaf`
- upload: `fbccfb04860befb9a50605c7b11f6144400b6d4b82efccd95679156564e605c7`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-12T09:07:45+00:00；窗口确认：`e493fa209e76105d94f23b1df4713f80cb11d10feb6ebc2eab61924b63f79daf`；批次有效期：窗口结束、回复后 7 天、固定截止时间（2026-11-11T03:32:45+00:00）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`6b12195461517ae175966769968aa3e8d67d45c615b91cc55ca22e43886b311e`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `d124bb9e5f6604d9d3d0ead2dc3b9ac3d363dc3f9a1c8e140118594a61da51f5`；审查回复 `c4569b1d5863dd54705c0dd49f0ef879adb7c91a5dd2fbc68e96804b59f9c3e4`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 e43aa6367189`。任何其他回复都视为不批准。
