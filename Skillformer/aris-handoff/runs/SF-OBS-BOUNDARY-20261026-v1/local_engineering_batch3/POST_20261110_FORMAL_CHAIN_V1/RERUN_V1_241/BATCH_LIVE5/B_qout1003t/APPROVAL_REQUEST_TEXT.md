# 重跑批准请求：qout1003（第 1 次预留）

请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：

- launch: `118087852abe48296cf297f9bac9b7fa9caf8a8c161161472bfcde5fcf283286`
- readback1: `9e96ce712970a22ad55ff55d9a0ef1ee9bd86786bbee9df5e78058c884b55017`
- readback2: `eac9a67b544a6de7f2b24bc077b3955f71f4781291e8b9dad7460af302cf9999`
- readback3: `6a8c4a59e05e279f594afa5c3a0a32521e225fedeecb69abaf2c32e66a1ee642`

manifest SHA：`00b243ef18117af9af480739cf5df32bded5f73b95aceff1f7331a7551deea56`。窗口：GPU 等待余量 4.0 h，16 h 上限，动作上限 72660 s。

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

审查：请求记录 `34c7eebd2ce18db91d1b8f899567b70562e0f538233426e8bbd49cf0b19e46a9`；审查回复 `aaf8998a873ed21bcd6bc5d4e3e77ae081c758897914975c9be0b6fe9693128c`（VERDICT: PASS）。

批准方式：仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`批准 2ef0dc0ab1d4`。任何其他回复都视为不批准。
