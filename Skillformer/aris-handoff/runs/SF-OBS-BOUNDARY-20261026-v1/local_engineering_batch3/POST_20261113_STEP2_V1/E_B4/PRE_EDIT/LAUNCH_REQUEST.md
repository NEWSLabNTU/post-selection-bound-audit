# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b4
- action: task-launch
- plan SHA-256: 79a81be227050abeb2a227872315b77225e575f8b417c83940614b99050c71dd
- limits: {"action_seconds": 58920, "gate_overhead_seconds": 60, "output_bytes": 1039073280, "return_bytes": 62914560}
- runs: edqa_pa, edqa_pb
- segment Edet_Qa; max_parallel 2; prepare manifest c5e2642fb6eb502e2a6a4daec9d45cd4a57a224e7b146805fd78dda44a6641bc

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 2 runs under the task root, at most 1039073280 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
