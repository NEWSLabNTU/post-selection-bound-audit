# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b954
- action: task-launch
- plan SHA-256: c6367d912e791786b2ec1263f366eb6bcb5748dacf150b4c8a97b55d34e54e93
- limits: {"action_seconds": 223560, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: q1c_o_f_1e4_1001, q1c_r_f_1e4_1001, q1c_o_f_1e4_1002, q1c_r_f_1e4_1002, q1c_o_f_1e4_1003, q1c_r_f_1e4_1003
- segment Q1c; max_parallel 1; prepare manifest 58fa780b2307f393566a3b3452c4afcab564c215137fc9acbc0214d33eacfd1c

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
