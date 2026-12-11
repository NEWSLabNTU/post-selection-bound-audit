VERDICT: BLOCK

The main write path follows the proposed **preregistration-editing method**, but one review-gate mismatch remains. Training readiness is a separate, explicitly unresolved matter.

This is a static review of the supplied code and reported test results; I have not independently run the tests.

## BLOCKING issues

### 1. The verdict gate still accepts conflicting verdicts in ordinary workflow formats

**Location:** `prereg_stabilization_write_v2.py::verdict_is_pass`

The function counts only lines whose stripped text starts with `VERDICT`. It ignores Markdown-formatted verdicts and Chinese verdict declarations.

Consequently, both of these return `True` by inspection:

```python
verdict_is_pass(
    "VERDICT: PASS\n**VERDICT: BLOCK**\n".encode("utf-8")
)

verdict_is_pass(
    "VERDICT: PASS\n结论：BLOCK\n".encode("utf-8")
)
```

This violates the README’s requirement to reject multiple verdict declarations. These are not exotic encodings: Markdown verdicts and Chinese verdict labels are present in, or explicitly supported by, the supplied predecessor workflow.

The original **conditional-PASS and split-line-PASS defects are fixed**. The remaining problem is specifically the completeness of the multiple-verdict check.

**Suggested patch:** distinguish verdict *detection* from verdict *acceptance*:

- When counting declarations, recognize the plain, Markdown-decorated, and Chinese verdict-label forms used by this workflow.
- Continue accepting only a single declaration whose stripped original line is exactly `VERDICT: PASS`.
- Do not attempt to infer verdicts from arbitrary prose.

Add the two mixed-format cases above to the unit tests, and exercise at least one through the CLI with an otherwise-valid approval. Check both the refusal reason and that the target remains unchanged.

### 2. Training deployment remains blocked independently of this writer

The amendment explicitly says that `boundary`, `run`, `stage`, `gate`, and `readback` have not been adapted to the revised rule and prefix artifacts.

This is **not a missing feature to add to the writer**. Keep the training hold until those existing paths recognize the new rule and enforce that failed-run prefixes:

- remain calibration-only;
- cannot enter formal learning-rate selection or B scoring;
- still count against the budget.

A successful preregistration write must not be treated as training-launch approval.

## Required check before live-write approval

**Inspect the actual candidate and generated `FIELD_CHECK.json` against the draft.** Neither complete artifact is supplied here.

The writer establishes candidate identity and checks change scope, but it does not independently encode the intended replacement values. The supplied test evidence confirms the changed-key names, not their full contents.

This is an outstanding verification step—not evidence that the candidate is wrong. It requires inspection, not another binding mechanism.

## NON-BLOCKING issues

### 1. Evidence reporting still has an unguarded failure point

**Location:** `test_prereg_stabilization_write_v2.py::main`, inside `finally`

```python
checks["live_unchanged"] = hashlib.sha256(
    tool.PREREG.read_bytes()
).hexdigest() == live_before
```

If this read fails, `CLI_RESULTS.json` is never written, despite the stated failure-reporting guarantee.

**Suggested patch:** catch errors from this final read separately, record the error, set `live_unchanged=False`, and continue writing the evidence report. The earlier `StopIteration` problem has otherwise been corrected.

### 2. Subprocess evidence remains incomplete

**Location:** test harness `run()`

The harness now checks refusal reasons, which is a useful improvement. However, it discards stdout and retains only the final 400 characters of stderr.

**Suggested patch:** retain stdout and complete stderr in the local evidence. Successful CLI output contains verification and application results that are useful when diagnosing a failed or interrupted test.

## What is correct

- Rendering uses the complete fixed candidate’s bytes, as documented.
- Baseline/output identity, CRLF-only output, outside-decision JSON equality, and byte-region bounds are checked.
- The cooperative write sequence is appropriate: exclusive lock, snapshot, field proof, prepared audit, same-directory pending file, baseline recheck, atomic replacement, post-write verification, and committed audit.
- Exact approval-text matching and live/test separation are implemented.
- Post-replacement `REFUSED` semantics are now documented correctly. Such an error does not imply that no write occurred.
- The supplied results report 14 passing checks, including rejection-reason checks. They are useful writer-test evidence, not experiment-validation evidence.

## Hyperparameters, metrics, and reproducibility

The draft contains the intended norm limit **5**, fallback epsilon **1e-6**, FP64 fallback, query initialization **N(0, 0.01)**, calibration horizon **19,200**, evaluation interval **960**, and **1%** selection rule.

The candidate endpoints are **3,840, 7,680, 11,520, 15,360, and 19,200**; their 75% comparison points all align with the 960-update calibration schedule.

However, these files contain **no executable training or evaluation implementation**. Therefore:

- Initialization, clipping, optimizer/scheduler behavior, and paired-seed streams cannot be validated here.
- Loss correctness, data splits, leakage, evaluation scheduling, and checkpoint selection cannot be assessed.
- **No ADE is computed here, so there is no evidence establishing whether it is measured against ground truth or another model’s outputs.**
- Writer audit paths are provided, but training result paths, seed logging, budget accounting, and failure-prefix persistence require review of the actual training/deployment code.

After fixing the verdict-counting mismatch and inspecting the candidate contents, this package can be reconsidered for **preregistration-write approval only**.