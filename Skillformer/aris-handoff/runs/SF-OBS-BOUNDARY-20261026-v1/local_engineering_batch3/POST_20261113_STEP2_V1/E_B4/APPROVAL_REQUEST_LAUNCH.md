# Step-2 action request (one server action; contract SF-OBS-BOUNDARY-20261026-v1)

- entry: a4_s2e_b99548f5_b4
- action: task-launch
- plan SHA-256: 79a81be227050abeb2a227872315b77225e575f8b417c83940614b99050c71dd
- limits: {"action_seconds": 58920, "gate_overhead_seconds": 60, "output_bytes": 1039073280, "return_bytes": 62914560}
- runs: edqa_pa, edqa_pb
- segment Edet_Qa; max_parallel 2; prepare manifest c5e2642fb6eb502e2a6a4daec9d45cd4a57a224e7b146805fd78dda44a6641bc

Scopes (word for word):
- read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1
- retain only pid, comm, ppid and starttime for unknown processes
- read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes
- server storage for the 2 runs under the task root, at most 1039073280 bytes in total, the sum of every writer's own allowance per run (training output 46137344 bytes, prefix allowance, recorder cap at peak, per admission two child logs, two GPU observations and the post-load wait log), plus the batch state and result files; nothing is deleted

Approval summary (batch E segment Edet_Qa, the E-det pair batch b4; the locked path of the registered Q-a lock c47238c8...):
- Two runs, the E-det pair edqa_pa (edet_pair_a) and edqa_pb (edet_pair_b): q ego_only, raw_waypoint head, lr 1e-3, seed 1001, 960 updates each from initialization, first attempts (s2_k1_<row>), GPU cap 8,192 MiB.
- max_parallel 2 with edet_pair_parallel_authorized on both runs (user decision 2026-11-14: only the E-det pair runs two lanes). Order per PACKAGE2B_DESIGN_ADDENDUM_V3: this pair batch first, then the solo batch b5 (edqa_so, generated after this batch, alone at max_parallel 1), then C7 for all three, then the triple state and edet_report_v3; Q2 only if the triple is COMPLETE_VALID.
- Run cap 21,600 s per run: E-det is outside amendments v6.3 and v6.4 and keeps the general cap; no amendment pin (prepare_step2_v2c rule "EDET").
- Action window 58,920 s (16 h 22 min) = 2 x (21,600 + 660) + W 14,400 (serial sum, so it also covers the pair running one after the other).
- Run authorization expiry: 2026-11-23T07:35:57Z (Taipei 2026-11-23 15:35:57).
- Launch deadline: the expiry minus local_hard 59,495 s = 2026-11-22T15:04:22Z (Taipei 2026-11-22 23:04:22), a hard limit that still requires the strict server-clock window check, a fresh probe and inspection, the rasdial record, a fresh clock measurement and the gate margins at execution.
- Shared GPU (disclosed): the scheduler admits a run only when free GPU memory minus the unallocated part of our running runs' caps covers the cap plus 2,048 MiB; a refusal there waits (poll 60 s) and uses no admission. With the other mainline holding about 15.3 GB of 32.6 GB (probe j2t2_p), the second pair member will probably wait for the first to finish. edet_report_v3 then gives release 1 (reason (c): overlap below 90 %); determinism (bitwise, stages 1-3) is unaffected, and release 1 means Q2 at one lane, which is the user's 2026-11-14 decision anyway. The run is never forced and other users' processes are never signalled.
- E-det is engineering evidence for determinism and the parallelism release only; it never enters LR selection, U or B.
- Outcomes unchanged: a time-budget failure stops and reports; the registered OOM retry and the two-tier OOM rule apply; numerical failure stops for the user. A pair member that trains without completing makes the triple INCOMPLETE (decision 13), which stops for the user.
Chain: s2ei (package 2i, design PASS CODEX_REVIEW_ATTEMPT57, code PASS CODEX_REVIEW_ATTEMPT58, frozen P2I_FROZEN_SHAS_20261117.txt on the user's "Approve freeze"), the chain that ran b3. E-det is outside amendments v6.3 and v6.4, so the later chain s2ej (package 2j, v6.4) is not needed here. An s2ei action refuses while a process tree of an s2ef batch carries our marker on 241 (P2I_SELF_CHECK_V1_ADDENDUM.md); b1, b2 and b3 have ended, so none is expected; if one is found, stop and report.
Delegation: the user approved every batch-E server action in advance (USER_DELEGATION_20261116_V1.md, SHA ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843, with the supplement and the change of 2026-11-16T02:46Z: reviews by Codex through the user's relay); the approval record states 用户委托代理批准.

Review: REVIEW_RESPONSE_SHA256 / REVIEW_REQUEST_SHA256 are filled in after the per-action review.

逐动作复审：Codex（用户转发；CODEX_REVIEW_ATTEMPT66，PASS）
REVIEW_RESPONSE_SHA256: f04592166b6209f716b209be4d082b5c9f51bf171860cd551cdd749b4e7b4385
REVIEW_REQUEST_SHA256: 2cd33cbe0d5854be09e7357c11952ef208b5e7060255279c949c99e52c330a10
PLAN_SHA256: 79a81be227050abeb2a227872315b77225e575f8b417c83940614b99050c71dd

用户委托代理批准：用户已预先统一批准批次 E 的每个服务器动作（USER_DELEGATION_20261116_V1.md，SHA-256 ecc7843e2e1420489aba427e6161172c7b7fe07bf6cc603850546ddc5c4ba843）。本记录中的回复口令由 Claude 作为用户的代理按链的规则从本正文生成；用户本人未逐个回复。


批准方式：代理回复（用户委托）：
批准 287c5d3506e2
