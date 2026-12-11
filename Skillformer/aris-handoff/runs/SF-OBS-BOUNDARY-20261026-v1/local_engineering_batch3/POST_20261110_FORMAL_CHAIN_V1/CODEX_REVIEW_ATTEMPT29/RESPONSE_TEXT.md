VERDICT: PASS
REVIEWED_INPUT_SHA256: 1dc325bfef43ee28d00cd5f4c303531f6e49c1d3fed0251cdd37811fb91d8481
REVIEWED_REQUEST_SHA256: 560d005c133449460a5b4a0ad149f215f008eadafde6d31c89aee62180dd7990

BLOCKING

None identified for the submitted EVIDENCE_E1 action. This is a review of the exact submitted plan and supporting helpers, not execution approval, evidence acceptance, U confirmation, or authorization for another batch.

NON-BLOCKING

1. Integrity and local validation.

I read the complete input and verified its SHA-256, the request-record SHA-256, and all 13 listed file hashes. All matched. Local read-only calls to common v25 validate_plan, evidence_target, check_evidence_admission and check_readback_sequence at phase init passed. Plan validation checked the chain pins and referenced launch controls. The helpers' s2_paths_v1 closure check also passed for 34 pinned modules.

These eligibility checks used local execution_policy.json with SHA-256 c8d289f398d66a711329525db25e44dda0e7a436e51e6a01e67907f80cd4aed7. They establish eligibility at review time, not a reservation of mutable policy or ledger state.

2. Target, admission and requested evidence match.

The plan targets a4_s2u_ce286e9e_b1, its registered stage-1 entry a4_s2u_ce286e9e_b1_r1, and the matching launch-plan, launch-receipt and terminal hashes. The local policy records released occupancy and the registered COMPLETE outer terminal; stage 1 is READBACK_PASS. All four requested runs have the matching settled last attempt and are eligible for their initial stage-2 evidence readback.

The requested maps equal the stage-1 pins filtered through artifacts v8 RETURNED_PATHS for those four runs: 16 files totaling 218,416,923 uncompressed bytes. Sizes and hashes match exactly. The three raw runs request recorder diagnostics, recorder steps, prefix curves and provenance; out_1001 requests recorder diagnostics, recorder steps, its failure record and prefix curve. The two NOT_STARTED_PAUSED runs are correctly excluded. Checkpoints, prefix checkpoints, snapshots and completion.json are not requested.

3. Scope and limits are consistent with C7.

The request contains the frozen C7 scope and binds the correct plan hash. The 1,800-second action limit, 60-second gate overhead and 1.5-GiB return cap validate against common v25. output_bytes=null is appropriate for this remote read-only action; local returned-evidence files and ledger records are still written by the normal chain.

The C7 payload performs no training, signals or process census. Separately required preflight checks remain mandatory. Bounded decompression, exact file-set/size/hash checks, transport identity checks and artifact verification precede stage-2 acceptance. Transport success alone cannot establish COMPLETE_ACCEPTED or FAILED_ACCEPTED. No expansion beyond amendment v6.1 is introduced.

4. Preserve the distinction between evidence collection and the scientific outcome.

The actual stage-1 batch status is PAUSED_AFTER_FAILURE: raw_1001 through raw_1003 are COMPLETE, out_1001 is FAILED, and out_1002/out_1003 never started. The outer COMPLETE terminal is scheduler closeout, not six successful calibration runs.

The rehearsal runbook's later U-confirmation and batch-E steps are conditional. Use the accepted returned evidence and registered failure/retry rules before deciding what follows. Missing, inconsistent or unverifiable evidence must not be converted into numerical instability, a successful calibration, or a numeric U. This review does not approve retries, continuation, U, or batch E.

5. The local helpers are acceptable within their stated workflow.

run_with_closure.py establishes the existing checked import closure and invokes the explicitly supplied local tool. It adds no server action itself, but is a general launcher, not an enforcement boundary restricting which tool an operator may supply. Its review here covers the stated local preparation workflow.

write_u_confirmation.py binds the exact U-output bytes, selected candidate, U value and supplied UTC time, invokes the frozen approval checker before writing, and creates its output exclusively. The checker rejects stopped/no-U results and inconsistent calculations. Actual user words and their actual confirmation time must be supplied; schema validation does not authenticate consent, and rehearsal TEST text is not approval.

Minor fidelity issue: the helper applies strip() to user_words_verbatim. This preserves substantive text but removes leading/trailing whitespace. Preserve the original decoded text in a future revision, using strip() only to test non-emptiness, or explicitly document that whitespace normalization. This does not block EVIDENCE_E1.

6. Execution conditions remain separate.

Obtain the action's separate user approval and fresh runtime evidence through the existing executor. Recheck policy, ledger admission, sequence, conflicts, VPN, probe, clock and remaining authorization at execution time. Preserve the reviewed request bytes; place actual approval text and review references in the normal approval records rather than editing the reviewed request's placeholders.

The carry-forward test-coverage qualifications remain. I performed only local read-only inspection and validation, and created only this response file. I executed no SSH, server, training, VPN or network command.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
