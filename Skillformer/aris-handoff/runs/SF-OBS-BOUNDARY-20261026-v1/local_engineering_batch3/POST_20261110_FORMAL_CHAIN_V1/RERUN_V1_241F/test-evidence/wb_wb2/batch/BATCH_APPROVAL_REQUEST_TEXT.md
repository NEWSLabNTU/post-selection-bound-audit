# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）

批次规格 SHA：`5c52ac9b4add4c4e33cfdfffa34dfd6dce1cd6032bcd6911e87b6260184cb8ee`。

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
- launch: `05325f53e6ab84ccba92087ec8f6258be47954bbb97437d2055d3e5a79005b6b`
- readback1: `234ec4ebf5b133e43dc873d463bbdeccaffaf022763f38ca4534cf1d480de8c5`
- readback2: `677de2960a9c3098fab4f2e821265a82993c8b8870e680b9cce81875b11df53b`
- readback3: `7aeb44caa52a9b35ed065c8da6ef6afeddd79289acfc9056af71a1efb9ab9a3d`
- upload: `a8f35578b8fa91944764609f06d1595871358fe52b547cb4904299ad9e245d52`

W_seconds：14400（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：2026-11-12T08:39:36+00:00；窗口确认：`241cc64aded6e8f9c86b3255c5bb6eae592857b9fb7cae7f18ab009472773ab7`；批次有效期：窗口结束、回复后 7 天、固定截止时间（无）三者中最早者；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。

已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`0a8ef02863f7e274820ac70471d75a1aba19f8f491d63d2d7749d695d96047ab`；后续各项的计划在批准时尚不存在，届时由这些代码按规格生成，各边界独立重建核对。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

审查：请求记录 `442fd6b3fa258022cb66718f31fcff38c95275b680854863e9cfafab653b138d`；审查回复 `a11941f64992af097c0d9eb97363ed678917da065fa3b9691d3561ae52883edb`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 b493e3a03cb7`。任何其他回复都视为不批准。
