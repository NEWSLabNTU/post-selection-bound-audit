# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_f4b515e6_b1_r2
- action: task-readback
- plan SHA-256: d9535cf524cf0b0424a54596076d9b73619c3964d14605cf44f883d1fc32c9ba
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 67108864}

Scopes (word for word):
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- retain only pid, comm, ppid and starttime for unknown processes
- read, for each run of the batch, only training/completion.json, the per-admission GPU observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other evidence files stay on the server as size and SHA pins

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
