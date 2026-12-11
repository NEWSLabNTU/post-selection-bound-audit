VERDICT: PASS
REVIEWED_INPUT_SHA256: c6d32c167305f72ef31370ea9660c1e9488dc4545f5b86b3c801532c88ed9a00

BLOCKING

None identified in design V2. Round-1 B1 and B2 are closed at the design level. Implementation and test results remain subject to code review; this response authorizes no code changes, training or server action.

NON-BLOCKING

1. Integrity and original evidence checked.

I read the complete input and verified its SHA-256 and all six listed file hashes; all matched.

The ORIGINAL constants agree with the local accepted attempt in LEDGER_S2/ce286e9e/ucal_out_1001/h3.json: calibration plan, row, attempt ID, request SHA, stage-1 entry/status/summary SHA, stage-2 entry/status/summary SHA and zero evidence rereads. I independently hashed the r1 summary, e1 summary and original failure-record file; they match the constants.

The failure bytes contain phase=training, error="training time budget exceeded", failure_class=OTHER, failure_kind=time_or_authorization_limit, and the specified BoundaryError pre_step_check evidence with raised_by_check=true and update=30321.

2. B1 is closed by an executable verification.

The revised bind operation no longer expects a nonexistent view SHA in compute_u_v4's output. It revalidates the checked inputs, calls the frozen compute(snapshot, view) interface, compares the resulting output and report bytes, and checks last-attempt identities and retry counts against the view.

That is a sound way to establish agreement with the checked view while preserving the v4 output contract and u_approval_check_v2. The mismatched-output, changed-view and selected-attempt regressions address the original defect.

For implementation, compare the returned raw output and canonicalized report, matching the frozen CLI's serialization. Recalculation is reproducible for unchanged verified sources, not independently of mutable local policy or evidence: the H-arm path regenerates the handoff against current policy. A changed source or failed re-verification must refuse binding rather than be ignored.

3. B2 is closed before admission.

Eligibility now names the specific original plan, request, attempt, stage entries and accepted failure. A different plan or later timeout cannot qualify merely by sharing the row name or error text.

Preparation re-reads the original summaries and failure bytes before generating files, including the top-level training phase absent from the frozen projection. The ledger and stage retain structural checks against the same ORIGINAL constants. Together these close the overly broad exception and delayed phase check identified in round 1.

The implementation must preserve both checks: exact original-attempt validation and pre-admission file verification. Neither should be reduced to matching only the broad failure category.

4. The revised lifecycle and cap rules are consistent.

The three output rows require the amendment and exactly 36,000 seconds; they cannot fall through the ordinary six-hour branch. The extension applies once to the original out_1001 attempt, does not consume the infrastructure retry, and cannot renew after OOM. Later timeouts remain final stops.

The computation view removes only that original attempt and its extension ruling. It preserves later failures, never-started attempts, tier-B rulings, retry accounting and original attempt IDs. Refusing a view while the original attempt is still last resolves the earlier runs-map ambiguity.

Serial execution, ascending seed order and the existing pause-on-failure behavior remain appropriate. The 124,380-second proposed window still needs its separate execution approval and adequate expiry/margins.

5. Test obligations now cover the requested failure classes.

The revised tests cover original-only admission, exact cap enforcement, later timeout, numerical and learning-gate failures, pending/exhausted OOM retry, tier-B decisions, never-started rows, unresolved evidence, premature view requests and binding mismatches. They correctly retain transport/UNKNOWN handling without inventing a disconnect evidence definition.

During code review, verify that these exercise the actual preparation, ledger, stage, view and frozen U interfaces. In particular, assert that view construction preserves every non-exempt history and ruling, and that binding revalidation still establishes this relationship to the authoritative history. Tests should distinguish STOPPED_REPORT from refusal, while requiring no numeric U in either case.

6. Implementation details and frozen-file boundaries.

Carry the required entries_root through the exact configuration schema and preparation/validation calls; section 3.4 introduces its use although the opening configuration bullet mentions only the new v62 key.

Keep t-named modules distinct in imports as well as filenames. The same-process bind call must load the genuine frozen compute_u_v4 dependencies, not substitute t derivatives under their original module names. Preserve its existing module-location and pin checks.

The planned frozen-list checks and unchanged 2a suites are appropriate regression obligations. They are not yet evidence that a future implementation leaves 2a/2b/2c untouched.

7. U confirmation remains a separate decision.

The user-facing package must include the original timeout, approved exception, full history, computation view, successful check/binding and v6.2 exposure disclosures. The frozen U approval checker validates its existing contract; it does not validate the extension binding. The documented prerequisite must therefore be followed before presenting a numeric U for confirmation.

A successfully bound STOPPED_REPORT is still not a U approval. E remains blocked until a valid numeric U is confirmed through the existing process.

I performed only local read-only inspection and created only this response file. I executed no SSH, server, training, VPN or network command.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
