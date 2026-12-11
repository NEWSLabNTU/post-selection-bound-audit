# 重跑批准请求：qout1003（第 1 次预留）

请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：

- launch: `4f8173c44c98ec605fe3e1e4524a87925865ec1ce4388c9367243037c4260791`
- readback1: `c25c5f143ce2142e9d437967865a14adaaae9d1cd0e85ae05d6d4d593a319a81`
- readback2: `dadd9eedfadc45004c5de8c470dbca689d6f8bbf1709c47486b50e29033a3ee3`
- readback3: `f061851d430938a74dd91b807ee1c44e8075e12cb6601d23264daa40979515f0`

manifest SHA：`91ac32cf818aa9adf40a86d622785a870885e30fe33b74592da68a98faf28a30`。窗口：GPU 等待余量 4.0 h，16 h 上限，动作上限 72660 s。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；写入范围：新 bundle 根目录（仅首次上传）和任务根目录 `/home/thsxw/skillformer_obs_boundary_v1/a4_dr_qout1003`。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

安静期问题（窗口确认单独回复）：另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？

本次请求的范围（2026-11-13，用户要求尽快启动 qout1003）：amended_state 在 qout1002 readback 后给出 NEXT_ATTEMPT(qout1003, 1)，成员 B_qout1003 已在 BATCH_LIVE5 下登记。它的启动探测（批次槽位 BATCH_CALLS/a4_dr_qout1003/a1_probe，q10l_p）显示另一主线 CL131 的父进程 sh（未归属），执行器 P1 规则拒绝；槽位不释放、不重试，按 RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7，该启动不在批次下运行。本批准用于这个 run 的 launch 和 readback r1–r3，计划与批次成员 B_qout1003 中的计划逐字节相同（SHA 不变）；批次的时钟槽位未调用，批次下不再对 该项做任何调用。启动使用新的单次探测、VPN 记录和时钟，探测必须不含未识别的同账号进程。

审查：请求记录 `bfc8ea5792a2b83b7a25c8cdb259a46985bd0d078feaf95c26f3f631bfec9f4d`；审查回复 `34c05c057b94bd9ed71a16fc27daa08c1bdef5d9496b76a9701310f8ca2e2346`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 d0aca1a62c4e`。任何其他回复都视为不批准。
