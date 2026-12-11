## Verdict

**Keep the deployment hold.** The prefix-storage enforcement is substantially fixed, and the new exception boundary covers the listed **worker-side** finalization operations. However:

1. **B3 still accepts contradictory or incomplete failure evidence.**
2. **Parent-side candidate acceptance can still fail after completed training without preserving the completed progress in the failure evidence.**

This is a **static review of the supplied files and diffs**. I did not rerun the tests or independently inspect the omitted trainer, native-model, and baseline chain implementations.

## What is correct

- **B1 storage enforcement:** For the worker’s actual single-writer, flat-directory write paths, checkpoint, curve, and failure-record writes all pass through `_write()`. Its pre-write check includes existing pending files and the bytes of the new temporary file. This bounds publication overlap rather than merely checking the final directory size.
- **Storage arithmetic and approval:**  
  `2 × 46,137,344 + 1 MiB + 16 MiB = 110,100,480` bytes. The formula is correct, and common v17 now requires its approval text.
- **Commit ordering:** Checkpoint-first, curve-last publication and post-commit cleanup remain intact. A pre-write refusal does not remove the previously committed prefix.
- **Worker-side B2 fix:** `trained = result` occurs before the post-training log checks. The outer exception boundary then covers prefix reading, deadline checks, input rechecks, serialization, budget enforcement, and final artifact writes. The four supplied fault-injection results address the previously identified worker gap.
- **Success validation:** Cross-checking both prefix counters against the final result is correctly added.
- **Chain changes:** The visible version references are consistent. The patches do not visibly change the previously reviewed stage-binding or raw-success prerequisite.
- **Data flow:** The worker loads D0 and V0 targets through `load_targets()` and passes `d0_targets` and `v0_targets` separately into `train_s6()`. Nothing in these changes substitutes another model’s predictions for ground truth.

# BLOCKING issues

## 1. B3 still accepts impossible progress and missing accounting content

**Locations:** `stabilization_artifacts_v2.py::_record`, `validate_prefix_failure`

The new checks are materially stronger, but several remaining omissions undermine the “valid failure evidence” designation.

### A. Curve counters are not checked against the record when a record exists

The log-versus-curve count check is guarded by:

```python
if curve is not None and record is None:
    require(len(events) >= curve["rescaled_count"], ...)
```

Consequently, starting with the supplied real-worker failure fixture:

- Record: `rescaled_count == 1`
- Log: one valid event
- Curve: change only `rescaled_count` from 1 to 2

The evidence still passes. `_curve_shape()` accepts any nonnegative integer, and the record-present branch never compares that curve counter with the record or log.

The same general omission exists for `ordinary_clip_count`: a failure record can report fewer ordinary clips than its already-committed curve.

### B. Total log length does not establish when the curve’s rescaling happened

There is a more subtle contradiction even when all counts equal 1.

In the supplied real-worker fixture:

- Last completed update is 10.
- The committed curve reaches update 10 and reports one rescaling.
- The actual event is at update 2.

Move that sole event to **update 11**, and update its existing log reference consistently. The validator accepts it because update 11 is allowed by `last + 1`.

Allowing an event at the next attempted update is correct. But **this particular evidence is impossible**: the curve committed at update 10 already claims one rescaling, whereas the entire returned log places its only rescaling after that curve.

The existing future-event test moves the event beyond `last + 1`; it does not cover this contradiction.

### C. Accounting contents and phase-dependent availability remain unchecked

This condition:

```python
record["accounting"] is None or isinstance(record["accounting"], dict)
```

accepts:

- `accounting = None`
- `accounting = {}`
- An arbitrary dictionary unrelated to the trainer’s accounting

even for `worker_finalization`, after all training has completed.

Similarly, `training_seconds = None` is accepted at that phase. The required keys now exist, but the validator does not establish that the completed run’s available measurements were retained.

The synthetic full-chain positive fixture still uses `accounting: {}`, so it does not test this requirement.

`ordinary_clip_count` also has no progress upper bound: an otherwise valid record with ten completed updates can report millions of ordinary clipping operations.

### D. A nonfinite validation can be followed by completed updates

The last validation may contain a nonfinite marker whenever `phase == "training"`. It is not required to be the validation at `last_completed_update`.

For example, with interval 960, a failure-only record can claim:

- `last_completed_update = 4801`
- A complete loss history through 4801
- Five validation rows, with `"NaN"` at update 4800

That passes `_record()`. But the deployed validation/prefix path rejects the nonfinite evaluation at 4800; it cannot then complete update 4801.

### Suggested patch/check

Keep the existing optional-evidence design, but complete its consistency checks:

- Bound counters by the progress at which they were recorded.
- Require committed curve counters not to exceed the corresponding failure-record counters.
- **Whenever a log is returned**, compare the curve’s `rescaled_count` with the number of logged events **at or before the curve’s last validation update**, regardless of whether a failure record is present.
- Validate the accounting structure actually emitted by trainer v5 and its availability at each phase. Preserve legitimate cases such as setup-time missing measurements and the worker’s deliberate `job_seconds=None`.
- Permit a nonfinite validation marker only at the update where evaluation failed—not before subsequently completed updates.

Add the counter-regression, update-11 event, empty completed-accounting, and stale-nonfinite-validation cases as negative tests. Keep positive tests for a genuine interrupted evaluation, a nonfinite evaluation at the failure boundary, and a legitimate event at `last + 1`.

**This does not require making optional logs mandatory.** Internal contradictions can still be rejected when a log is absent; detailed event checks can remain conditional on its return.

As already implemented correctly, invalid evidence must not undo an independently certified terminal outcome.

## 2. Failure accounting still stops before parent acceptance finishes

**Locations:** `formal_training_run_v11.py::{training_worker,accept_candidate,run}`; failed-task readback collection

The worker-specific fix is correct. The remaining gap is outside that boundary:

```python
candidate = bounded_call(training_worker, (scope, deadline), deadline)
return accept_candidate(scope, candidate, deadline)
```

The worker checks:

```python
artifact_bytes <= output_bytes
```

But `accept_candidate()` subsequently checks:

```python
candidate["artifact_bytes"] + len(encoded_receipt) <= output_bytes
```

Let:

- `A` be the worker’s checkpoint + provenance + log bytes;
- `R > 0` be the completion receipt size;
- `C` be the output cap.

For any candidate satisfying:

```text
A ≤ C < A + R
```

the worker finishes successfully and returns `CANDIDATE_WRITTEN`, but the parent rejects it. No worker exception handler runs, and `accept_candidate()` does not write a failure-progress record.

The completed histories and accounting exist in the pending provenance on the server, but the disclosed failed-task collector returns only the optional curve, failure record, and rescaling log—not that provenance. Thus the failed readback again lacks the completed progress/accounting record.

A completion-receipt write failure has the same bookkeeping gap.

This is an existing executable rejection path, not a claim that the proposed native run will necessarily land near the byte cap.

### Suggested patch/check

- Include the completion receipt in pre-publication output-budget accounting, rather than discovering that shortfall only in the parent.
- Ensure parent-acceptance failures preserve the already-written completed histories and cost in the existing failure-evidence workflow.
- Add a test that takes a real worker candidate through `accept_candidate()`, injects receipt-budget rejection and receipt-write failure, and verifies:
  - no accepted completion is produced;
  - completed progress remains available to failed-task readback.

The supplied “worker-to-acceptance” tests exercise the artifact validators, not this parent receipt-publication path.

# NON-BLOCKING issues

## 1. “Never mask the original exception” is broader than the implementation

The outer handler catches `BaseException`, but failure-record errors are caught with:

```python
except Exception as record_error:
```

A `BaseException` raised during failure recording would replace the original exception. Ordinary serialization and filesystem exceptions are handled correctly.

Either catch `BaseException` for this explicitly best-effort recording operation or narrow the stated guarantee. This is not the reason for maintaining the hold.

## 2. The formula test does not assert the advertised numerical constant

This assertion:

```python
self.assertEqual(prefix.storage_cap(46137344),
                 art.prefix_storage_bytes(46137344),
                 110100480)
```

uses `110100480` as the **failure message**, not as a third value to compare.

The formulas currently are correct. Add a separate assertion against `110100480`; the present test only establishes agreement between the two implementations.

## 3. Clarify “never returned” in the mandatory storage text

`storage_scope()` describes checkpoints, the curve, and the failure record, followed by “never returned.” In fact, the curve and failure record can be returned.

The separate readback approval scope makes the intended behavior apparent, but the mandatory wording should say that **prefix checkpoints remain server-only**, while curve/failure metadata may be returned under their existing caps.

## 4. Preserve the stated method and evidence limits

- The trainer and native-model sources are not included here. I cannot freshly verify AdamW settings, the exact LR/β1 schedule, initialization/RNG separation, FP64 clipping arithmetic, or the ADE reduction. These remain previously reviewed, unchanged-baseline conclusions.
- The visible success validator checks batch size 32, FP32, the requested identity and horizon, 20 scheduled validations, and earliest-minimum selection.
- CPU/TinyModel tests do not establish native-model GPU behavior or genuine codec interaction. The H=19,200 size test uses a synthetic history.
- The frozen U consumer remains a separate unfinished deliverable. Raw failure still prevents this chain from running output-only; this is correctly disclosed and is not a new defect in this patch.

## Bottom line

**B1 is fixed for the actual worker write paths. The worker portion of B2 is fixed. B3 is not yet complete, and parent acceptance retains an end-to-end failure-accounting gap.**

Under the stated one-re-review rule, retain the hold and return these remaining blockers to the user for a decision.