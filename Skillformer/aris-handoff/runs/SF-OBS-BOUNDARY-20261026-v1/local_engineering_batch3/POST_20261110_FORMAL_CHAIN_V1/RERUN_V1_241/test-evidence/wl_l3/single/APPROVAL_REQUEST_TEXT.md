# 重跑批准请求：qout1003（第 1 次预留）

请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：

- launch: `5061c2cf5697b53077e5bc1b4a02f22384930013edf7b09c6f9c1e5cf56ce4cb`
- readback1: `b8cc391be2e0f91ef50306c52abe2d9005e09acf5984633cbafe6f841a5a214b`
- readback2: `dbe619b3dee77abf53de3199ffde94abe5f3e2e63a6c79f7424c837287541c38`
- readback3: `207a0fd50833dd7d043df334e50a9e0816452d8ace7dbe091d9ac84763454215`

manifest SHA：`b8e48facca39c08ed5912b0e66e3b704f1fb8bce0d1157d4fa427e6ab0d51eee`。窗口：GPU 等待余量 4.0 h，16 h 上限，动作上限 72660 s。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；写入范围：新 bundle 根目录（仅首次上传）和任务根目录 `/home/thsxw/skillformer_obs_boundary_v1/a4_dr_qout1003`。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

安静期问题（窗口确认单独回复）：另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？

本次请求的范围（2026-11-13，用户要求尽快启动 qout1003）：amended_state 在 qout1002 readback 后给出 NEXT_ATTEMPT(qout1003, 1)，成员 B_qout1003 已在 BATCH_LIVE5 下登记。它的启动探测（批次槽位 BATCH_CALLS/a4_dr_qout1003/a1_probe，q10l_p）显示另一主线 CL131 的父进程 sh（未归属），执行器 P1 规则拒绝；槽位不释放、不重试，按 RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7，该启动不在批次下运行。本批准用于这个 run 的 launch 和 readback r1–r3，绑定由生成成员的同一代码和同一规格参数（prepare_rerun_v1 batch-item）直接生成在本文件夹，因此计划内的所有钉住路径（manifest、任务文件、各 readback 的 target_plan）都指向本文件夹；本文件夹不生成成员记录（BATCH_SPEC_REF.json 仅因 batch-item 写入而存在）。批次的时钟槽位未调用，批次下不再对该项做任何调用。启动使用新的单次探测、VPN 记录和时钟，探测必须不含未识别的同账号进程。

审查：请求记录 `fd9d3c6050245b6d39828830cca0c6e269d94688c942b276644fad85e999b76d`；审查回复 `f5d2e9597247b29dc8ee471c2ed752ca001157e4255159733d6b8a2075c03e1c`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 7d04ff811f2d`。任何其他回复都视为不批准。
