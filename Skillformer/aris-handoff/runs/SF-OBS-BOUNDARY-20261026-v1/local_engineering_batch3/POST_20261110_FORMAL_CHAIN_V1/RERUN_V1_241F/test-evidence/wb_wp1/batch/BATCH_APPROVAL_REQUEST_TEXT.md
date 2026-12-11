# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`112a91d09f94ef055c185cf6ba786276f86b998a1c118a770c37160523f69399`。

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
- launch: `1c4e5e039ac0eb30572efd2876343dc4f66cfffb31f5fd3f4bc7c37439741f05`
- readback1: `f256fd71d21977603ba8e953f058fedf27526576da41a52fd0a4509a72cf7e50`
- readback2: `456557a6ffb38fd66f3559c550bd511ada6b41156471e017e964f1edf2c7f1a4`
- readback3: `48ae1b47739acd1f194f538c3d21fadcea70d9a1f035ffc8831f5f69cf9b2fdf`
- upload: `8930ea83976e9efa73c5306091050937abfb3abdd068e3abc658cb5b3466aa04`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-12T22:33:18+00:00；窗口确认：`6a8b01a684dcff0123af9da9ddb9fb86e8c1ebfe804c889d6e1c341daadda80c`；批次有效期：窗口结束、回复后 7 天、固定截止时间（无）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`af704a330fdaa202478804532fca3525e7e317eacce7cb436014bcb9e7b71293`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `451c88f7d1bb803ab0b278fa5ad95ac9ffd00a3ef8e18d4d5d137b51918c996a`；审查回复 `9473fe502de62ab21153c8e627c8bbce0960002224cd24b3dcb7ba7c52264518`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 492e66a446ef`。任何其他回复都视为不批准。
