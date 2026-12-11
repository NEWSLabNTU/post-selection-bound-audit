## Verdict

**BLOCK for live-write approval until the review-verdict check is corrected.** The main write path otherwise matches the proposed method.

These files implement a **preregistration-editing tool**, not the training experiment. They cannot establish correctness of initialization, clipping, calibration, or ADE computation.

## BLOCKING issues

### 1. The review gate does not enforce a standalone verdict line

**Location:** `prereg_stabilization_write_v2.py::verify_approval`

The current regex:
```python
r"(?im)^\s*#*\s*\**(?:Verdict|结论)\s*[:：]\s*\**PASS\b"
```

is not end-anchored, and `\s*` can consume newlines. Consequently, it accepts both:

- `VERDICT: PASS (pending required fixes)`
- `VERDICT:` followed by `PASS` on the next line

Neither satisfies the README’s requirement for an independent `VERDICT: PASS` line. This is a workflow-correctness problem even with a cooperating operator: a qualified review can accidentally satisfy the gate. It is inherited from the previous tool, rather than introduced by candidate-file rendering.

**Minimal patch:** replace only the regex predicate with:
```python
has_pass = any(
    line.strip() == "VERDICT: PASS"
    for line in review_raw.decode("utf-8").splitlines()
)
```

Keep the other approval checks. Add tests, with otherwise-valid approvals, accepting the documented standalone line and rejecting conditional, split-line, and BLOCK verdicts.

### 2. Training deployment remains explicitly incomplete

The amendment states that `boundary`, `run`, `stage`, `gate`, and `readback` have not yet been adapted to the new rule and prefix artifacts.

This is an **acknowledged experiment-deployment blocker**, not something to implement inside this writer. A successful preregistration write must not be interpreted as readiness to launch training. Those existing deployment paths still need to recognize the revised rule and preserve the exclusion of failed-run prefixes from formal selection and B scoring.

## What is correct

- **Rendering matches the README:** the tool uses the fixed candidate’s bytes directly rather than reserializing JSON or applying a text patch.
- **Baseline and output identity are checked.**
- **Change scope is checked:** the verifier requires the four specified changed keys, requires `initialization` to have been absent, compares JSON outside the decision object, and bounds byte changes to the specified region.
- **CRLF-only output is checked.**
- **Write sequencing is appropriate:** exclusive lock, snapshot, field proof, prepared audit, same-directory pending file, original-file recheck, atomic replacement, post-write verification, and committed audit.
- **Live/test separation and exact approval-text checking are implemented.** The lock is not a universal lock across other writers, but that is consistent with the explicit cooperating-operator requirement to stop other writers.
- The supplied CLI results report success for the documented happy paths and four rejection cases. They are useful copy-test evidence, not training-validation evidence.

## NON-BLOCKING issues

### 1. Test failures can prevent the final evidence report

**Location:** `test_prereg_stabilization_write_v2.py::main`

If the positive copy write fails before creating a snapshot, this statement raises `StopIteration`:
```python
snapshot = next((root / "RECORD").glob("preregistration_before_stabilization_*.json"))
```

The harness then skips `CLI_RESULTS.json` and the final `live_unchanged` check.

**Suggested change:** make snapshot-dependent verification conditional on successful application, and ensure final reporting and the existing live-file check run even after a failed test.

Also retain subprocess stdout/stderr. Currently, negative tests record only exit code 2, so the evidence does not establish that each refusal occurred for its intended reason.

### 2. The module description is stale

It says three byte blocks are replaced. `render()` actually reads the entire candidate file, as the README correctly explains.

Update that description and remove the unused `PATCH_SHA = AFTER`. This is documentation cleanup, not a write-path defect.

### 3. Make post-replacement failure semantics explicit

An error during post-write verification or committed-audit creation can produce `REFUSED` **after the target has already been replaced**.

The older package documents prepared-without-committed recovery; carry that instruction into this package’s README. Such a state requires inspection of the target and existing audit evidence, not an assumption that no write occurred.

## Remaining checks before approval

- **Inspect the actual candidate and generated `FIELD_CHECK.json` against the draft.** Neither the full candidate nor its field proof is supplied here. The verifier establishes identity and change scope, but does not independently encode the intended replacement values.
- The draft contains the intended norm limit **5**, fallback epsilon **1e-6**, FP64 fallback, query initialization **N(0, 0.01)**, calibration horizon **19,200**, interval **960**, candidate steps, and **1%** rule. These are registration text—not executable hyperparameters in this tool. The candidate endpoints and their 75% comparison points do align with the 960-step evaluation schedule.
- **Loss, data splits, leakage, evaluation scheduling, ground-truth ADE, and training seeds are not assessable from these files.** No metric is computed here, so there is no basis to confirm or deny comparison against ground truth rather than another model’s outputs. That requires the actual training and evaluation implementation.