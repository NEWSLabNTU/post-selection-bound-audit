# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b5
- action: task-launch
- plan SHA-256: 38a8b267e3734be6ecf9bac0797d64cfce2d9e78c0b378a1ca771bba3dab3c0b
- limits: {"action_seconds": 36660, "gate_overhead_seconds": 60, "output_bytes": 536313856, "return_bytes": 62914560}
- runs: edqa_so
- segment Edet_Qa; max_parallel 1; prepare manifest 567344144a22a6d1daa874697de363a04013321ed23dd093d4b762652c3303fc

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 1 runs under the task root, at most 536313856 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Approval summary (batch E segment Edet_Qa, the E-det solo batch b5; the locked path of the registered Q-a lock c47238c8...):
- One run, the E-det solo edqa_so (edet_solo): q ego_only, raw_waypoint head, lr 1e-3, seed 1001, 960 updates from initialization, first attempt (s2_k1_edqa_so), GPU cap 8,192 MiB, alone at max_parallel 1 (e_roster_v2.check_edet_batch), no parallel authorization.
- Order per PACKAGE2B_DESIGN_ADDENDUM_V3: the pair batch b4 ran first (2026-11-19T15:27Z-16:33Z, both CHILD_EXIT0, r1 READBACK_PASS, stage 1 recorded); this solo batch now, so its window is disjoint from the pair window; then C7 for all three rows, then the triple state and edet_report_v3; Q2 only if the triple is COMPLETE_VALID.
- Run cap 21,600 s: E-det is outside amendments v6.3 and v6.4 and keeps the general cap; no amendment pin (prepare_step2_v2c rule "EDET").
- Action window 36,660 s (10 h 11 min) = 1 x (21,600 + 660) + W 14,400.
- Run authorization expiry: 2026-11-24T02:58:31Z (Taipei 2026-11-24 10:58:31).
- Launch deadline: the expiry minus local_hard 37,235 s = 2026-11-23T16:37:56Z (Taipei 2026-11-24 00:37:56), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution.
- Shared GPU: the scheduler admits the run only when free GPU memory covers the cap plus 2,048 MiB; a refusal there waits (poll 60 s) and uses no admission. The solo run's training time is the single-run reference for the pair throughput condition (b) of edet_report_v3; it is measured as it happens on the shared GPU and never forced. Other users' processes are never signalled.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Outcomes unchanged: a time-budget failure stops and reports; the registered OOM retry and the two-tier OOM rule apply (a solo tier-A OOM leaves the triple PENDING with one solo retry); numerical failure stops for the user.
Chain: s2ei (package 2i, design PASS CODEX_REVIEW_ATTEMPT57, code PASS CODEX_REVIEW_ATTEMPT58, frozen P2I_FROZEN_SHAS_20261117.txt on the user's "Approve freeze"), the chain that ran b3 and b4. E-det is outside amendments v6.3 and v6.4, so the later chain s2ej (package 2j, v6.4) is not needed here. An s2ei action refuses while a process tree of an s2ef batch carries our marker on 241 (P2I_SELF_CHECK_V1_ADDENDUM.md); b1-b4 have ended, so none is expected; if one is found, stop and report.
Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of 2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT67，PASS）
REVIEW_RESPONSE_SHA256: 9cef80c7c716772f027d471fdb61f3c7306ba099dcef0a575e42dfc0a501c603
REVIEW_REQUEST_SHA256: c15f4c344ef002d1b5681e13cbef4cd71e567ed982798b4a53270f31005c18a0
PLAN_SHA256: 38a8b267e3734be6ecf9bac0797d64cfce2d9e78c0b378a1ca771bba3dab3c0b

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 bbfb833febd4
