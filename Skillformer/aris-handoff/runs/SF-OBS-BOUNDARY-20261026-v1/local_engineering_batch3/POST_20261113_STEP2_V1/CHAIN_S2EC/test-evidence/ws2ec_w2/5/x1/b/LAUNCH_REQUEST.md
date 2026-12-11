# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_87bc1c29_b201
- action: task-launch
- plan SHA-256: 3455b03ff9d462b07809484b30bb2dde6187824f82ffbb70a6724e1f3d69a7b8
- limits: {"action_seconds": 784260, "gate_overhead_seconds": 60, "output_bytes": 10591502336, "return_bytes": 62914560}
- runs: q2b_o_em_3e4_1001, q2b_r_em_3e4_1001, q2b_o_em_3e4_1002, q2b_r_em_3e4_1002, q2b_o_em_3e4_1003, q2b_r_em_3e4_1003, q2b_o_eo_3e4_1001, q2b_r_eo_3e4_1001, q2b_o_eo_3e4_1002, q2b_r_eo_3e4_1002, q2b_o_eo_3e4_1003, q2b_r_eo_3e4_1003, q2b_o_f_3e4_1001_lr, q2b_r_f_3e4_1001_lr, q2b_o_eo_3e5_1001_lo, q2b_r_eo_3e5_1001_lo, q2b_o_f_3e5_1001_lo, q2b_r_f_3e5_1001_lo, q2b_j_em_3e4_1001, q2b_j_eo_3e4_1001, q2b_j_f_3e4_1001
- segment Q2b; max_parallel 1; prepare manifest 6ff225ea040a3389de3dc7a06c5bcd62eba0a3cd1d0479779cc59ed44447b55f

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 21 runs under the task root, at most 10591502336 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
