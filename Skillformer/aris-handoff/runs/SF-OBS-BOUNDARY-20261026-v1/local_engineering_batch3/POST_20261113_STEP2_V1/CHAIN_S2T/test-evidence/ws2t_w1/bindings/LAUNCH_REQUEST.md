# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b2
- action: task-launch
- plan SHA-256: 04f358c682b1709f72c868100ac5742469fc68d935eb255de0ff2dfd630b9cf1
- limits: {"action_seconds": 124380, "gate_overhead_seconds": 60, "output_bytes": 1541832704, "return_bytes": 62914560}
- runs: ucal_out_1001, ucal_out_1002, ucal_out_1003
- calibration is serial (max_parallel 1); prepare manifest 3eb333f76d0299bcbf3ea62d5091a1cdff49d5fae79989d6c30cf4c0d7305e6f

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 3 runs under the task root, at most 1541832704 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
