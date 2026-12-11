# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b3
- action: task-launch
- plan SHA-256: 14c471f133e11e4aba12487ab66a4a0690e8697efc52beac773c1944dd51f41c
- limits: {"action_seconds": 234360, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: q1c_o_f_1e4_1001, q1c_r_f_1e4_1001, q1c_o_f_1e4_1002, q1c_r_f_1e4_1002, q1c_o_f_1e4_1003, q1c_r_f_1e4_1003
- segment Q1c; max_parallel 1; prepare manifest 668ac697891aa88897afd459242ca27597a18a11180a1901830ebb22acfca588

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
