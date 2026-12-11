# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b2_r1
- action: task-readback
- plan SHA-256: 5d7061ae0ec205033be82e816649e74a638010c647fdd58b4c98c2970e03f086
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 67108864}

Scopes (word for word):
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- retain only pid, comm, ppid and starttime for unknown processes
- read, for each run of the batch, only training/completion.json, the per-admission GPU observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other evidence files stay on the server as size and SHA pins

Executor disclosure (package 2g, added 2026-11-17 after CODEX_REVIEW_ATTEMPT48 B1):
- This readback is run by the reviewed executor CHAIN_S2EF/execute_delegated_action_v16g.py (SHA-256 66384170bf854d8d96b659237e5bc68b9f23d56ccbbb0a28409d03b972672370; design PASS CODEX_REVIEW_ATTEMPT46, code PASS CODEX_REVIEW_ATTEMPT47, frozen P2G_FROZEN_SHAS_20261117.txt on the user's approval "Approve freeze").
- Its only functional change from v16f: the probe's own sshd is identified as the parent of the exact probe chain head; other same-account sessions are recorded and disclosed, not refused (user decision 2026-11-13). Every other check is unchanged.
- This unchanged r1 plan still pins the predecessor executor v16f in its chain manifest; the new review binding record and the action's method record identify v16g.
- The earlier r1 approval (USER_APPROVAL_READBACK1.json, bound to CODEX_REVIEW_ATTEMPT45 and the v16f attempt that stopped at the probe check before any server action) is not reused; it and its console are kept. A new delegated approval follows the new review.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.
