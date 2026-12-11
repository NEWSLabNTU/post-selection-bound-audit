# Package 1 self-check (v1)

> 中文摘要：第一批代码送审前的对抗性自查。
> - 每一类风险先写成通用规则，再列出应通过和应拒绝的用例，并标明对应的测试项（服务器测试结果中的键名）。
> - 自查中发现并已修正的问题列在最后。

Every row names the test (suite / test name, or the RESULTS key) that exercises it. "Real bytes" means the input was written by the real producer code on disk, not built by the test.

## A. Trainer v7

| Rule (class of defect) | Must pass | Must refuse / classify | Test |
|---|---|---|---|
| Numerics unchanged | formal standard = v6 without variant (state, result, recorder rows, rolling snapshots); qk_rms = v6 Q; diagnostic L = v6 L; FP64 fallback = v6 | — | trainer7b `BitwiseV7` |
| Attention never implicit | `attention` named | missing, unknown, conflicting with the variant | trainer7f `request_resolution_table` |
| Learning rate from the gate | listed, float, inside the universe | missing list, empty, duplicate, non-list, int member, outside the universe, not listed, string | same |
| Diagnostics stay diagnostic | v6 variant requests | variant without observation; observation without variant; a variant carrying a list; joint head | same |
| Refusal before any work | — | `build` is never called and no failure record is written | same (patched `build`) |
| One class per failure; the original exception is raised | each NUMERIC kind at its real site, with update and tensor names | every OTHER kind, including an exception inside the FLOPs measurement | trainer7f `numeric_kinds…`, `other_kinds`, `v0_prediction_kind…` |
| The class never masks the failure | — | a classifier bug gives OTHER/other_exception and the original error is raised | `classification_failure…` |
| Key set | v6 keys + 3 | timing keys never appear in a failure report | `failure_key_set_v6_plus_three…`, `check_report` |
| V0 counting does not change the ADE | bitwise equal to v2 `evaluate` | ADE overflow with finite predictions still gives the V0 kind | trainer7b `evaluate_bitwise_v2…` |
| Timestamps bracket the loop | UTC, before ≤ start ≤ finish ≤ after; start after the step-0 evaluation | — | trainer7b `training_timestamps…` |
| No GPU taken by tests | CUDA hidden before torch loads | — | every suite reports `cuda_visible: false` |

## B. Artifacts v7 (real bytes throughout)

| Rule | Must pass | Must refuse | Test |
|---|---|---|---|
| A complete run is checked as deeply as in v6 | raw and joint: curve, log, prefix success, recorder | missing or reversed timestamps, a non-UTC timestamp, a different attention, a variant, an observation, an unregistered learning rate, a request without attention, a head/stage mismatch | artifacts7 `complete_raw_joint…` |
| Recorder of a complete run | 20 rows of 32 indices; step-0 row; validations | truncation marker; a missing row; a partial line; a 31-index batch; no steps file | same (`recorder_*`) |
| Failure records from the real writer validate | loss, gradient, post-update and V0 (validation and step 0); GPU OOM; a prefix-allowance error | — | `real_failures_validate…` |
| Class, kind and evidence are bound to progress | — | 19 mutations (kind swap, class swap with tensors, shifted update, renamed tensor, zero count, failure detail disagrees, unknown kind, missing key, variant, attention, extra key, missing class, V0 point present, V0 without a non-finite result, V0 at the wrong update, OTHER with tensors, unknown OTHER kind, OTHER claiming NUMERIC, a non-finite validation row) | `record_mutations_refused` (the unmodified records pass in the same test) |
| C7 table, with real files | step-0 failure with no step-0 row; no files at all; a setup failure with only the failure row | lost step row, lost failure row, truncation, no diagnostics file, failure row differs | `recorder_failure_table` |
| Lost rows only for OTHER I/O failures | a real recorder disk failure (60 updates): 0 rows on disk, 50 updates completed, accepted as OTHER | the same files with the record claiming NUMERIC | same |
| Constants agree with the trainer | kinds, attentions, heads, keys | — | `constants_match_trainer` |

## C. Rule tools

| Rule | Must pass | Must refuse / decide | Test |
|---|---|---|---|
| U: smallest qualifying t_k within the budget | normal path; pending path with rulings that change U | not the smallest, above the budget, plan differs, SHA differs, no user words, rulings on the normal path, status inconsistent, undetermined, a non-candidate value, a missing / extra / unknown / absent ruling | rules `u_approval_paths` |
| Gates | full table | pair starting at the 4th evaluation (alarm); the 3rd not counted; a single spike is no alarm; a rescale; a short grid; NaN; no step 0; incomplete horizon | `run_gates_table` |
| Low end | ratio exactly 1.5 passes | above 1.5; the reference fails; another seed; the reference not at the top of the grid | `low_end_and_classes` |
| Classes | 13 rows | impossible stage combinations raise | same |
| Q lock | Q-a, Q-b (one failure decides it even with others unknown) | UNRESOLVED, STOP_REPORT, incomplete evidence after one reread, five runs | `lock_q_grid` |
| E-det | release only with bitwise identity, ≥1.2x on a shared window and ≥90% overlap | both D3 examples; a lossy sequence; another SHA; missing, non-UTC or unaccepted runs; a short sequence | `edet_examples_and_rules` |
| Selection | lowest mean; ties to the lower learning rate; joint | a failed seed excludes its learning rate; missing seeds make the cell wait; all failed; rows outside the grid, duplicated, unknown state, without a value, NaN | select `select_table` |

## D. Boundary v16, run v16, E entry

| Rule | Must pass | Must refuse | Test |
|---|---|---|---|
| Formal gate closed | — | any call | engentry `boundary_v16_closure…` |
| Closure lists v16/v7, not v15 | — | — | same |
| Run-written failure kinds | 8 exception types, mapped as in trainer v7 | — | `run16_failure_fields` |
| Plan consistency and the run equal to its row | L, joint, E-det (960), Q1 | 16 cases (U, attention, unknown row, learning rate, seed, list, updates, E-det length, grid, segment, duplicates, extra key, Q1 not at 1e-3, schema, int member) | `plan_table` |
| Q2 follows the lock | Q2b with its lock | lock says Q-a; no lock; plan grid differs; a lock on L | `q_lock` |
| K check is not weakened | — | malformed evidence SHA | `frozen_k_evidence_checked` |

## E. Problems found and fixed during self-check (before review)

1. The E entry's K check had dropped the diagnostic entry's per-evidence format check. That would have quietly weakened an obligation, so it was restored verbatim and a test was added.
2. The E-det segment was allowed only in branch Q. It applies to both branches; fixed.
3. Recorder evidence for run-written failures needs the finished worker's result, because the record holds no attention or step-0 value. Fixed: that case now takes both inputs.
4. When `on_validation` or the validation row fails, the record has a validation point the recorder does not. This is now accepted only for OTHER failures whose evidence phase is validation.
5. The test recorder cap was set to 64 MiB. A real failure snapshot is about 89 MB and would have been skipped, with a truncation marker written. The cap is now the design's 320 MiB.
6. Several files had been rewritten with CRLF line endings by a Windows text-mode patch. All files were normalized to LF; patches now write with `newline="\n"`.
7. The split suites could not import their shared module under `python -I`. Their sys.path is now explicit.
8. Stage v18's scheduler test relied on timing: it assumed the sibling run would be admitted before a fast failure. It failed once on the busy server. The scheduler behaved correctly: it paused before the second admission. The fake children now order themselves on the scheduler's own admission evidence (the sibling's directory), and the suite passed 5 times in a row (`st0540`).

## F. Not covered here

- The full E gate on real controls (walk, design test 7).
- The scheduler and the pause terminal.
- The evidence readback action.
- Codec v3, boundary v17, C9 and C10.

These belong to package 2.
