# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b2
- action: task-launch
- plan SHA-256: 34cf3d8ee10d003db5a345606d1d0a73ba59d0b873cad0564542621ce720e588
- limits: {"action_seconds": 234360, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: q1_o_f_1e3_1001, q1_r_f_1e3_1001, q1_o_f_1e3_1002, q1_r_f_1e3_1002, q1_o_f_1e3_1003, q1_r_f_1e3_1003
- segment Q1; max_parallel 1; prepare manifest 34ec8cbf4071bb960154ae3d382e451b74935aef051246c8575420dae20c020e

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
