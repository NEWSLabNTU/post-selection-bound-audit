# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b2_e1
- action: task-evidence-readback
- plan SHA-256: c7ecd9199422e5b8ada72f8a48d71a33e325a134ec72ea4254f5adf33f536cad
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 1610612736}

Scopes (word for word):
- evidence readback (read-only): for the listed runs only, the files in artifacts v8 RETURNED_PATHS (prefix curve, failure record, rescale log, provenance, recorder steps/diagnostics/TRUNCATED) that the supervisor pinned, each equal to its pinned size and SHA; never checkpoints, prefix checkpoints, snapshots or completion.json; no writes, no signals, no process census

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（CODEX_REVIEW_ATTEMPT36，PASS）
REVIEW_RESPONSE_SHA256: 2e07132b27a56a388c11fb8e23c91f813e60e4b7ea078be6cd434cbc974de95d
REVIEW_REQUEST_SHA256: ba9376e21e061e2c150f1cc3b40330c50895a2e23713cc823730cae9f54a23f4
PLAN_SHA256: c7ecd9199422e5b8ada72f8a48d71a33e325a134ec72ea4254f5adf33f536cad

- 动作：C7 证据读回 e1（只读）：校准批次 2 的 ucal_out_1001、1002、1003（s2_k2_*，第一段均为 COMPLETE），各读第一段钉住的 4 个文件：diagnostics.jsonl、steps.jsonl、prefix_curve.json、provenance.json，共 12 个文件，178,942,611 字节，逐个按大小与 SHA 核对
- 不读 checkpoint、快照、completion.json；不写服务器、不发信号、不训练
- 读回之后由 accept_evidence 与账本判定每条的证据；第一段 COMPLETE 不等于通过闸门，也不等于选出 U
- 算 U 之前还要先完成经复审的 u_extension_view_v2，并由你确认；不授权批次 E


批准方式：只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：
批准 bdc66f546360
