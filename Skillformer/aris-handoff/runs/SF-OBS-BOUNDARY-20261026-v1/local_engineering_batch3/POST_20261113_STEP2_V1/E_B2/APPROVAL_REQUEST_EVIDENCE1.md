# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b2_e1
- action: task-evidence-readback
- plan SHA-256: 48f46e183f434e4360411c714b431c49870ad9e126c0430b02e7098432764f3b
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Executor disclosure (as for r1, CODEX_REVIEW_ATTEMPT48 B1):
- This evidence readback is run by the reviewed executor CHAIN_S2EF/execute_delegated_action_v16g.py (SHA-256 66384170bf854d8d96b659237e5bc68b9f23d56ccbbb0a28409d03b972672370; design PASS CODEX_REVIEW_ATTEMPT46, code PASS CODEX_REVIEW_ATTEMPT47, frozen P2G_FROZEN_SHAS_20261117.txt). Its only functional change from v16f is the probe's own-sshd identification; this plan's chain manifest pins v16f, and the review binding record and the method record identify v16g.

Stage-1 disclosure (package 2h):
- The stage-1 terminal this plan names (stage1_entry a4_s2e_b99548f5_b2_r1, terminal and launch SHAs) is a LOCAL RECOVERY CERTIFICATION: the frozen recover_watchdog_pending_v1 (SHA-256 29c5a5c1fd5775a82bafc25c3523cf31f5a682aca91b81eca53de3abc7bbfb6c; design PASS CODEX_REVIEW_ATTEMPT52, code PASS CODEX_REVIEW_ATTEMPT53, per-action PASS CODEX_REVIEW_ATTEMPT54, frozen P2H_FROZEN_SHAS_20261117.txt) certified COMPLETE from r1's original reply plus the SHA-verified pending watchdog proof, through the frozen acceptor. r1's original UNRESOLVED result is kept as readback_result_as_returned; records E_B2/RECOVERY_R1/ and E_B2/RECOVERY_R1_PRECHECK/POSTCHECK.json.
- Scope of this action: one evidence readback of the 24 pinned RETURNED_PATHS files of the six Q1 runs (about 357 MB raw; the calibration C7 moved 89 MB of wire in 15 s). It decides no engineering gate by itself; the gate's stage-2 classes come from the frozen evidence acceptor at record-result.
- Local path length: the longest record path is 231 characters (Windows limit 260; the calibration C7 at 229 succeeded).

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT55，PASS）
REVIEW_RESPONSE_SHA256: fcce49fa4bb06cf2dbf48f5d4423c25473c7576177b00ceca4b2ea999cf4a362
REVIEW_REQUEST_SHA256: 7a19b5ba95077e37366c4486ef29d724addad09b7dee926d3652d36202570837
PLAN_SHA256: 48f46e183f434e4360411c714b431c49870ad9e126c0430b02e7098432764f3b

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 3ab2d18a39e6
