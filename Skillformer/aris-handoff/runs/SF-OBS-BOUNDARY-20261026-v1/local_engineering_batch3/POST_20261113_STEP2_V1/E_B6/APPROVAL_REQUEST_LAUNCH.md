# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b6
- action: task-launch
- plan SHA-256: 6ac1844e9a130d866df81b2d5d3736e0437a9fad17224c0d0029cac22448f999
- limits: {"action_seconds": 538080, "gate_overhead_seconds": 60, "output_bytes": 4055629824, "return_bytes": 62914560}
- runs: q2a_o_em_1e3_1001, q2a_r_em_1e3_1001, q2a_o_em_1e3_1002, q2a_r_em_1e3_1002, q2a_o_em_1e3_1003, q2a_r_em_1e3_1003, q2a_o_eo_1e3_1001, q2a_r_eo_1e3_1001
- segment Q2a; max_parallel 1; prepare manifest 6f675211e121954adbb017c1aabab1d91705d48b1ec3a0ee0e4129233c6c9305

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 8 runs under the task root, at most 4055629824 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Approval summary (batch E segment Q2a, first of two Q2a batches, b6; amendment v6.4 V2, SHA e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440):
- Eight serial runs (max_parallel 1), the first eight main rows of Q2a in DD5 D6 order (four head pairs): q2a_o_em_1e3_1001, q2a_r_em_1e3_1001, q2a_o_em_1e3_1002, q2a_r_em_1e3_1002, q2a_o_em_1e3_1003, q2a_r_em_1e3_1003 (q ego_map, seeds 1001-1003), q2a_o_eo_1e3_1001, q2a_r_eo_1e3_1001 (q ego_only, seed 1001); heads output_only_frozen_D and raw_waypoint, lr 1e-3, each 38,400 updates from initialization, exactly 64,800 s per run, GPU cap 8,192 MiB, first attempts (s2_k1_<row>). The remaining four main rows and the three joint rows form the second Q2a batch (generated later).
- Gates (pinned in gates.json and re-run from the frozen snapshot): the registered Q-a lock c47238c8... unlocks Q2a; the Q1c gate is five ACCEPTED_PASS plus q1c_r_f_1e4_1003 OTHER_STOP_REPORT bound to the user's proceed record 681e0aa9...; the Edet_Qa triple state is COMPLETE_VALID with release 1 (bitwise; E_DET_QA/EDET_QA_RESULT_SUMMARY_V1.md), so one lane only, which is the user's 2026-11-14 decision.
- Action window 538,080 s (149 h 28 min) = 8 x (64,800 + 660) + W 14,400; local hard limit 538,655 s.
- Run authorization expiry: 2026-11-27T03:26:05Z (Taipei 2026-11-27 11:26:05).
- Launch deadline: the expiry minus local_hard 538,655 s and the clock margin (about 332 s) = 2026-11-20T21:42:58Z (Taipei 2026-11-21 05:42:58), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution. The approval expiry (run expiry + margin) is within 7 days of any approval reply after 2026-11-20T03:31:37Z.
- Expected GPU time (b3 timings at 38,400 updates): typically 5-7 h per run, about 40-55 GPU-hours for the batch (about 2 days of wall clock, serial); about 20 GPU-hours if the GPU is mostly free; up to the 64,800 s cap per run (144 GPU-hours in all) if it stays crowded.
- Shared GPU: the scheduler admits each run only when free GPU memory covers the cap plus 2,048 MiB; a refusal there waits (poll 60 s) and uses no admission. Other users' processes are never signalled.
- Outcomes unchanged: a time-budget failure under 64,800 s stops and reports (the user decides); the registered OOM retry and the two-tier OOM rule apply; numerical failure stops for the user. Q2a results feed the Q2 engineering gates only; formal learning-rate selection, U and B are not read here.
Chain: s2ej (package 2j, amendment v6.4: design PASS CODEX_REVIEW_ATTEMPT64, code PASS CODEX_REVIEW_ATTEMPT65, frozen P2J_FROZEN_SHAS_20261119.txt on the user's "Approve freeze"). Its only functional change from s2ei is the v6.4 cap rule and the prepare v2d config schema (key v64); supervisor v17i and remote v18i are byte copies, so the bundle equals b5's. b1-b5 have ended; an unexpected process tree carrying our marker stops the action and is reported.
Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of 2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT70，PASS）
REVIEW_RESPONSE_SHA256: 3df096eb4f0d55dac599ad369d408c70f7b57f846a812e3b481bf1f4ba3607a4
REVIEW_REQUEST_SHA256: 3958617a8b71a3d53a37b7e12dbf65b859d4e5e8aa69678f634fb05b729736e5
PLAN_SHA256: 6ac1844e9a130d866df81b2d5d3736e0437a9fad17224c0d0029cac22448f999

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 c4471d114094
