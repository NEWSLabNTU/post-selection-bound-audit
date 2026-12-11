# Dispatch: draft the execution specification of the blind full-dev final fit, the single P_diff fit and the label-free apply entry for the nuPlan held-out read (to a fresh Codex session)

Written 2026-11-20 23:03 (UTC+08:00) by the reviewer. Open a fresh Codex session. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

## What this is for

The nuPlan held-out registration (second round) is frozen. Before the held-out recordings may be read (an approval called "7b", not yet given), every parameter that will be applied to them must be fitted on the 40 development days, sealed and timestamped: for each of the three formal systems, the C-med calibration table, N6 and its derived arms (N6-1se, M1, M2), S, and the difficulty score P_diff. The held-out split is read once; a parameter fitted wrongly cannot be refitted afterwards.

Two properties make this fit unusual, and both are scientific constraints:

- **It is blind.** The fit uses development labels, but nobody — executor, reviewer, lead — may see any performance it produces: no utility, gain, action rate, error summary, arm comparison, selected parameter value, or the flag "the selected row never acts". Only a closed list of run fields may be read before the held-out read.
- **It is single.** P_diff is fitted once per system, with no inner search, and no P_diff output on development data is ever read.

You write the document that says exactly how this is executed with the existing code. You write no code and run nothing.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server. Open no development label, per-window or per-day result table, ledger payload, split-list entry, held-out (confirmation) or sealed data, and no WOMD data. Specifications, code and reports are fine to read; where a report states development results already delivered earlier, you may read it but must not carry any such number into the specification. Write only the output files named below. Check each SHA-256 given here first and stop if one differs; record the SHA-256 of every other file you rely on.

## Sources

Governing (in this order; where they differ on a rule, do not choose — list the conflict under "Open"):

1. `cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` — `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`. The clauses that define this task: 2.1–2.4; 6.1–6.3; 9.4; 11.3; 11.4; 11.6; 11.14 (the 7b evidence list); 11.16; 11.19; and the rulings they cite.
2. `cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` — `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`, section 7 item 2 and the sentence on separately authorised fits in its scope section (what may be visible outside the deployment process).
3. `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` — `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`, and `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md` in the same folder (folds, the 12-row threshold grid, G_direct's standardisation, network, sampling and seed derivation, no gradient clipping).
4. `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` — `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254` (N6); `cl253_swap_information_final_and_cg_f1\SPEC_CL253_v1_1.md` — `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154` (S); the CL290 design for M1, M2 and N6-1se in `cl290_own_swap_override\`.

Code to bind (find the frozen copies, record SHA-256, cite `file:line`): `cl259_run.py`, `cl259_core.py`, `cl253_core.py`, `cl245_core.py`, `cl243_core.py`, `cl244_core.py`, the CL290 runner, the policy-pipeline code in `cl162_policy_pipeline_code\` that trains G_direct, the development-truth access tool `check_split` and the access-log rules that govern it, and the tools that produce the label-free ledgers and F0 features for a new set of recordings (the CL131 / CL133 toolchain).

## What the specification must settle

1. **Inputs and identities.** For each of the three formal systems (seeds 20261006, 20261007, 20261008): checkpoint, development ledgers, feature tables, fold table, window lists, weights. How each is bound. Which machine holds them (state what the records say; do not guess).
2. **The five-fold selection and the final refit**, step by step as clause 11.6 orders them, mapped to the existing functions: which function, called with which exclusion sets, on which rows; where the existing development runner already does this and where it differs (for example: the final step with empty K over all 40 days; thresholds carried as numbers, not re-derived as quantiles; the stop when both the P10 and the P3 bucket are empty, clause 2.1).
3. **What is sealed**, as a closed list with a schema: calibration tables, constants, axes, coefficients, α*, κ*, λ*, the numeric τ and original grid index of every defined arm, the SE of a defined N6-1se or its undefined status with m and reason, the internal candidate tables. Where it is written, with which permissions, and how its digest is taken without anyone reading its content.
4. **What may be read before the held-out read**, as a closed list (clause 11.6: exit status, code and input/output SHA-256, per-fold counts of vehicle-days / recordings / windows, the number of P10→P3 fallbacks, non-finite flags, m). For every log line, stdout line, exception message and report field of the existing code: is it inside or outside that list? Everything outside must be shown to be unreachable from the blind entry — this is the hardest part; treat it as the main deliverable. Note that a +∞ threshold or an "all abstain" flag leaks a selection.
5. **P_diff**: the single fit per system exactly as clauses 6.1–6.2 define it (rows, weights, features, target, network, optimiser, steps, batch, seed derivation), mapped to the G_direct code with every difference stated; what is sealed; that no development output of P_diff, including its own training loss or accuracy, is written anywhere readable.
6. **The label-free apply entry** for held-out recordings: its inputs (label-free ledgers and features of the held-out recordings, the sealed parameters), what it computes (corrections, gate scores, actions for every arm, P_diff scores, the W-reference candidate pools), what it seals before labels are joined, and the proof obligations that it reads no label. It is specified here and executed only after 7b.
7. **Development-truth access.** Which accesses of development labels this task makes, through which tool, how each is logged, and how that interacts with the formal access log that the nuPlan noise-control task (CL286) binds by digest. State the facts from the files; if the two tasks cannot both proceed without one rebinding the other's log digest, say so under "Open".
8. **Label-free checks before the blind run**: what can be verified on stand-in labels or on arithmetic identities without seeing any development performance (for example: fold membership counts, exclusion-set correctness on synthetic rows, that the blind entry's readable output matches the closed list byte for byte on a stand-in run, that refitting with K empty reproduces a hand-computed table on synthetic data).
9. **Failure handling.** What stops the run; what a stop may reveal; whether a stopped blind fit may be rerun (it uses only development data, which has been read before, but a rerun after a visible failure must not become a way of seeing results).

Nothing in the specification may add, drop or alter an arm, grid, tie order, tolerance, threshold rule, weighting, random seed derivation or reading. Where the frozen texts leave an implementer a choice that changes a sealed parameter or a readable field, do not fill it in: list it under "Open" with `file:line` on both sides.

## What to deliver

Write to `D:\Codex\2026-10-23\task-5\cl439_heldout_blind_final_fit\out\` (create it):

1. `SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md`, in English, with sections for items 1–9 above, an **Inventory** (each existing piece of code: what it implements, at which frozen version, what of clause 11.6 or 6.1–6.2 it does not yet do), **To write**, **Open**, and a **Source register** with SHA-256.
2. `NOTES_FOR_REVIEWER_HELDOUT_BLIND_FINAL_FIT.md`: what you could not establish from the files, and the five places where an implementer is most likely either to seal a different parameter from the registered one or to let a performance number become visible.

Reply with the two SHA-256 values and the "Open" list only. No style commentary, no extra safeguards beyond what the frozen texts require, no tests beyond item 8.
