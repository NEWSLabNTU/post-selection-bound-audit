## Verdict

**Keep the deployment hold.** The merged stage handling, codec-identity correction, clipping implementation, and trainer-level exception-boundary fix look sound. However, the deployed worker still has a failure-accounting gap, the advertised prefix-storage limit is not enforced, and failure-evidence validation accepts an impossible positive test fixture.

This is a **static review of the supplied code and diffs**. I did not rerun the tests or independently inspect omitted baseline implementations.

## What is correct

- **Stage binding:** The visible changes consistently bind action entries, task roots, stage arguments, and training heads. `output_only` requires this chain’s reconciled, ordinary raw `COMPLETE` on the same phase plan—not a historical raw result.
- **Shared bundle:** Sharing the static bundle is reasonable. `remote.launch()` re-verifies its files for each launch, while task controls and output roots remain separate.
- **Codec identity:** `expected_identity()` now matches the described worker behavior: raw records `None`; output-only records the loaded codec’s SHA.
- **Training parameters:** The supplied trainer uses batch size 32, AdamW weight decay `1e-4`, epsilon `1e-4`, norm threshold 5, and the registered LR choices. Validation occurs every `updates // 20`; H=19,200 therefore gives 20 evaluations spaced 960 updates apart.
- **Clipping:** Nonfinite gradient elements fail before clipping. Ordinary clipping retains the original operation; the overflow branch reduces and scales in FP64. The optimizer-membership clipping set and frozen-codec gradient assertion are correct.
- **Selection and persistence:** Strict `<` preserves the earliest minimum. Update-specific checkpoint names, checkpoint-first/curve-last publication, and post-commit cleanup preserve the previous committed prefix on the normal training path.
- **Review-2 fixes:** The trainer’s setup, FLOPs measurement, loop, validation callback, and `_finish()` are now inside its exception boundary. `ordinary_clip_count` correctly uses `before > 5`.
- **Ground truth:** The evaluation call is `evaluate(model, v0, v0_targets, ...)`, and training passes `d0_targets` into `model.loss()`. Neither call substitutes another model’s predictions for ground truth. The actual ADE reduction and loss definitions are imported from omitted baseline files, so I cannot independently re-verify those definitions here.
- **Terminal versus evidence status:** Preserving a proven terminal outcome when optional failure evidence is invalid is appropriate. Such evidence must remain unusable as a training product.

# BLOCKING issues

## 1. The advertised prefix-storage cap is not actually enforced

**Locations:** `formal_training_run_v10.py::on_validation`; `formal_prefix_artifacts_v1.py::{record,record_failure}`

The worker checks:

```python
writer.record(summary, best_state)
used = sum(path.stat().st_size for path in prefix_root.iterdir())
require(used <= prefix_cap, ...)
```

This is **after** `record()` has written the new checkpoint and deleted obsolete checkpoints. It therefore does not bound peak storage during publication.

More importantly, `record_failure()` writes an unrestricted failure record and never checks `prefix_cap`. A failure between checkpoint publication and curve publication can leave two checkpoints, followed by a failure record containing:

- Every completed update’s loss/LR/β1 row.
- Every rescaling event.
- Accounting and timing.

At H=19,200, the loss history alone can exceed the **1 MiB** allowance reserved for the curve and failure record. The remote **16 MiB read cap** does not constrain what the worker writes.

Thus, `93,323,264` bytes is currently an advertised allowance, not an enforced maximum. This does not establish that every real run will exceed it; it establishes that the existing write paths do not uphold the promised limit.

There is also an authorization gap: the supplied launch tests successfully open approvals containing the process/readback scopes but **no prefix-storage allowance**, although the delivery explicitly requires that allowance in launch approval text.

**Suggested patch/check**

- Enforce the total allowance on the actual write paths, including temporary files, checkpoint overlap, and failure-record publication.
- Reconcile the failure-record size allowance with the retained histories. If the approved allowance is insufficient, obtain approval for a revised allowance rather than silently exceeding it.
- Include the promised storage allowance in launch approval and check that requirement consistently with the existing approval-scope checks.
- Test failure after new-checkpoint publication but before curve publication, using a production-horizon-sized failure history. Assert the maximum directory occupancy, not just its final size.

## 2. Failure accounting still stops before the deployed worker finishes

**Location:** `formal_training_run_v10.py::training_worker`

The trainer-level fix is correct, but its exception boundary ends when `train_s6()` returns. The worker subsequently performs operations that can fail:

- Rescaling-log consistency checks.
- `read_prefix()` and prefix/result checks.
- Deadline checks.
- Input-file `recheck()`.
- Final checkpoint serialization and comparison.
- Provenance serialization and the combined output-budget check.
- Final artifact writes.

None of these failures calls `writer.record_failure()`.

A concrete path is:

1. Training completes all updates and returns its complete histories.
2. The combined checkpoint + provenance + log exceeds `output_bytes`.
3. The worker raises.
4. Readback receives a failed task and a prefix, but **no failure record containing the completed histories and accounting**.

This is especially relevant because the complete rescaling-event list is duplicated in provenance as well as the log. A valid training trajectory can consequently fail at final output-budget enforcement.

The existing trainer finalization-failure test does not cover this worker-level path.

**Suggested patch/check**

Extend failure accounting through the existing worker’s post-training checks and artifact publication. Once training has returned, its result already contains the histories needed to construct the failed-progress record. Preserve the original exception if recording fails.

Add real-worker fault injections for:

- Post-training deadline failure.
- `rows.recheck()` failure.
- Combined output-budget rejection.
- Final artifact-write failure.

Each should retain a failure record showing the completed updates, available histories, and elapsed worker cost—not just a readable prefix.

## 3. Failure-evidence validation accepts contradictory and incomplete progress

**Locations:** `stabilization_artifacts_v1.py::validate_prefix_failure`; `test_stabilized_chain_v1.py::{EVENT,failure_files}`

The supplied positive fixture already demonstrates this defect:

```python
EVENT["update"] == 9560
record["last_completed_update"] == 4801
record["rescaled_steps"] == [EVENT]
```

That record is accepted as `FAILURE_PREFIX_EVIDENCE`.

The trainer appends a rescaling event before executing the optimizer update. Therefore, an event may legitimately refer to the **next attempted update**, one beyond `last_completed_update`. It cannot refer to update 9560 when the last completed update is 4801.

The validator currently checks only that `rescaled_steps` is a list with a matching count. It does not validate the event contents or their relationship to progress.

It also accepts records lacking `ordinary_clip_count`, accounting, and timing fields; loss rows need contain only `"update"`, with no loss/LR/β1 values. A failure-only record can similarly contain validation rows without checking their ADE values.

This makes the “valid failure evidence” designation materially weaker than the supplied progress/accounting specification.

**Suggested patch/check**

- Reuse the existing event checks for the complete `rescaled_steps` list.
- Bound event updates by the reached progress, allowing the one in-progress update where appropriate.
- Validate the required history/accounting fields, allowing `None` where setup has not yet produced a measurement.
- Check that validation progress is consistent with completed updates and the possible interrupted evaluation.
- Fix the positive fixture to contain an earlier event; retain the current future-event fixture as a negative test.

Keep the current terminal-outcome separation: contradictory optional evidence should become `FAILURE_PREFIX_EVIDENCE_INVALID`, **not undo an independently proven terminal outcome**.

# NON-BLOCKING issues and outstanding limitations

## 1. The U-selection deliverable remains unfinished

`candidate_u()` still assumes certified inputs; it does not establish the distinct required arms or complete schedules itself. The proposed frozen consumer is absent.

That is an acknowledged missing deliverable, not a new numerical defect. This package must not be represented as completing the entire registered U workflow. Before any U decision or formal-training configuration uses these curves, the consumer needs its separate review and the previously required identity, schedule, budget, and later-failure checks.

Also account for the existing result layout: successful curves have top-level `prefix_curve_sha256`, while failed curves are recorded under `prefix_evidence`.

The raw-`COMPLETE` prerequisite is implemented as disclosed. Its consequence is that **raw failure stops this chain before output-only runs**, even if raw has a useful prefix. Do not describe this workflow as supporting every two-prefix recovery scenario permitted by the arithmetic rule.

## 2. Successful prefix counters are not cross-checked

`validate_prefix_success()` checks validations, best selection, identity, and checkpoint identity, but does not compare the curve’s:

- `rescaled_count`
- `ordinary_clip_count`

against the final result.

The current writer supplies them correctly. Adding those two consistency checks would make the retained disclosure fields match the strength of the other success checks.

## 3. Clarify oversized-evidence behavior

The real remote collector **skips** oversized optional files because `snapshot()` raises and the collection tail catches the error.

The injected-wire test instead supplies an oversized encoded artifact directly to local acceptance, where it correctly causes `READBACK_FAILED`.

Both behaviors are defensible, but the documentation should distinguish them. The existing test does not establish that an oversized file on the server necessarily makes readback fail.

## 4. Preserve the stated evidence limits

The TinyModel tests are useful integration tests, but they do not establish native-model GPU behavior, real codec/model interaction, or production-sized storage/output bounds.

Once separately authorized, useful targeted checks are:

- Native-model checkpoint serialization consistency.
- CUDA RNG preservation and ordinary/overflow clipping behavior.
- Production-horizon artifact sizes and failure histories.
- Failure-record serialization when validation produces a nonfinite result.

## Bottom line

The main numerical and stage-merging changes look correct, and the previous trainer-local fixes are substantially implemented. **Fix the storage-bound enforcement, extend accounting through worker finalization, and reject contradictory failure progress before deployment.** The reported passing tests do not cover the first two gaps, and one positive fixture currently conceals the third.