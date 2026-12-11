## Scope and conclusion

This is a static re-check of the pasted material, not an independent execution or authentication of the server evidence; the supplied test log reports 24 passing tests. Unless otherwise indicated, filenames below are relative to `cl107_formal_v3/`.  
**Evidence:** `test_results/WSL_TESTS_CL107_r5b.txt:28–31`.

**The content-equivalence wording is substantially repaired. Three distinctions remain important: the PSS gate still lacks a reliable timed-interval coverage check; the launch checker checks agreement between supplied documents without fully establishing their common provenance; and the evaluation supplement still refers to an undefined headroom specification.** None of those defects, by itself, invalidates the historical content-equivalence results.  
**Evidence:** `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:13–18,34–37`; `job_prerun.py:414–424,456–499`; `check_launch_vs_prerun.py:66–96`; `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:16–22`.

## R1. Disposition of every v6 finding

| Finding | Status | Evidence and explanation — one sentence each |
|---|---|---|
| **E1** | **FIXED** | The definition now requires an absolute `h5_path` resolving to the corresponding new file, explicitly distinguishing that from literal pathname spelling (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:16–18`). |
| **E2** | **FIXED** | “Data bytes” now expressly means logical dataset-value bytes, including length-prefixed variable-length strings, rather than HDF5 storage layout (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:14`). |
| **E3** | **FIXED** | The generator replaces `v3_freezable` with narrowly defined `evidence_complete`, rejects failed or wrong-root/mode verification, and resolves and validates the SHA-bound shared order-only output once (`make_addendum.py:169–195,213–245,329–338`). |
| **A1** | **FIXED** | The proposed operative signature accepts the identified new artifacts only within the content-equivalence scope, preserves original acceptance conditions, and expressly excludes ring ③ certification and training authorization (`FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:82–88`). |
| **C1** | **PARTLY FIXED** | The audit addresses effective fetch/collate behavior and `train_shuffle`, but server sampler/FIFO information remains record-only and cannot yet establish optimizer-facing order equivalence (`SOURCE_AUDIT_C1_P1.md:74–108`; `job_prerun.py:373–391`; `FORMAL_RUN_APPLICATION_v3_DRAFT.md:107`). |
| **P1** | **PARTLY FIXED** | The H5-content limitation is now explicit, but the model-omission reasoning remains conditional and the executable output still asserts the unaudited “torch RNG only” conclusion (`PRERUN_REQUEST_DRAFT.md:81,118`; `SOURCE_AUDIT_C1_P1.md:42–68`; `job_prerun.py:369`). |
| **P2** | **PARTLY FIXED** | The new mandatory check detects ordinary launch-versus-input differences, but does not establish that its verdict, identity, configuration and job all belong to the same approved prerun (`FORMAL_RUN_APPLICATION_v3_DRAFT.md:117–129`; `check_launch_vs_prerun.py:66–96`). |
| **P3** | **PARTLY FIXED** | Exceptions, already-dead threads, incomplete observations and insufficient total counts now prevent confirmation, but observations completed outside the timed interval can still satisfy the count gate (`job_prerun.py:150–159,456–499`). |
| **P4** | **FIXED** | The request now accurately distinguishes reading the bound old manifest from modifying the old run or loading its checkpoints (`PRERUN_REQUEST_DRAFT.md:79`). |
| **V1** | **PARTLY FIXED** | The descriptive-only safeguards are adopted, but “same as oracle headroom” remains an unresolved reference because the supplied protocol and framework excerpts do not define that estimand (`EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:12–22`; `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:21–28`; `RESEARCH_CLAIM_FRAMEWORK_v1.md:78–89`). |
| **V2** | **FIXED** | The ambiguous learning-curve proposal is excluded, consistently with the user’s ruling (`EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:24–26`; `RULINGS_2026-11-08_0030_eval_side.md:3–11`). |
| **V3** | **FIXED** | The grouping wording now explicitly covers every window and action row, required inner/outer splits and fitted preprocessing, while retaining the cross-day dependence qualification (`EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:30–38`). |

## R2. PSS validity and `workers4_confirmed`

### What the repair does prevent

For records produced by this sampler and consumed by this verdict function:

- **A recorded sampling exception:** cannot support confirmation, because `error is None` is required.
- **A thread already dead when `stop()` is called:** cannot support confirmation, because `alive_at_stop is True` is required.
- **Any incomplete observation:** cannot support confirmation, because `incomplete == 0` is required.
- **A total sample count below `expected_min_samples`:** cannot support confirmation.

An invalid PSS record from **either** workers setting produces `inconclusive` before the speed/memory comparison.  
**Evidence:** `job_prerun.py:144–159,475–499`.

### [BLOCKER — P3 residual; before relying on confirmation] Total count is not timed-interval coverage

A thread can remain alive without making useful sampling progress, and `stop()` waits for an in-flight sample to finish; that sample then increments `samples`, even if it finishes after the timed interval. Neither observations nor the timed interval have timestamps in the validity record.  
**Evidence:** `job_prerun.py:456–499`.

A concrete static counterexample is:

1. For `wall_s=10` and interval 1, the required count is 9.
2. Eight complete observations finish during the timed interval.
3. A ninth observation stalls, remaining in progress when `stop()` is called.
4. It eventually completes successfully after the interval; `join()` returns.
5. The record has nine samples, no error, no incomplete observations and `alive_at_stop=True`, so `valid=True`.

If the speed and memory comparisons also pass, this can produce `workers4_confirmed`, despite having fewer than the required nine completed observations inside the timed interval. This is a code-path counterexample, not an observed server failure.  
**Evidence:** `job_prerun.py:160–167,468–499`.

There is also no explicit alignment check between the sampler’s lifetime—from the `just_before` hook through the return of `loader_pass()`—and the returned `wall_s`. The tests exercise count/error behavior, but their helper deliberately permits sampling duration and supplied `wall_s` to differ.  
**Evidence:** `job_prerun.py:414–424`; `tests/test_cl107.py:249–299`.

### Is the formula reasonable?

**Yes, as a predeclared minimum-count heuristic; no, as sufficient evidence of interval coverage.** The minimum of three rejects very short or poorly sampled runs, and the subtraction permits a small scheduling deficit; however, the loop waits one interval **after** each observation, so observation overhead can also make the rule conservatively reject otherwise useful long runs.  
**Evidence:** `job_prerun.py:475–499`.

The minimal remaining repair is to bind observations to the measurement interval using monotonic timing, exclude post-interval completions from the required count, and predeclare acceptable endpoint/gap coverage. A stalled observation must not become valid coverage merely by completing during `join()`. This remains sampled-memory assurance—not a claim to observe a continuous peak.  
**Evidence:** `job_prerun.py:487–499`; `PRERUN_REQUEST_DRAFT.md:116`.

## R3. Model omission and the “only false failures” argument

### The argument is conditional, not an unconditional guarantee

**For formal dataset-index order**, the authors’ second argument is sound **if** the old and v3 model constructors have identical ordering-relevant effects, and old/new dataset construction has equivalent ordering semantics: both formal executions then apply the same model-state transformation before the same effective shuffle. The source excerpt establishes the call order, but matching application-source SHAs alone does not establish all runtime behavior or all relevant constructor inputs.  
**Evidence:** `rev10/src/train_entry.py:663–674`; `SOURCE_AUDIT_C1_P1.md:42–47,65`; `FORMAL_RUN_APPLICATION_v3_DRAFT.md:40–58`.

**The prerun itself compares the sequence it actually constructs.** Passing that comparison establishes equality of that sequence with the bound old manifest; it does not independently establish the sequence that would result after adding the omitted model construction.  
**Evidence:** `job_prerun.py:320–323,329–370`; `rev10/src/train_entry.py:673–679`.

Two statements in the audit therefore need qualification:

- Consuming NumPy randomness does not, as a general logical rule, guarantee a different resulting permutation; a matching output also does not prove that no RNG state was touched.
- Different pre-build state hashes establish different states at that point, not uniquely that omitted model construction caused the difference.

The formal path also includes `apply_gpu_allocator_limit()` after seeding, while the prerun’s shown sequence omits it, so the diagnostic should not assert a unique cause without checking the relevant preceding paths.  
**Evidence:** `SOURCE_AUDIT_C1_P1.md:48–52,64–68`; `rev10/src/train_entry.py:665–674`; `job_prerun.py:345–356`.

### [MAJOR — C1/P1 residual] A passing manifest check can coexist with different optimizer-facing order

There is a concrete **conditional** path that the present checks do not reject: the server loader reports non-FIFO delivery, such as `in_order=False`, while the dataset-index manifest matches. With completion-order delivery, changing worker count or I/O timing can change delivered batch order even though the underlying index sequence is unchanged; `loader_record` merely records the setting, and neither identity nor workers confirmation rejects it. This is not a claim that the actual server setting is false.  
**Evidence:** `SOURCE_AUDIT_C1_P1.md:105–108`; `job_prerun.py:320–323,373–391,430–433`; `FORMAL_RUN_APPLICATION_v3_DRAFT.md:107`.

Thus:

- The user’s release is sufficient to **proceed with the separately authorized diagnostic prerun**; model-before-shuffle alone is not a reason to insist on model construction in that prerun.
- It is not a proof that a prerun pass guarantees identical optimizer-facing order.
- Before making that stronger claim, inspect and approve the actual sampler/FIFO/class/collate record, together with the audited fetch path.

**Evidence:** `SOURCE_AUDIT_C1_P1.md:62–70,74–108`; `job_prerun.py:373–391`.

### [MINOR — P1 wording] Remove the remaining categorical RNG statement

Replace “torch RNG only” in the emitted build note and request disclosure with the audit’s actual conclusion: no NumPy-random call was found in the reviewed application constructors, third-party constructor internals were not fully audited, and the prerun omits construction. Likewise, describe unequal state hashes as evidence requiring diagnosis, not proof of one cause.  
**Evidence:** `job_prerun.py:369`; `PRERUN_REQUEST_DRAFT.md:118`; `SOURCE_AUDIT_C1_P1.md:42–52,66–68`.

## R4. Does the launch checker establish the intended binding?

### What it correctly checks

With a coherent, authenticated set of prerun inputs, the checker:

- binds `identity.json` to the supplied configuration’s SHA;
- requires the two success states;
- compares ordered root records, allowing only `basis.sha256` differences;
- compares configuration fields, allowing only the two specified frozen-SHA differences.

Ordinary changes to workers, configuration source bindings, artifact SHAs or file-list SHAs in those comparisons are rejected.  
**Evidence:** `check_launch_vs_prerun.py:69–96`.

### [MAJOR — P2 residual] Individually hashed inputs are not necessarily one tested run

The checker does **not** establish these relationships:

| Required relationship | Present behavior |
|---|---|
| Workers verdict → this identity/configuration/job | Only the verdict’s `state` is checked. |
| Identity/configuration → supplied `job.json` | The identity binds the config SHA, but not the job; the checker uses only the job’s `roots`. |
| Job → approved prerun implementation and measurement specification | The job’s code bindings and other measurement settings are not checked. |

**Evidence:** `check_launch_vs_prerun.py:69–96`; `job_prerun.py:323,430–433`.

Consequently, a confirmed verdict from another or older prerun can be substituted without failing this check. Likewise, a different job whose roots match the launch can be supplied alongside an unrelated passing identity/configuration pair. Providing correct SHA arguments for all those files fixes their individual bytes; it does not establish their relationship.  
**Evidence:** `check_launch_vs_prerun.py:36–42,69–96`.

**Minimal closure:** either verify a common approved job/evidence bundle in this checker, or add an explicit approval-time provenance check that binds the job SHA, approved prerun code/rule, identity, configuration and verdict together. Adding job/config/identity references to the emitted records is one straightforward implementation; rev10 need not change.  
**Evidence:** `FORMAL_RUN_APPLICATION_v3_DRAFT.md:119–129`; `job_prerun.py:323,430–433`.

### [MINOR — P2 checker contract] The frozen markers are checked only when different

If a launch configuration retains exactly the prerun’s concrete frozen SHAs, those paths are absent from `diff_paths()`, so the checker never requires `MADE_AT_START_FROM_THE_FILE_LISTS`. Require both launch markers unconditionally, in addition to allowing only those differences.  
**Evidence:** `check_launch_vs_prerun.py:61–63,87–96`; `FORMAL_RUN_APPLICATION_v3_DRAFT.md:128`.

Also, the checker’s full-SHA regex establishes syntax, not that a signature exists; the application’s separate actual signed-addendum binding must remain operative.  
**Evidence:** `check_launch_vs_prerun.py:85–86`; `FORMAL_RUN_APPLICATION_v3_DRAFT.md:77`.

## R5. Evaluation-side registration

### (a) Consistency with headroom is not yet verifiable

**The supplied excerpts do not define \(H_d\) or oracle headroom.** They specify population and weighting principles, candidate-pool rules, and a descriptive headroom-related analysis, but not the full headroom action set, loss or aggregation formula. The supplement’s “same as oracle headroom” reference therefore cannot yet establish consistency. My v6 minimal wording depended on an identified headroom definition; copying it verbatim does not supply the missing definition.  
**Evidence:** `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:21–28`; `RESEARCH_CLAIM_FRAMEWORK_v1.md:78–89`; `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:16–22`.

### [BLOCKER — V1/F2; eval-side freeze] Pin the referenced estimand and its implementation specification

Before freezing, define these inline or bind an existing specification by **file, SHA and section**:

1. **Headroom formula and action set:** exact admissible interventions, eligibility, candidate construction, abstention, and whether extrema are exhaustive or over an evaluated subset.
2. **Loss and baseline:** exact loss functional, prediction horizon, units/normalization, model/checkpoint/seed combinations and \(S_0\).
3. **Window population:** applicable dev/confirmation populations, native-filter treatment, exclusions and structural-zero windows.
4. **Aggregation:** exact within-day recording/window weights and denominators, and whether extremization occurs before aggregation; vehicle-day equal weighting alone does not define these.
5. **Failure/missingness handling:** treatment of failed actions, partially evaluated windows/days and the complete paired population entering Spearman correlation, without silently converting failures to zero.
6. **Reporting and validation:** fixed combinations, ties/constant cases, dependence/precision reporting—or an explicit point-estimate-only policy—and the validation plan for extrema, weights, zeros and missingness.

These are completions of the supplement’s existing references and safeguards, not permission to choose a favorable definition after seeing results.  
**Evidence:** `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:16–22`; `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:21–28`; `RESEARCH_CLAIM_FRAMEWORK_v1.md:80–89`; `RULINGS_2026-11-01_1614_F2_T7_values.md:15–17`.

For example, **if intended**, a common action set and loss could define window headroom by maximizing loss reduction and worst loss by maximizing loss increase, followed by the same explicitly specified day aggregation; that is a proposed completion, not a definition established by the supplied protocol.  
**Evidence:** `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:16–18`; `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:21–28`.

### (c) Grouping is consistent; F2 completion remains necessary

The vehicle-day minimum grouping is consistent with protocol §1: it prevents within-day split leakage without pretending to remove shared vehicle/date dependence. The qualification also correctly reserves coarser grouping for the predeclared dependence-handling route, rather than a post-result preference.  
**Evidence:** `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:34–38`; `STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:23–24`.

Before freezing, identify the frozen fold assignment or deterministic generation specification and the corresponding leakage-validation plan, including fitted preprocessing and every required inner/outer split. F2 requires **method specifications and validation plans before training**, with the corresponding validation completed **before D2 application**; it does not require every validation execution to be completed before training. The current file expressly remains an unfrozen draft.  
**Evidence:** `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:8,34,40–46`; `RULINGS_2026-11-01_1614_F2_T7_values.md:15–17`.

## R6. Scope of the signed equivalence addendum

**Yes—the proposed operative wording is now appropriately scoped.** It accepts the SHA-identified new H5/file-list artifacts within the defined content-equivalence scope, preserves historical acceptance conditions including 0001/0008, and expressly excludes ring ③ certification and training authorization.  
**Evidence:** `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:13–18,34–39,84–88`.

When producing the signed version, reconcile the opening draft/no-recognition language with the operative acceptance and complete the signature record; simply renaming the present draft would not do that. Ring ③ may remain pending because the proposed signature expressly says so.  
**Evidence:** `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:3,7,78,82–93`.

## BLOCKERs by requested action

- **(i) Starting the prerun: none for a separately authorized diagnostic execution.** Its current `workers4_confirmed` must not be relied on for formal-training approval until the remaining P3 coverage defect is closed; fixing it before execution is preferable.  
  **Evidence:** `PRERUN_REQUEST_DRAFT.md:1–3`; `job_prerun.py:487–499`.

- **(ii) Signing the equivalence addendum: none**, provided the actual signed version is finalized with the scoped operative wording and bound artifact table.  
  **Evidence:** `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:34–35,82–93`.

- **(iii) Freezing the eval-side registration:**
  - Complete and bind the missing \(H_d/L_d\) action-set, loss, population, aggregation and correlation specification.
  - Identify and freeze the corresponding F2 method/validation plan, including the OOF fold specification, rather than leaving references to unspecified procedures.  
  **Evidence:** `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md:16–22,34,40–46`; `RULINGS_2026-11-01_1614_F2_T7_values.md:15–17`.