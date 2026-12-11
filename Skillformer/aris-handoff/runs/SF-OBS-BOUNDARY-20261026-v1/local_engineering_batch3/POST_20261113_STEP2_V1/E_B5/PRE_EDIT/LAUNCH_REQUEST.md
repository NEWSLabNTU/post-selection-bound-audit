# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b5
- action: task-launch
- plan SHA-256: 38a8b267e3734be6ecf9bac0797d64cfce2d9e78c0b378a1ca771bba3dab3c0b
- limits: {"action_seconds": 36660, "gate_overhead_seconds": 60, "output_bytes": 536313856, "return_bytes": 62914560}
- runs: edqa_so
- segment Edet_Qa; max_parallel 1; prepare manifest 567344144a22a6d1daa874697de363a04013321ed23dd093d4b762652c3303fc

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 1 runs under the task root, at most 536313856 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
