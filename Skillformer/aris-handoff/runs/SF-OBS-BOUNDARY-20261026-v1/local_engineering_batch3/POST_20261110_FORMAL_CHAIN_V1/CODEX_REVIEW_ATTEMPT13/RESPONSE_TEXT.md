VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 29007fb0a20dc6aaeefaa588a93a7ef6a75e3c7d2b10890e6521a5b36922b628

BLOCKING

1. Define the full history lifecycle, not an append on each evidence readback.

Addendum sections 3.1-3.3 make C7 the only history producer, but describe only COMPLETE/FAILED evidence acceptance and appending one record per run. This does not cover stage-1-only states, UNKNOWN, transport failure, or the never-started rows that section 3.2 explicitly allows to re-enter. The approved schema requires those states to be represented: UNKNOWN and NEVER_STARTED have stage2=null; transport failure cannot carry stage-2 acceptance; missing history is not an empty history.

The permitted second evidence readback concerns the SAME training attempt. Appending its new result alongside the first EVIDENCE_INCOMPLETE record would duplicate attempt_id and request_sha256, which e_attempt_schema_v1.validate_history rejects. Giving it a new attempt identity would incorrectly turn a readback into a training attempt and violate the predecessor-disposition rule.

Keep a single history producer, but specify its invocation and state transitions for stage-1 results, transport failures and evidence rereads. Preserve immutable action evidence while updating the current projection of the same attempt; append a new attempt only for an actually authorized new training attempt. Specify evidence_rereads_used and exhaustion, explicit empty histories, and preservation of the same plan-row identity across continuation batches. Unresolved reservations/launches must remain blocking even before a C7 acceptance exists. The continuation record must carry the resulting history for requeues and registered OOM retries.

Required design tests: paused never-started row to approved continuation; UNKNOWN/transport/pending evidence blocking retraining; incomplete evidence followed by successful reread without a duplicate attempt; exhausted reread; and one eligible OOM retry with the prior history retained.

2. Complete the C7-to-U evidence interface and checkpoint observation contract.

Section 3.3 describes history records as the input to compute_u_v4, but the approved tool does not consume that ledger alone. It requires a skillformer_u_calibration_inputs_v1 bundle with plan, histories, rulings and runs. Each accepted last attempt needs request, completion, returned files and observed_checkpoint_sha256; failed attempts require completion=null. Operational rows do not carry accepted-run evidence.

This is substantive: complete_run_evidence requires the observed checkpoint SHA, and failed_run_evidence distinguishes an absent checkpoint from one not observed. Neither a provenance claim nor a history projection substitutes for that observation. The revised U tool also re-verifies returned artifacts independently.

Assign production of this existing bundle to a package-2a component and specify where its request/receipt bytes, returned files, tier-B rulings and checkpoint observations come from. Stage 1 must attest checkpoint presence or absence and its actual SHA when present, preserve that evidence for C7/U, and retain the accepted completion receipt. C7 must use the verified artifact result when producing gate/failure projections.

Distinguish the bounded recorder/product-evidence files returned to artifacts v8 from retained checkpoint references and snapshots. The artifacts verifier accepts only RETURNED_PATHS; returning every pinned product indiscriminately would not match it. Preserve D7's separate approval requirement for snapshot reads rather than treating all recorder pins as blanket read authorization.

Extend the proposed end-to-end test to construct the actual U input bundle from C4b/C7 outputs, without hand-filling missing observations, receipts or projections. Include both completed and failed attempts.

3. Fix calibration parallelism in the generator's contract.

Section 3.1 leaves the batch's max_parallel to its approved spec, and section 3.5 does not constrain it. Amendment v6.1 explicitly makes the pre-U calibration batch serial. The approved general-purpose stage v19 permits both 1 and 2, so it cannot supply that restriction automatically.

Specify max_parallel=1 for purpose u_calibration_2h in prepare_step2_v1 and the step2 plan/spec checks; reject a calibration spec requesting 2. Keep E/E-det parallelism and its user decisions separate. A batch approval chooses an execution within the method; it does not silently amend the registered serial-calibration rule.

NON-BLOCKING

1. The package split is otherwise reasonable.

C10, E-plan generation, Q-lock registration and E-det specifications are not needed to run the separate pre-U calibration batch. Deferring them to 2b is acceptable. Package 2a is sufficient only after the lifecycle and U-evidence interfaces above are included. The existing budget/scale prerequisites remain applicable; the rough 22-24-hour estimate is not their replacement.

2. Profile separation and C4b direction are sound.

The new step2 versions avoid reusing the named diag-rerun versions. Derivation from reviewed 241 source is acceptable as a separately reviewed implementation, not runtime delegation to diag-rerun policy logic. Preserve the V10.1 sharing boundary: do not inherit its one-run roster, 57,600-second cap, rerun eligibility/classification or reservation rules merely through renaming.

Keeping detached outcome COMPLETE with mandatory batch_status=PAUSED_AFTER_FAILURE follows the approved engineering decision. COMPLETE must continue to mean supervisory completion, not run success. Release remains contingent on authenticated terminal evidence and the existing process-clearance/zero-census checks; stage 1 must not authorize gates or selection.

3. Coexistence and approvals.

The November 13 recorded decision supports removing other-user job registration, quiet-window requirements and rejection merely because new or unassigned same-account processes appear. VRAM capacity, our own process state and the other action gates remain required. A WORK-root command-line match is an indicator, not a substitute for the existing marker/ownership checks; preserve identification of our marked children even when their command lines omit WORK. Signals remain restricted to positively identified owned processes.

Omitting batch-call wrapping in 2a is acceptable when each action retains its own approval and fresh probe/VPN/clock evidence. The walk's one injected action SSH call should be distinguished from prerequisite probe and clock calls, which still need accounting.

4. Review scope.

I read the complete 117,600-character prompt and BUILD_NOTE, verified the input hash and all six listed source hashes, and inspected the approved history/U/artifact interfaces and the recorded coexistence decision. The scanner exemption concerns the literal action-name false positive; it supplies no execution authority.

This is a design review, not a code or deployment approval. No tests, project code, SSH, server, training, VPN or network commands were run, and no existing file was changed. Reviewer provenance is Codex; cross-family independence is not independently established.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
