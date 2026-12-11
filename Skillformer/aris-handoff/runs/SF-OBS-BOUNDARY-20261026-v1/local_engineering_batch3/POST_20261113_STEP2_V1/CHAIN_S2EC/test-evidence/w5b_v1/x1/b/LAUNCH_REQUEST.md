# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_87bc1c29_b301
- action: task-launch
- plan SHA-256: 2b315de27769778d28bba53b68507a6798b543c0345e666fe5e4353bfffa6f4c
- limits: {"action_seconds": 784260, "gate_overhead_seconds": 60, "output_bytes": 10591502336, "return_bytes": 62914560}
- runs: q2b_o_em_3e4_1001, q2b_r_em_3e4_1001, q2b_o_em_3e4_1002, q2b_r_em_3e4_1002, q2b_o_em_3e4_1003, q2b_r_em_3e4_1003, q2b_o_eo_3e4_1001, q2b_r_eo_3e4_1001, q2b_o_eo_3e4_1002, q2b_r_eo_3e4_1002, q2b_o_eo_3e4_1003, q2b_r_eo_3e4_1003, q2b_o_f_3e4_1001_lr, q2b_r_f_3e4_1001_lr, q2b_o_eo_3e5_1001_lo, q2b_r_eo_3e5_1001_lo, q2b_o_f_3e5_1001_lo, q2b_r_f_3e5_1001_lo, q2b_j_em_3e4_1001, q2b_j_eo_3e4_1001, q2b_j_f_3e4_1001
- segment Q2b; max_parallel 1; prepare manifest 5bee4b1eb559aafd6e86e6c7446c06048610cf5ecc01a4590c4cf55893d3c840

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 21 runs under the task root, at most 10591502336 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
