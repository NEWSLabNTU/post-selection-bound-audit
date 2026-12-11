# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`a7e407c69d078575f0d3f92aafb201fcf41e16f233e3fb5c45db6b73f6cad696`。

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
- launch: `d94f86a5e250b33455b6232de2b3c6a033e7797b0ba59f13fe3ec34a42d3bd7b`
- readback1: `5cd34f3d0cdab3dd545fd20e6a1176e09f15cb3e113098a8ed3481df5772c43a`
- readback2: `5f7cde720c8580ddce9c94c2317435c6c5a8168689ab72d23f151e40ffe62789`
- readback3: `9ef104b6aa56d0936548e4f5c22c7192317474948fdd34d518e14844af9a23a3`
- upload: `fbccfb04860befb9a50605c7b11f6144400b6d4b82efccd95679156564e605c7`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-12T09:31:32+00:00；窗口确认：`ea896ba07c9e3169c88f52c4f0ce3ac7b3bff276cc0f59b3ee0dda2aa85fbc92`；批次有效期：窗口结束、回复后 7 天、固定截止时间（2026-11-11T03:56:32+00:00）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`ec4cf0227d37afcef02d64893b3f8b1f6da64c5742a3669c967d0f001afd3881`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `f670f4ff4c5e22b52c4e8bbdbb335271babc8ecc0618c4e798579ffaddf2ee2c`；审查回复 `9fe5959369dd67af994b5deddf43e82c3bc103a1be6312058e53ef10e96cb959`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 7d3dd1263ac2`。任何其他回复都视为不批准。
