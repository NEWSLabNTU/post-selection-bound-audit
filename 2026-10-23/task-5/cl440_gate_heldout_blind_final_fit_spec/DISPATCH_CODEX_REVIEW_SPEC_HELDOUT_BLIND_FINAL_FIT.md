# Dispatch: independent review of the execution specification of the blind full-dev final fit (to a fresh Codex session)

Written 2026-11-20 23:33 (UTC+08:00) by the reviewer. Open a **fresh** Codex session — not the one that wrote the specification. Do not use the workflow skill, sub-agents or multi-agent orchestration.

## What this is

Before the nuPlan held-out recordings are read once, every parameter applied to them is fitted on the 40 development days, sealed and timestamped. The fit is blind (no performance it produces may be seen by anyone before the held-out read) and P_diff is fitted once. A parameter sealed wrongly cannot be refitted, and a performance number seen cannot be unseen. A specification of how this is executed with the existing code has been drafted. You review it. You write no code and run nothing.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server. Open no development label, per-window or per-day result table, ledger payload, split-list entry, held-out or sealed data, and no WOMD data. Specifications, code and reports may be read; carry no development result into your review. Write only the output file named below. Check each SHA-256 below first and stop if one differs.

## Files

Under review:

- `cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md` — `56e8065cb28fcb949061f2da35f32fb7777d32f0e84372105d05748d1943a289`

Governing (frozen; where the specification and a frozen text differ, the frozen text is right):

- `cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` — `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`
- `cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` — `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`
- `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` — `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`, and `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md` in the same folder
- the code and specifications listed in the specification's own Source register (verify the digests you rely on)

## What to look for

Only two kinds of finding matter. Report every one you find, with `file:line` on both sides:

- **A. A different number would be sealed.** Any step where an implementer following the specification would seal a calibration table, axis, coefficient, α, κ, λ, τ, grid index, SE, m, P_diff weight or standardiser different from what the frozen texts and the frozen code define; any place where the specification is silent or ambiguous on something that changes one of these.
- **B. A performance value could become visible.** Any path — log, stdout, stderr, exception, file name, file size, exit code, timing, digest of a small object, receipt field, access-log entry — by which a utility, gain, action rate, error summary, arm comparison, selected parameter, or "the selected row never acts" could reach the executor, reviewer or lead before the held-out read; and any readable field the specification allows that clause 11.6 does not.

Check in particular (state for each: confirmed, or wrong with evidence):

1. Section 2 step 3 and step 8: exclusion sets for evaluation rows, residual training rows, standardiser, ridge and N6 axes in the five-fold pass and in the K = ∅ refit, against clause 11.6 items 2 and 4 and `cl259_run.py`, `cl245_core.py`.
2. Section 2 steps 6–7: the threshold sample, the 12 rows, tie orders, the definition of m, the SE, and the N6-1se choice, against clauses 5.2, 5.3, 11.3, 11.6 item 3 and the policy registration.
3. Section 5: P_diff rows, weights (denominators taken on which population), standardiser, target, seeds and streams, optimiser, the step after which the state is saved, against clauses 6.1–6.2 and `cl162\core.py`. Is anything that affects the fitted parameters left to the implementer?
4. Section 6: the label-free apply against clauses 5.1, 6.3–6.9, 11.4, 11.16, 11.19, 11.21. Does any step need a label, or a quantity not sealed by the fit?
5. Section 4: take five rows of the static output audit of your own choosing plus the P_diff row, open the cited lines, and say whether the classification is right and whether any output of those functions is missing from the row.
6. Clause 11.14 item 3 asks that 7b verify the numeric thresholds and grid indices of each defined arm; clause 11.6 forbids reading selected parameter values before the held-out read. The specification resolves this by an in-process schema check with 7b seeing digests only. Is that reading supported by the frozen texts, or is it a conflict that must go to the lead?

## Four open items: give evidence, not a preference

For each, state what the frozen texts require, what they leave open, and the consequences of each option for a sealed parameter or a readable field.

- **O1.** The P10→P3 fallback count: counted once per (calibration table, window) lookup that the registered steps actually use, or over every window for every historical exclusion key as `cl259_run.py:216–229` does (including triples the new procedure never uses)? Does the choice also change when the double-empty stop fires?
- **O2.** The seal boundary. The server offers one account and no `sudo`. Do the frozen texts (exposure design lines 55 and 225; registration clause 11.6; clause 11.14) require an operating-system access separation between the fitting process and the people, or a process boundary plus the rule that nobody opens the sealed artifact, with its digest timestamped? Quote the sentences that decide it.
- **O4.** A real-data run that fails or is interrupted: (a) before any label is read; (b) after labels are read but before any parameter is sealed; (c) after the P_diff update loop has begun but before update 3,000; (d) after P_diff is sealed. For each, do the frozen texts permit a rerun with the same frozen code and seeds, and is a bit-identical restart of the P_diff loop "one fit" in the sense of clause 6.1? Quote what decides it; say where nothing decides it.
- **O3 / O5.** Only if you find a statement of fact in the specification's treatment that is wrong.

## What to deliver

Write `D:\Codex\2026-10-23\task-5\cl440_gate_heldout_blind_final_fit_spec\REVIEW_SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md`, in English:

1. Verdict in three lines.
2. Findings, numbered, each marked MUST (kind A or B) or SHOULD, each with the specification line, the frozen line, and the exact replacement text you propose.
3. The six checks above, one paragraph each.
4. The open items, as specified.
5. What you did not check.

Reply with the SHA-256 of the file and the list of MUST findings only. No style commentary; no safeguards beyond what the frozen texts require; no new tests.
