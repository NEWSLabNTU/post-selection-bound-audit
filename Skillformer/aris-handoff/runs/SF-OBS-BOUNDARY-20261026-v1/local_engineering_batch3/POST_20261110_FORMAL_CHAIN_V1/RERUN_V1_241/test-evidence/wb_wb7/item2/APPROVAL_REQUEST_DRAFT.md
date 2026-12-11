# 重跑批准请求：lraw1003（第 1 次预留）

请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：

- launch: `32f339bf8207071080808ad20300306ac924b5acda196d2307470d37c00143b8`
- readback1: `36dd40fbe2de38901d9447b517b306a44bf490ea3dfb9caa5efe1753a3aa21c9`
- readback2: `d973b697f551d6403127eb3723194ec7d9e07834aa38a08b9affe3b313536c4e`
- readback3: `4d0eeca1d3470991bdadb2d2775145025847736942c56fc3a0ae532793545ff7`

manifest SHA：`760f5402863d24135f7831796e8b569289619527ad7b9f6110d86396bdbd5ffa`。窗口：GPU 等待余量 4.0 h，16 h 上限，动作上限 72660 s。

每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；写入范围：新 bundle 根目录（仅首次上传）和任务根目录 `/home/thsxw/skillformer_obs_boundary_v1/a4_dr_lraw1003`。

范围（逐字）：
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- read, for the one rerun run, training/completion.json, training/gradient_norm_rescaled.jsonl, training/prefix/prefix_curve.json, training/prefix/failure_record.json, a provenance summary computed from training/provenance.json (record-ID lists replaced by count and SHA-256), training/diagnostics/steps.jsonl, diagnostics.jsonl and TRUNCATED.json, the GPU observations and child logs, within the approved caps; checkpoints and snapshots stay on the server
- read-only monitor: one SSH call running cat on exactly <task root>/state.json and <task root>/batch/batch_state.json, 60 s timeout, at most 1 MiB of output, no writes, no signals, at most one call every 30 minutes from launch until the last readback of this rerun
- server storage for the one rerun run under its task root, at most 536313856 bytes in total, the sum of every writer's own allowance: the training output budget (46137344 bytes), the prefix allowance (110100480 bytes), the diagnostic recorder cap (335544320 bytes at peak), and per admission (at most 5) two child logs of at most 1048576 bytes each, two GPU observations and the post-load wait log; plus the batch state and result files; nothing is deleted

安静期问题（窗口确认单独回复）：另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？