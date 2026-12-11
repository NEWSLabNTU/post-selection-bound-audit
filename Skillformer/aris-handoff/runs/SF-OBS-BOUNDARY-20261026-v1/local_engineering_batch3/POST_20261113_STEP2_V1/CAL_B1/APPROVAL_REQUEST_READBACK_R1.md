# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b1_r1
- action: task-readback
- plan SHA-256: f059b8b299ba6b7c3f6e0abdb1950d9c5e7d6c1a071e64b232cb49a522433588
- limits: {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": null, "return_bytes": 67108864}

Scopes (word for word):
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- retain only pid, comm, ppid and starttime for unknown processes
- read, for each run of the batch, only training/completion.json, the per-admission GPU observations and child logs (stage 1); checkpoints, snapshots, the provenance and the other evidence files stay on the server as size and SHA pins

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（CODEX_REVIEW_ATTEMPT17，PASS）
REVIEW_RESPONSE_SHA256: cec8ef705448fb47cc147b0ff3f083b3ede1407e2e1ef3d136ec042ec1da8472
REVIEW_REQUEST_SHA256: 96490df6b442c3222df100000cc10ab2c3328137b1ae868ba5fbec0a97083a66
PLAN_SHA256: f059b8b299ba6b7c3f6e0abdb1950d9c5e7d6c1a071e64b232cb49a522433588

- 动作：第一段读回 r1（只读）：读取校准批次 1（a4_s2u_ce286e9e_b1）的监督器结果与每条 run 的完成回执、GPU 观测、子进程日志，并核对进程清点
- 不发信号、不写服务器、不训练；checkpoint、快照、provenance 与其他证据文件只记大小与 SHA，留在服务器
- 执行时机：批次结束后（预计约台北时间 2026-11-15 下午）；若批次仍在运行，读回结果为 RUNNING_BY_READBACK，占用保留，r2/r3 依次可用
- 读回之后才生成 C7 证据读回计划，C7 另行复审、另行批准


批准方式：只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：
批准 2da4eb9ddf69
