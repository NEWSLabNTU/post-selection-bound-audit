# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b6
- action: task-launch
- plan SHA-256: 6ac1844e9a130d866df81b2d5d3736e0437a9fad17224c0d0029cac22448f999
- limits: {"action_seconds": 538080, "gate_overhead_seconds": 60, "output_bytes": 4055629824, "return_bytes": 62914560}
- runs: q2a_o_em_1e3_1001, q2a_r_em_1e3_1001, q2a_o_em_1e3_1002, q2a_r_em_1e3_1002, q2a_o_em_1e3_1003, q2a_r_em_1e3_1003, q2a_o_eo_1e3_1001, q2a_r_eo_1e3_1001
- segment Q2a; max_parallel 1; prepare manifest 6f675211e121954adbb017c1aabab1d91705d48b1ec3a0ee0e4129233c6c9305

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 8 runs under the task root, at most 4055629824 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
