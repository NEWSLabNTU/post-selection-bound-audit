# 重跑批准请求：qout1001（第 1 次预留）

请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：

- launch: `c18d3530876f418f0cb67e78f3d27f986026627e5c04fa0a45dfed7f7c5e6039`
- readback1: `ae32f3b637be494b09d806f8d78e2441a170d07fb18ebf91b9f7cd9ca48098b6`
- readback2: `f13065376e696f7503e53dfd2cd75083004d06d20d6d8dc93390cac6cddf1eac`
- readback3: `68ddb1cb08762787b110b2cc920e5a0de30c4510830c27fbb625d69094167a7b`

manifest SHA：`b2b3065cbb3a5419240f83463b989684ec703bf5437400663d608061a5c14999`。窗口：GPU 等待余量 4.0 h，16 h 上限，动作上限 72660 s。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；写入范围：新 bundle 根目录（仅首次上传）和任务根目录 `/home/thsxw/skillformer_obs_boundary_v1/a4_dr_qout1001`。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

安静期问题（窗口确认单独回复）：另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？

本次请求的范围（2026-11-13，用户选择方案 A）：qout1001 k=1 已在 BATCH_LIVE5 下启动（a4_dr_qout1001，LAUNCHED），训练已结束。它的 readback r1 在批次封装下的时钟调用失败（round trip is too long），按 RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7，该动作不在批次下运行。本批准只用于这个 run 的 readback r1–r3，计划与批次成员 B_qout1001 中的计划逐字节相同（SHA 不变）。launch 已经执行；执行器的 init 认领规则不允许第二次 launch，本批准也不授权任何新的 launch。readback 之后，qout1002、qout1003 仍按 BATCH_LIVE5 的批准进行。

审查：请求记录 `94cb41d6723589ee100de12158b8b03e451974c5ea5b3b6ff2d32b69a6962468`；审查回复 `04eca00f36b17843c77449f54dc10e999507540a57afd1a65569d9858bcd01b7`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 9e52e1eadd2a`。任何其他回复都视为不批准。
