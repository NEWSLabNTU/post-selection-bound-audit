VERDICT: PASS
REVIEWED_INPUT_SHA256: 13c9c9a54e5911d2e7d603490d74552197c5b9a0229f340127fac6d38e18655c

BLOCKING

None found. The round-1 blocking item is closed on the submitted bytes.

NON-BLOCKING

1. Evidence-verification closure.

calibration_arm now visits all six rows before returning any outcome. Every last attempt with COMPLETE_ACCEPTED or FAILED_ACCEPTED requires verify_row; an invalid history or missing accepted-attempt evidence refuses. Classification is computed initially, but no classification is returned or written until this verification loop succeeds.

For completed attempts, verify_row binds the request to the row, plan and attempt, checks the accepting completion receipt, binds provenance and the observed checkpoint to that receipt, invokes complete_run_evidence, and requires the recomputed gate inputs to equal the history bit for bit. This applies equally to passing and gate-failing histories.

For failed attempts, it requires no completion receipt, invokes failed_run_evidence with recorder verification and the observed checkpoint, and requires the verified failure projection to equal the history. Successful artifacts without a failure record cannot substantiate a NUMERIC history. Operational states remain non-instability report or pending states and cannot carry purported accepted evidence.

Thus missing, inconsistent or unverifiable evidence prevents output rather than becoming an instability finding. The all-pass path additionally requires every row to have verified completed evidence.

2. Regression coverage closes the reported cases.

The revised fixtures and assertions cover:
- A history-only rescaled_count change crossing PASS into a gate failure: refused on projection mismatch.
- A NUMERIC history with successful raw evidence: refused because the failure record is missing.
- A NUMERIC history with missing evidence: refused.
- A consistently bound completed run with actual rescaling: a verified COMPLETE stability stop.
- A trainer-format numeric failure record with matching recorder artifacts: a verified FAILED stability stop.

The successful numeric-failure fixture uses the reviewed failure-record producer/helper and the real failed_run_evidence path; it does not merely relabel a successful history. Both verified stops leave U absent and are rejected by the approval consumer. Existing request, receipt, provenance, preregistration and gate-projection refusals remain covered; observed-checkpoint disagreement is now covered as well.

An optional additional regression could combine an otherwise valid early-sorted stop with inconsistent accepted evidence in a later row, explicitly protecting the verify-all-before-return ordering. The current loop already enforces this; this is not a remaining blocker.

3. Exact-threshold correction is complete.

The new m_H=100.0, m_2H=99.0 case independently asserts G==0.01 and U_SELECTED_UMAX with U=38400. The former floating-point case is accurately named near_0.01. The archived results show both outcomes as expected.

4. Remaining method and integration scope.

The H-arm reuse, six-run identity checks, scheduled-point minima, signed paired gains, medians, strict threshold, zero-H stop, v4 output contract and separation of report-only quantities remain consistent with the reviewed method. No additional blocking issue was found.

This review covers compute_u_v4 SHA-256 870acd65aa98752813c3b0b0550e2e93f95e7a08c201da53f3fd276d11a24e83. The disclosed consumer/stage pin updates, affected integration tests and separate re-freeze review remain outstanding. This result does not approve a calibration batch, deployment or training.

5. Validation and reviewer provenance.

I read the complete 106,598-character prompt, verified its SHA-256 and all eight listed source hashes, and inspected the relevant package-1 verifier, history rules and test helpers. The archived t241u4b manifest names the submitted tool and test hashes; its recorded suite passed 5/5, including the new refusals, verified stops and exact threshold. The revised-byte H-arm dry run records all six accepted runs with the previously reported minima.

I did not execute project code or tests, or run SSH, server, training, VPN or network commands. Validation was local static review and inspection of archived evidence. Reviewer provenance is Codex; cross-family independence is not independently established.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
