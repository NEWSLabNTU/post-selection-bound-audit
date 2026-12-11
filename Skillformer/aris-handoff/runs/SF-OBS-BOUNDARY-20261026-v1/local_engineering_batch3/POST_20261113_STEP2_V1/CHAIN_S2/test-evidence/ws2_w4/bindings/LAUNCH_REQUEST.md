# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b1
- action: task-launch
- plan SHA-256: 193596a7d3d50bbbce7281983644753f8dfcc593428f1e75cb605056bd2cdd61
- limits: {"action_seconds": 104760, "gate_overhead_seconds": 60, "output_bytes": 3050110976, "return_bytes": 62914560}
- runs: ucal_raw_1001, ucal_raw_1002, ucal_raw_1003, ucal_out_1001, ucal_out_1002, ucal_out_1003
- calibration is serial (max_parallel 1); prepare manifest 5c17fe58cd07660328bb39ab5778ce327d3ca1a7e5f8b271cfbc4d5118032f88

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 6 runs under the task root, at most 3050110976 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
