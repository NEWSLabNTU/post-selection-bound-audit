## Verdict

**Keep the deployment hold.** The two principal numerical/persistence fixes from the previous review are correctly implemented. The main remaining local defect is the incomplete exception boundary around failure accounting. Required failed-run evidence and deployment enforcement also remain unfinished.

This is a static review; I have not independently rerun the reported 12 tests.

## What is correct

- **Initialization:** The copied initializer matches the supplied original function. The fixed application order provides head-independent backbone, decoder, and query initialization while excluding the frozen codec. Using `torch.default_generator.manual_seed()` fixes the CUDA-reseeding defect for these CPU-constructed modules.
- **Clipping:** Nonfinite gradient elements fail before clipping. The overflow fallback reduces and scales in FP64 before storing gradients back in FP32, preserving direction. The clipping set follows optimizer membership, with the codec-gradient assertion.
- **Hyperparameters:** Batch size 32, AdamW weight decay `1e-4`, epsilon `1e-4`, norm threshold 5, registered LR grids, and the existing update-based OneCycle schedule are reflected correctly.
- **Loss and metric:** Raw/output-only use SmoothL1; joint uses unnormalized latent MSE plus twice trajectory loss, as disclosed. **V0 ADE is computed against `v0_targets`—ground truth, not another model’s predictions.** Aggregation is record-weighted, including partial batches.
- **Selection:** Validation occurs every `updates // 20`; strict `<` retains the earliest checkpoint on ties.
- **Persistence:** For the supplied training path, update-specific checkpoint names, curve-last publication, and post-commit deletion fix the previous two-file transaction bug.
- **U arithmetic:** Given two properly certified prefixes, candidate endpoints, the last-25% window, strict `<1%`, negative-improvement disclosure, and budget filtering are implemented correctly.
- No B access appears in these files. Actual dataset membership enforcement remains outside the supplied implementation.

# BLOCKING issues

## 1. Failure accounting does not cover the full training lifecycle

**Location:** `formal_s6_train_v5.py`, `train_s6`

Only `_loop(...)` is inside the `try`. These operations are outside it:

- Initial `check()`.
- Model construction and `.to(device)`.
- Optimizer/scheduler construction.
- FLOPs measurement.
- `_finish(...)`, including its final `check()` and CUDA synchronization.

Consequently, an initialization/profiling OOM or a final deadline-check failure produces **no `on_failure` callback**, even when one was supplied.

A concrete missing test is to make `_finish`’s final `check()` raise after all updates. The existing code would propagate the error without writing `failure_record.json`.

**Suggested patch:**

Initialize timing and progress before trial setup, and place setup, `_loop`, and `_finish` within the same accounting exception boundary. Report whichever progress/accounting fields are available at failure; do not manufacture completed updates for partial work.

Also preserve the original training exception if writing the failure record itself fails.

**Required checks:**

Inject failures during setup, FLOPs measurement, training, validation persistence, and finalization. Verify that each invokes failure handling with appropriate last-known progress.

## 2. Required failed-run evidence is still incomplete

**Locations:** `train_s6` failure payload; optional `record_rescaled`; persisted prefix summary

The failure payload contains only:

```python
"rescaled_count": len(rescaled_steps)
```

It omits the accumulated event records containing update, FP64 norm, coefficient, and top parameter norms. Therefore, the exact callback combination used by the supplied failure test—

```python
on_validation=writer.record,
on_failure=writer.record_failure
```

—loses that evidence if a run experiences overflow-rescaling and later fails. Successful runs return the events; failed runs do not.

The available FLOPs-accounting object is also absent from the failure payload.

**Suggested patch:**

- Include the accumulated rescaling events and available completed-update accounting in the failure payload; **or** require and test a durable `record_rescaled` sink in every deployed run path.
- Retain whole-job cost accounting outside the training-only timer, including setup/profiling and failed work.
- Test a run containing an actual rescaled update followed by failure—not just an ordinary TinyModel failure.

There is also an acknowledged deployment requirement here: **a Python exception callback cannot account for SIGKILL or unhandled process termination.** The current prefix does not persist loss/LR/β1 histories or elapsed time, so it is insufficient as the sole last-known progress record after such termination. The supervisor/readback path must preserve available progress and explicitly distinguish “last known update” from “failure update.”

## 3. Certification and deployment enforcement remain deferred

**Locations:** `read_prefix`, `candidate_u`, and the unprovided deployment chain

This is an acknowledged unfinished component, not a newly discovered numerical defect.

`candidate_u` is a calculator over *purportedly certified* inputs. It does not itself certify them:

- It checks declared horizon/cadence but not the actual complete sequence.
- It checks only the two endpoint entries needed for each calculation.
- It does not establish that the inputs are the distinct required A4 arms.

For example, a dictionary containing only updates 2880 and 3840 with ADE 1.0 at both points can produce U=3840 when passed twice. `read_prefix` would reject that missing-prefix artifact, **if the caller used it first**. Thus, the selector is correct under its documented precondition, but the delivery does not yet enforce that precondition.

Likewise, `expected_identity` and all persistence callbacks remain optional.

**Required before deployment:**

- Wire both inputs through `read_prefix` with explicit expected identities derived from the approved calibration configuration.
- Verify the required raw/output-only roles, `q=full`, seed 1001, LR `3e-4`, codec role, H=19,200, cadence 960, and approved recipe.
- Require validation persistence, failure accounting, and rescaling-event persistence in the actual approved run paths.
- Update boundary/run/stage/supervisor/readback after preregistration approval.
- Ensure prefixes remain usable only for permitted calibration decisions—not formal LR selection or B scoring—and disclose later failures.

There is no need to restrict the generic trainer to calibration settings. These requirements can be enforced at its actual deployment call sites.

# NON-BLOCKING issues

## 1. `ordinary_clip_count` does not match its stated definition

The delivery defines this as the number of finite preclip norms **greater than 5**, but the implementation uses:

```python
MAX_NORM / (before + EPS) < 1.0
```

This counts an exact norm of 5 and some values slightly below 5.

To match the stated definition:

```python
if counts is not None and before > MAX_NORM:
    counts["ordinary_clipped"] += 1
```

Add an exact-threshold test. This affects disclosure, not training arithmetic.

## 2. Persistence-failure cleanup and storage claims need qualification

`_atomic_write` can leave a `.pending` file when writing fails. An interruption after checkpoint publication can also leave an orphan checkpoint alongside the committed one.

These do **not** invalidate the corrected commit protocol, but:

- “No pending files” is established only for the tested training-failure path.
- Two checkpoints may remain after failure, rather than coexist only briefly.
- Cleanup/storage accounting must include these leftovers.

A simple pending-file cleanup on ordinary write exceptions and separately handled orphan cleanup are sufficient; no recovery framework is needed.

## 3. Keep the test-evidence limits explicit

The supplied evidence supports CPU initialization, CPU clipping, TinyModel loop equivalence, and selected persistence failures. It does not establish:

- Full original-Lightning trajectory reproduction.
- Native-model batch-order equivalence with v4.
- Deployment-GPU numerical behavior or overhead.
- End-to-end failed-prefix exclusion from formal selection/B scoring.

The delivery already discloses much of this correctly.

# Suggested checks before reconsidering deployment

1. **Lifecycle failure coverage:** setup, profiling, loop, validation persistence, and finalization.
2. **Overflow followed by failure:** verify event details, completed updates, LR/β1 history, and cost survive.
3. **Persistence fault injection:** failures during writes, not only between checkpoint and curve publication; the last committed prefix must remain readable.
4. **Actual consumer integration:** reject missing/duplicate schedules, wrong calibration identities, and two copies of the same arm; test strict 1% and budget boundaries.
5. **Authorized GPU checks:** direct CUDA RNG-state preservation, ordinary-path comparison, and overflow direction/norm tests.
6. **End-to-end failed calibration:** allow its certified prefix only for the registered U rule, retain failure/cost evidence, and reject it for formal checkpoint selection and B scoring.

**Bottom line:** The initialization, clipping arithmetic, metric computation, and revised commit ordering look correct. Complete failure accounting and the acknowledged deployment integration before lifting the hold.