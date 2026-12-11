# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b1
- action: task-launch
- plan SHA-256: c234313d5a342e932dee92fbe94de82869c97df5de4d49a3c141f7e4830e0e82
- limits: {"action_seconds": 126360, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: ucal_raw_1001, ucal_raw_1002, ucal_raw_1003, ucal_out_1001, ucal_out_1002, ucal_out_1003
- calibration is serial (max_parallel 1); prepare manifest 37cedaeb3d60fa6c8b76382be0243ffe4fb45400bc5f40f216aee1f7ac703ba8

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（CODEX_REVIEW_ATTEMPT17，PASS）
REVIEW_RESPONSE_SHA256: cec8ef705448fb47cc147b0ff3f083b3ede1407e2e1ef3d136ec042ec1da8472
REVIEW_REQUEST_SHA256: 96490df6b442c3222df100000cc10ab2c3328137b1ae868ba5fbec0a97083a66
PLAN_SHA256: c234313d5a342e932dee92fbe94de82869c97df5de4d49a3c141f7e4830e0e82

- 动作：发射 U 前校准批次 1（修订 v6.1）：6 条（raw_waypoint 与 output_only_frozen_D × 种子 1001/1002/1003），每条 38,400 次更新，串行（同时最多 1 条）
- 每条运行上限 18,000 秒（5 小时）；批次窗口 126,360 秒（35 小时 6 分钟）= 6 × (18,000 + 660) + 14,400
- 服务器存储上限 3,050,110,976 字节（2.84 GiB），全部在 /home/thsxw/skillformer_obs_boundary_v1/a4_s2u_ce286e9e_b1 下，不删除任何东西
- GPU0（按 UUID）每条上限 8,192 MiB；服务器端按空闲显存逐条准入；不向任何他人进程发信号
- 运行授权固定到期：2026-11-17T07:18:14Z（台北时间 2026-11-17 15:18:14）；最晚须在台北时间 2026-11-16 04:00 前开始，否则执行器拒绝
- 这只是校准批次：不选定 U，不批准批次 E，不接触确证/测试数据


批准方式：只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：
批准 b1f61ba06d1f
