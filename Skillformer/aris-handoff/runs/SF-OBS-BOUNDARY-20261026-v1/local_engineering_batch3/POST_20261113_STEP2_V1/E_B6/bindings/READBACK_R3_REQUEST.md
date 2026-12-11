# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b6_r3
- action: task-readback
- plan SHA-256: 1f24c76baa7851972d3efc75370794c4f316c6496ccf27ca408b1fe7d28143a7
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 67108864}

Scopes (word for word):
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- retain only pid, comm, ppid and starttime for unknown processes
- read, for each run of the batch, only training/completion.json, the per-admission GPU observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other evidence files stay on the server as size and SHA pins

Approval summary (b6, stage-1 readback r3): read-only readback of batch b6 through chain s2ej (remote v18i reads watchdog.json; supervisor v17i publishes it with the 120 s receipt budget). Run only after the batch should have ended; r3 only if the earlier readbacks did not settle the batch.
Chain: s2ej (package 2j, amendment v6.4: design PASS CODEX_REVIEW_ATTEMPT64, code PASS CODEX_REVIEW_ATTEMPT65, frozen P2J_FROZEN_SHAS_20261119.txt on the user's "Approve freeze"). Its only functional change from s2ei is the v6.4 cap rule and the prepare v2d config schema (key v64); supervisor v17i and remote v18i are byte copies, so the bundle equals b5's. b1-b5 have ended; an unexpected process tree carrying our marker stops the action and is reported.
Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of 2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
