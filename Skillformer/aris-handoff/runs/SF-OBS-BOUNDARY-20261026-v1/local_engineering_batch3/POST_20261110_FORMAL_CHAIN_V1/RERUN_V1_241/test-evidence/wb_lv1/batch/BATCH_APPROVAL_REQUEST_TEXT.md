# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`93c0598b98b2a82ec007f2d70e3589e0d87642a36eba7d978d725477b2ccd079`。

按顺序的各项（[条件] 表示只在该条件成立后才可能轮到；每项只在 amended_state 于实时账本上恰好给出该项时启动；规格外的任何动作仍须单独批准）：
- 1. qraw1002 k=1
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
- launch: `855e122b952bb58fc4f7052ba1f6a23b7b93257a42c29031f77b5cc2a63f33e6`
- readback1: `79613599888fa7b9f2cac4ff0a9af02bccec096a60047dbdf44bebc5a679fec0`
- readback2: `1bd57fe798db698ddb359f713ebbb263dbfce2e4bf7406fc32850178435b34f7`
- readback3: `3b87c7b8c892caba85a88045f5f2b2deb4fe2df5fc66eab655fbed2432990c74`
- upload: `4029eae9492420391b9b439348a795da12bdda56cf76a1384b4ff72235189bd8`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-13T15:42:50+00:00；窗口确认：`af529af4560504a88e39378a9710f1823e0ee30d6167cd7176968c1c355c28c3`；批次有效期：窗口结束、回复后 7 天、固定截止时间（无）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`c694d761d275440a0ee9cfeee2daaa3fee3e894132e0806a8d2b8871607f873c`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `9c7a8c4aec842e894fee87d572a14555d0c34fd909b1090fe59fb2feef2b1542`；审查回复 `3b68f7753d174c033fd8e3557c00640b092d3fd823ff5d4cebc4163f80f933e5`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 fc204d91eef9`。任何其他回复都视为不批准。
