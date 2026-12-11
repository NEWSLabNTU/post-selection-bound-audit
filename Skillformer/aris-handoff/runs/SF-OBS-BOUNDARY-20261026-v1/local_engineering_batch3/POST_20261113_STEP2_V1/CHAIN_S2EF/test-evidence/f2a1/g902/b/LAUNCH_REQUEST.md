# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b902
- action: task-launch
- plan SHA-256: 636548daa74cfce7aa68a3064e58846ba9d3949c98bb710d473ff247336d54d6
- limits: {"action_seconds": 234360, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: q1_o_f_1e3_1001, q1_r_f_1e3_1001, q1_o_f_1e3_1002, q1_r_f_1e3_1002, q1_o_f_1e3_1003, q1_r_f_1e3_1003
- segment Q1; max_parallel 1; prepare manifest f146851cfe05acd313350fe8e38a476e60f0889288711a0d4134242cd0b17704

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
