# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_87bc1c29_b203
- action: task-launch
- plan SHA-256: c9c2f8fe7531e5219095dd367e5843989d7e6a9328df0fd23806b4e16169f8ea
- limits: {"action_seconds": 381000, "gate_overhead_seconds": 60, "output_bytes": 5061148672, "return_bytes": 62914560}
- runs: q2b_o_em_3e4_1001, q2b_r_em_3e4_1001, q2b_o_em_3e4_1002, q2b_r_em_3e4_1002, q2b_o_em_3e4_1003, q2b_r_em_3e4_1003, q2b_o_eo_3e4_1001, q2b_r_eo_3e4_1001, q2b_o_eo_3e4_1002, q2b_r_eo_3e4_1002
- segment Q2b; max_parallel 1; prepare manifest 29ee6aa3d73b305db41561fdf14777dcdbcda1db23511b108ad14a394a9159a4

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 10 runs under the task root, at most 5061148672 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
