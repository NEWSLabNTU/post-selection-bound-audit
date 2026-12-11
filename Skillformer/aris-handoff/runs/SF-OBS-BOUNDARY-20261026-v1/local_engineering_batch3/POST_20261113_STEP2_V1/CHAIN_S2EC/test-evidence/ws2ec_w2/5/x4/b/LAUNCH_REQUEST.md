# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_87bc1c29_b204
- action: task-launch
- plan SHA-256: 03845877b8a548a5e4879b42c539afdb42a9aba54c21e2dbbcb7acfb580e377a
- limits: {"action_seconds": 417660, "gate_overhead_seconds": 60, "output_bytes": 5563908096, "return_bytes": 62914560}
- runs: q2b_o_eo_3e4_1003, q2b_r_eo_3e4_1003, q2b_o_f_3e4_1001_lr, q2b_r_f_3e4_1001_lr, q2b_o_eo_3e5_1001_lo, q2b_r_eo_3e5_1001_lo, q2b_o_f_3e5_1001_lo, q2b_r_f_3e5_1001_lo, q2b_j_em_3e4_1001, q2b_j_eo_3e4_1001, q2b_j_f_3e4_1001
- segment Q2b; max_parallel 1; prepare manifest d7737c99158ba4f29c1bfad29cd6aa39f8a1d5491f8058dc1a372a3f61704d11

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 11 runs under the task root, at most 5563908096 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
