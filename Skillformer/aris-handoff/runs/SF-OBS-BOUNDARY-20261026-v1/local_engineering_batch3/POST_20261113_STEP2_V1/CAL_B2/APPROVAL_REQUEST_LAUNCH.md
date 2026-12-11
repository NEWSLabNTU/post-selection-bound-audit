# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2u_ce286e9e_b2
- action: task-launch
- plan SHA-256: 181725ed605a270899e3782846d020148ced71875e49068b2737879c84f01442
- limits: {"action_seconds": 124380, "gate_overhead_seconds": 60, "output_bytes": 1541832704, "return_bytes": 62914560}
- runs: ucal_out_1001, ucal_out_1002, ucal_out_1003
- calibration is serial (max_parallel 1); prepare manifest b4f1efd47eada7026ba5dc6378677d5b09c370af3f4938b2efcf275916872bce

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 3 runs under the task root, at most 1541832704 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Approval summary (amendment v6.2 V2, SHA-256 1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4; added after per-action review ATTEMPT34 B1):
- Run authorization expiry: 2026-11-19T04:00:00Z (Taipei 2026-11-19 12:00), the same for all three runs.
- Action window: 124,380 s (34 h 33 min) = 3 x (36,000 + 660) + W 14,400.
- Launch deadline: 2026-11-19T04:00:00Z minus 124,380 s = 2026-11-17T17:27:00Z (Taipei 2026-11-18 01:27). The launch must pass the strict remaining-window check in server-clock terms before then. It also needs a fresh probe and inspection, the no-argument rasdial record and a fresh server clock measurement, and the gate's margins, all at execution time. This is a hard limit, not a start time.
- What runs: three serial output_only runs (max_parallel 1), in this order:
  - ucal_out_1001, attempt s2_k2_ucal_out_1001, seed 1001;
  - ucal_out_1002, attempt s2_k2_ucal_out_1002, seed 1002;
  - ucal_out_1003, attempt s2_k2_ucal_out_1003, seed 1003.
  Each run does 38,400 updates from initialization (resume false), with exactly 36,000 s per run and a GPU cap of 8,192 MiB.
- Exception: only ucal_out_1001 uses the time-limit exception of its original attempt s2_k1_ucal_out_1001 (failure record 159522360dab05a0...; the user's words "确认 v6.2 1a44d42beb3d", recorded 2026-11-15T02:40:00Z). It is not the registered retry. ucal_out_1002 and ucal_out_1003 follow their NOT_STARTED_PAUSED requeue, with no exception.
- After this batch: any time-limit failure under 36,000 s is a final STOP_REPORT. The registered OOM retry rule is unchanged. A U needs a reviewed computation view (u_extension_view_v2) and the user's own confirmation; this launch does not authorize batch E.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（CODEX_REVIEW_ATTEMPT35，第 2 轮 PASS；第 1 轮 ATTEMPT34 BLOCK 已修复）
REVIEW_RESPONSE_SHA256: 68f00fc37b7f27ce41335ab520b50ad45e1e9bc6999078ec2c8f64429659e85c
REVIEW_REQUEST_SHA256: 3965044bc6464bad4c21b046ab71faf4dbfcb018ffb3397359214acd490bdfaf
PLAN_SHA256: 181725ed605a270899e3782846d020148ced71875e49068b2737879c84f01442

- 动作：在 241 上发射校准批次 2（a4_s2u_ce286e9e_b2），修订 v6.2。
- 三条 output_only 串行（一次只跑一条），每条从头训练 38,400 步，上限正好 36,000 秒（10 小时），GPU 显存上限 8,192 MiB：
  - ucal_out_1001：用原始尝试的时限例外，不算登记重试；
  - ucal_out_1002、ucal_out_1003：批次 1 中未开始，按原规则重排，没有例外。
- 动作窗口 124,380 秒（34 小时 33 分）。
- 运行授权到期 2026-11-19T04:00:00Z（台北时间 11-19 12:00）。
- 发射必须在约 2026-11-17T17:27Z（台北时间 11-18 01:27）之前开始（按服务器时钟严格检查）。
- 服务器存储总上限 1,541,832,704 字节；不删除任何东西。
- GPU 与他人共用：只在显存够时开始一条；从不向别人的进程发信号。
- 之后：任何不到 36,000 秒的时限失败都是最终停止；算 U 之前还要先完成经复审的 u_extension_view_v2，并由你确认；这次发射不授权批次 E。


批准方式：只回复下面这行口令本身（不加其他文字），即表示批准这一个动作：
批准 3900ca41dd96
