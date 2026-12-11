# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b4_r1
- action: task-readback
- plan SHA-256: e338882de56700a2ff94e19c66a35d6589c0dd7a3c114b630b4cb399ebbfc63d
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 67108864}

Scopes (word for word):
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- retain only pid, comm, ppid and starttime for unknown processes
- read, for each run of the batch, only training/completion.json, the per-admission GPU observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other evidence files stay on the server as size and SHA pins

Approval summary (b4, stage-1 readback r1): read-only readback of batch b4 through chain s2ei (remote v18i reads watchdog.json; supervisor v17i publishes it with the 120 s receipt budget). Run only after the batch should have ended; r1 only if the earlier readbacks did not settle the batch.
Chain: s2ei (package 2i, design PASS CODEX_REVIEW_ATTEMPT57, code PASS CODEX_REVIEW_ATTEMPT58, frozen P2I_FROZEN_SHAS_20261117.txt on the user's "Approve freeze"), the chain that ran b3. E-det is outside amendments v6.3 and v6.4, so the later chain s2ej (package 2j, v6.4) is not needed here. An s2ei action refuses while a process tree of an s2ef batch carries our marker on 241 (P2I_SELF_CHECK_V1_ADDENDUM.md); b1, b2 and b3 have ended, so none is expected; if one is found, stop and report.
Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of 2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT66，PASS）
REVIEW_RESPONSE_SHA256: f04592166b6209f716b209be4d082b5c9f51bf171860cd551cdd749b4e7b4385
REVIEW_REQUEST_SHA256: 2cd33cbe0d5854be09e7357c11952ef208b5e7060255279c949c99e52c330a10
PLAN_SHA256: e338882de56700a2ff94e19c66a35d6589c0dd7a3c114b630b4cb399ebbfc63d

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 edb24671b0fd
