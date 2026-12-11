# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b1_e1
- action: task-evidence-readback
- plan SHA-256: 297e38620b571e6dac4b6642c621fd9ebf67bc287207b5566e6df7cb1ec58baa
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（CODEX_REVIEW_ATTEMPT29，PASS）
REVIEW_RESPONSE_SHA256: 7af9429193e5cb80f41ac7d06922c1cc8bb2b663e5c99d938bf638f4de4c0542
REVIEW_REQUEST_SHA256: 560d005c133449460a5b4a0ad149f215f008eadafde6d31c89aee62180dd7990
PLAN_SHA256: 297e38620b571e6dac4b6642c621fd9ebf67bc287207b5566e6df7cb1ec58baa

- 动作：C7 证据读回 e1（只读）：校准批次 1（a4_s2u_ce286e9e_b1）中第一段为 COMPLETE 或 FAILED 的 4 条 run（ucal_raw_1001、1002、1003，ucal_out_1001），按第一段已固定的大小与 SHA，取回 RETURNED_PATHS 中的 16 个文件（共约 218 MB）：前缀曲线、失败记录、provenance、记录器 steps/diagnostics
- 不取 checkpoint、前缀 checkpoint、快照和完成回执；不发信号、不写服务器、不训练、不做进程清点
- 取回后由 accept_evidence_v1 判定，结果记入账本；ucal_out_1001 失败的类别只由取回的证据决定。本动作不批准重试、续批、U 或批次 E
- 未开始的 ucal_out_1002、1003 不在本次范围内


批准方式：只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：
批准 b28080b6d931
