Model: Codex / GPT-6 (OpenAI) · Reasoning effort: high
Known cross-family review of Claude Opus 5.5 / Anthropic; ongoing, non-fresh session.
REVIEWED_REQUEST_SHA256: 78163145e9808ce9349ba6320e0d087997365a3a324402dfcd2a607040550b35
The supplied file hashes match. Both previous blocking cases are addressed, but the new monitor validation introduces one remaining authorization-window issue.
BLOCKING
B1 — Monitoring can start after batch validity expires during the new ledger verification.
Locations: [monitor_rerun_v1.py (line 73)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/monitor_rerun_v1.py:73), lines 78 and 166–173. The `RERUN_V1` copy has identical bytes.
`run()` samples `at` before `authorize()`. The 120-second reserve check uses that sample, before the newly added `amended.decide()`. After verification finishes, the monitor claims its slot and calls `capture()` without sampling time again.
This verification includes the original-site classification subprocess, whose timeout is 900 seconds: [classify_attempt_v1.py (line 587)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/classify_attempt_v1.py:587).
A concrete failure path is:

1. Initial sample is 121 seconds before batch expiry; the reserve check passes.
2. Ledger/evidence verification takes 122 seconds and returns valid `AWAIT_READBACK`.
3. The monitor starts SSH after batch expiry because every authorization-time check used the old sample.

This violates design §3.7. It affects permission to execute a remote command, not merely an evidence label.
Required fix: after the potentially lengthy verification and claim work, sample time again immediately before `capture()` and enforce the full monitor reserve against the derived batch deadline. If insufficient, record the refusal and make no SSH call. Distinguish authorization-start time from actual call-start time in the cadence/evidence records.
Add a controlled-clock regression where `amended.decide()` advances time across expiry—or leaves less than the required reserve—and returns otherwise valid state. Both must produce zero Popen calls. Keep a positive case with sufficient remaining time. The existing monitor tests cover expiry at entry, not expiry during verification.
Previous findings

* Previous B1 closed: executor and common validation now bound action expiry by batch validity. The four deadline records show the intended executor/runner refusals with zero action SSH calls.
* Previous B2 closed for the reported sequence cases: readback preparation requires the exact awaited index; monitoring requires the active task’s `AWAIT_READBACK`. The five sequence records support the stated behavior.
* The original-site inventory addition and design-version comment corrections address the two previous non-blocking notes.

NON-BLOCKING
The deadline harness records `refused_for_batch_validity` but only asserts zero SSH calls: [walk_batch241_v1.py (line 424)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_SITE241_V1/walk_batch241_v1.py:424). Assert the intended refusal reason and stage too, so an unrelated early rejection cannot make a future regression appear successful. The current saved records do show the correct reasons.
I reviewed source, diffs, supplied evidence and regression logs without executing tests or reviewed programs. No server connection or file modification occurred. The real mixed-site verification remains a prerequisite; this review authorizes no server action.
VERDICT: BLOCK
