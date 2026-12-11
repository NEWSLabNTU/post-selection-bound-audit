# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b2_r1
- action: task-readback
- plan SHA-256: 53ea69128ecc13d2f96975787bd1a88817d6eaa2e1405ef00b1db60c9e3c55e4
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 67108864}

Scopes (word for word):
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- retain only pid, comm, ppid and starttime for unknown processes
- read, for each run of the batch, only training/completion.json, the per-admission GPU observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other evidence files stay on the server as size and SHA pins

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（CODEX_REVIEW_ATTEMPT35，第 2 轮 PASS）
REVIEW_RESPONSE_SHA256: 68f00fc37b7f27ce41335ab520b50ad45e1e9bc6999078ec2c8f64429659e85c
REVIEW_REQUEST_SHA256: 3965044bc6464bad4c21b046ab71faf4dbfcb018ffb3397359214acd490bdfaf
PLAN_SHA256: 53ea69128ecc13d2f96975787bd1a88817d6eaa2e1405ef00b1db60c9e3c55e4

- 动作：第一段读回 r1（只读）：读取校准批次 2（a4_s2u_ce286e9e_b2）的监督器结果与三条 run 的完成回执、GPU 观测、子进程日志，并核对进程清点
- 不发信号、不写服务器、不训练；checkpoint、快照、provenance 与其他证据文件只记大小与 SHA，留在服务器
- 时机：只读探测显示批次进程已在台北时间 2026-11-15 22:37 到 23:37 之间全部结束；若读回仍见批次在运行，结果为 RUNNING_BY_READBACK，r2/r3 依次可用
- 读回之后才生成 C7 证据读回计划，C7 另行复审、另行批准；算 U 之前还要先完成经复审的 u_extension_view_v2


批准方式：只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：
批准 2782f3c1f3c4
