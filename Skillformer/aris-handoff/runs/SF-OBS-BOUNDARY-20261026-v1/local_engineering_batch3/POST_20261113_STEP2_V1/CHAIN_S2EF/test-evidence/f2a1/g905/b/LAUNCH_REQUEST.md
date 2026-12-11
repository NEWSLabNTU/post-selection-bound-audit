# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b905
- action: task-launch
- plan SHA-256: c0ccc038f5d61f8e07d30d3a5b64a6f2c11783f6f0549add7ef0ff2e32dc94e1
- limits: {"action_seconds": 223560, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: q1_o_f_1e3_1001, q1_r_f_1e3_1001, q1_o_f_1e3_1002, q1_r_f_1e3_1002, q1_o_f_1e3_1003, q1_r_f_1e3_1003
- segment Q1; max_parallel 1; prepare manifest b76b39b4f1ffc78b12c10a89d6df0daf1b42f3b9d63678704a506200dd177b9d

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
