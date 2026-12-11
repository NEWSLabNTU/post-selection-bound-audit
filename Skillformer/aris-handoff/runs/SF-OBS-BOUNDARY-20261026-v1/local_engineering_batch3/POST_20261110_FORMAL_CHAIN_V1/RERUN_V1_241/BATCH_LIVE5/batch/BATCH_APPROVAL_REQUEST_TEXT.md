# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`52730784866301654ae1b11ba4aa48c9d6aa6f3ae8d42332fddfb6152e39dd07`。

按顺序的各项（[条件] 表示只在该条件成立后才可能轮到；每项只在 amended_state 于实时账本上恰好给出该项时启动；规格外的任何动作仍须单独批准）：
- 1. qout1001 k=1
- 2. qout1002 k=1
- 3. qout1003 k=1

不在批次内的 run 及原因：
- lout1001: L out
- lout1002: L out
- lout1003: definite_fail
- lraw1001: L out
- lraw1002: L out
- lraw1003: definite_fail
- qraw1001: pass
- qraw1002: pass
- qraw1003: pass

第 1 项的计划：
- launch: `c18d3530876f418f0cb67e78f3d27f986026627e5c04fa0a45dfed7f7c5e6039`
- readback1: `ae32f3b637be494b09d806f8d78e2441a170d07fb18ebf91b9f7cd9ca48098b6`
- readback2: `f13065376e696f7503e53dfd2cd75083004d06d20d6d8dc93390cac6cddf1eac`
- readback3: `68ddb1cb08762787b110b2cc920e5a0de30c4510830c27fbb625d69094167a7b`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-14T07:40:00+00:00；窗口确认：`eeb2a4d5ba7f0d3c7eff5177445257fbcf76fa399ed9ea753d43f4c5e55edf7e`；批次有效期：窗口结束、回复后 7 天、固定截止时间（无）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`49e2bf155a9fc414e68fd48fdb70c0c22c5b5ea1252296cea8b9305afa35f9b6`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `89edab14f834e6a9f4dac2dc251fd6a560d37f55a731cd2602f08404ec2a1a46`；审查回复 `1e5863750a24d2838099bdf9ddd7203ad24f72df79593204fea17e44294ff777`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 cf30ed36074f`。任何其他回复都视为不批准。
