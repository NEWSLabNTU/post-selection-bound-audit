# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b951
- action: task-launch
- plan SHA-256: 64cf06f181f37871e96fdc148a422e70ebea1d1b3714f9bcf01079bea161cd44
- limits: {"action_seconds": 223560, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: q1c_o_f_1e4_1001, q1c_r_f_1e4_1001, q1c_o_f_1e4_1002, q1c_r_f_1e4_1002, q1c_o_f_1e4_1003, q1c_r_f_1e4_1003
- segment Q1c; max_parallel 1; prepare manifest 909622c95bbf9a0564473b0c7d6d56c6567f82a9aa70ed20de73c57e12d0ee4f

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
