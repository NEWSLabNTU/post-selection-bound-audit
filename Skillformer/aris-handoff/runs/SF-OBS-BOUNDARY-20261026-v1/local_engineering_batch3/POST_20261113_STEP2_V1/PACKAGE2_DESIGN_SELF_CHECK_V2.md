# Package-2 design addendum v2: self-check (2026-11-14)

中文摘要：
- 按"一次改全、先自查"的规则，把设计复审第 1 轮的 3 项阻断推广成通用规则，再对照已批准的 e_attempt_schema_v1、stage v19 与 compute_u_v4 的实际代码逐条核对，列出对抗用例表。
- 自查中发现并修正了一个缺口：发射挂起若在生成器里登记，一次在 SSH 之前就被拒绝的发射会永久阻断该行。现改为执行器在发射 SSH 调用前一刻登记；只有动作记录证明没有发出 SSH 调用时，才允许撤回。
- 这只是设计，没有代码，也没有服务器动作。

## 1. General rules derived from the findings
| rule | where enforced in v2 |
|---|---|
| G1. One record per training attempt. Every readback, reread or transport outcome changes only that attempt's current projection, through a new write-once version, and never creates an attempt. | 3.7 table: replacements keep attempt_id and request_sha256 |
| G2. A new attempt exists only after an approved launch actually sent its SSH call. | 3.7 register_launch (executor, right before the SSH call) and launch_withdrawn |
| G3. Every unresolved state (pending launch, transport, UNKNOWN, stage 2 pending, incomplete before its reread) blocks retraining. This holds before C7 exists. | 3.1 launch admission; schema dispositions; test 2 |
| G4. Every observation the U tool needs comes from the stage that observed it, is stored write-once, and is never reconstructed. | 3.2 observations and receipts; 3.8 builder refuses on any gap |
| G5. Returned evidence means only artifacts v8 RETURNED_PATHS. Checkpoints and snapshots stay as SHA references; snapshot reads need D7 approval. | 3.3 |
| G6. Registered method constraints (serial calibration) are code checks in the generator and in the spec check. An approval never relaxes them. | 3.1, 3.5, test 9 |

## 2. Checked against the approved code
| claim in v2 | source checked |
|---|---|
| A transport failure needs stage2 null; it pairs with stage1 null or with stage1 COMPLETE/FAILED | e_attempt_schema_v1.validate_attempt |
| NEVER_STARTED and UNKNOWN allow only stage2 null | STAGE2_ALLOWED |
| EVIDENCE_INCOMPLETE with rereads 0 is OPEN; with rereads 1 it is CLOSED | _disposition |
| Duplicate attempt_id or request SHA is refused, and OPEN is allowed only last | validate_history |
| A continuation lists only requeue-eligible histories with a fresh attempt id; histories must be non-empty and inside the batch | stage v19 check_continuation |
| The U bundle has exactly the keys {plan, histories, rulings, runs}; a run has exactly the keys {request, completion, returned, observed_checkpoint_sha256}; returned ⊆ RETURNED_PATHS; evidence exists only for accepted rows | compute_u_v4 calibration_arm, verify_row, _returned |
| A COMPLETE row needs a receipt with schema v3, ACCEPTED_BY_PARENT_SUPERVISOR and the checkpoint SHA equal to the observation; a FAILED row needs completion null and checkpoint None (meaning absent) | compute_u_v4 verify_row; artifacts v8 failed_run_evidence |
| The v15 supervisor already hashes checkpoint.pt on the server and returns completion.json | a4_detached_supervisor_v15 (RUN_FILES, the binding check) |
| Serial calibration | AMENDMENT_REQUEST.md v6.1, "执行：串行" |

## 3. Adversarial cases
| # | case | expected under v2 |
|---|---|---|
| 1 | Reread succeeds after EVIDENCE_INCOMPLETE | same record replaced, rereads 1; no duplicate; the bundle uses the reread entry |
| 2 | Reread returns incomplete again | rereads 1, CLOSED; further C7 and requeue refused |
| 3 | Reread transport fails | history unchanged, transition recorded; the reread is still available under a new approved action |
| 4 | First C7 transport fails, then succeeds | transport true, then replaced with stage2 at rereads 0 (the reread is not consumed) |
| 5 | Stage-1 readback transport fails twice, then succeeds | appended once; the next failure is kept; then replaced with stage1 S; one attempt in total |
| 6 | Launch refused by a pre-check before SSH | launch_withdrawn (action record shows zero SSH calls); the row is launchable |
| 7 | Launch SSH call times out | stays pending; the row and the gate are blocked until a readback; reported |
| 8 | Supervisor never started, so the readback finds no batch | stage1 transport or UNKNOWN per the accept outcome; blocks; reported (nothing in 2a resolves it) |
| 9 | PAUSED_AFTER_FAILURE with 3 never-started rows | 3 attempts appended NOT_STARTED_PAUSED; a continuation batch, same plan, k+1, check_continuation passes |
| 10 | Continuation omits a row that has history | refused by prepare (a row with any attempt must be listed) |
| 11 | Continuation lists a stale history version | refused: the history differs from the ledger's current version (cover-file SHA) |
| 12 | Tier-B memory-like failure without a ruling | CLOSED, not requeued; with REGISTERED_OOM, one retry; a second retry refused by the limit |
| 13 | COMPLETE run, checkpoint present, receipt SHA differs | accept v16 refuses the COMPLETE binding (stop and report) |
| 14 | FAILED run with checkpoint absent vs present | observation null vs SHA; failed_run_evidence evaluated with each; never UNOBSERVED |
| 15 | C7 asked for snapshot_rolling.pt or checkpoint.pt | refused: not in RETURNED_PATHS (D7) |
| 16 | Hand-edited h<n> or a broken chain | refused (stop and report) |
| 17 | Calibration spec with max_parallel 2, or with the E-det flag | refused by prepare and by common v25 |
| 18 | Bundle built while a row is pending | compute_u_v4 refuses (no U output); the builder includes no evidence for that row |
| 19 | Same-account process with no WORK in its command line but our marker | identified as ours by the marker check, and treated as ours |

## 4. Open points left for the reviewer's judgement
- Transport-failed readbacks are not counted against the reread allowance. Each one is a separately approved action, so there is no unbounded automatic retry.
- UNKNOWN and an unevidenced pending launch have no resolution path in 2a. They are reported to the user, as stop-and-report.
