VERDICT: BLOCK

The main preregistration-write path matches the proposal, and the supplied field evidence now confirms the intended candidate contents. **One review-gate defect remains.**

This is a static review of the supplied code and evidence; I have not independently executed the tests. Approval of this writer would not authorize training or replace the required user write approval.

## BLOCKING issue — review gate misses supported Markdown combinations

**Location:** `prereg_stabilization_write_v2.py::verdict_is_pass`

The new tests correctly cover plain bold and Chinese conflicting declarations. However, the normalization still misses ordinary list-formatted verdicts:

```python
# Both return True by inspection; both should return False.
verdict_is_pass(b"VERDICT: PASS\n* **VERDICT: BLOCK**\n")
verdict_is_pass(b"VERDICT: PASS\n1. **VERDICT: BLOCK**\n")
```

For the first example:

```python
line.strip().lstrip("#>-+ \t").strip().strip("*_`").strip()
```

produces `**VERDICT: BLOCK`. The initial bullet is removed by `.strip("*_`")`, but stripping stops at the intervening space, leaving the opening bold markers after the final whitespace strip. Consequently, the conflicting declaration is not counted.

Numbered list markers are not removed at all.

This violates the stated multiple-declaration rejection rule and the function’s explicit claim to ignore Markdown list markers. It is a normal Markdown-formatting case, not an exotic encoding or adversarial-local-user concern.

**Suggested patch/checks:**

- Remove supported list/container prefixes before removing inline emphasis. Adding `*` to the existing prefix character set addresses the first example; handle ordinary numbered-list prefixes if retaining the general list-marker claim.
- Keep acceptance unchanged: the sole declaration’s stripped **original** line must equal `VERDICT: PASS`.
- Add both examples as rejection tests.
- Exercise at least one through the CLI with an otherwise-valid approval, checking the refusal reason and unchanged target.

No general Markdown parser or arbitrary-prose verdict inference is necessary.

## What is correct

### Write mechanism

The implementation correctly follows the proposed cooperative local-write method:

- Checks the baseline and fixed candidate identities.
- Writes the complete candidate bytes rather than applying or reserializing a patch.
- Checks CRLF-only output, the four changed decision keys, outside-decision JSON equality, and byte-change bounds.
- Uses an exclusive lock, snapshot, field proof, prepared audit, same-directory pending file, baseline recheck, atomic replacement, post-write verification, and committed audit.
- Enforces exact approval text and live/test path separation.
- Correctly documents that a post-replacement error does not imply that no write occurred.

### Previously requested fixes

The final live-file read is now guarded, so its failure does not prevent the subsequent evidence-write attempt. Subprocess stdout and complete stderr are retained.

The supplied evidence reports all 15 checks passing. Those results are consistent with the implemented tests, but the tests omit the list-format cases above.

### Candidate contents

The captured `prepare` and `verify` stdout now includes the complete changed-field values. Those values match the supplied draft, closing the earlier content-inspection gap at the supplied-evidence level.

In particular, the registered text contains:

- Norm limit **5**, fallback epsilon **1e-6**, FP64 fallback, and the specified failure handling.
- Original initialization and query redraw **N(0, 0.01)**, with the frozen codec excluded.
- Calibration horizon **19,200**, evaluation interval **960**, and the strict **<1%** rule.
- Candidate endpoints **3,840, 7,680, 11,520, 15,360, 19,200**. Their 75% comparison points all align with the calibration evaluation schedule.
- Earliest-checkpoint tie handling, atomic prefix persistence, calibration-only failed prefixes, and continued budget accounting.

These are correctly carried as **registration text**, not implemented training operations in this package.

## Training deployment remains on hold independently

The acknowledged adaptations to `boundary`, `run`, `stage`, `gate`, and `readback` remain necessary before training launch. They must preserve failed prefixes as calibration-only, exclude them from formal learning-rate selection and B scoring, and retain their budget costs.

This is **not a feature to add to the writer**.

No executable training or evaluation implementation is supplied, so this review cannot establish:

- Initialization, clipping, optimizer/scheduler, or paired-seed execution correctness.
- Loss correctness, data splits, leakage prevention, evaluation scheduling, or checkpoint selection.
- Training result-path, seed-log, budget-accounting, or prefix-persistence correctness.
- **Whether ADE is computed against ground truth: no ADE computation appears here.**

## NON-BLOCKING issues

No additional writer correctness defect identified.

One optional coverage improvement: the harness checks only that `AUDIT_COMMITTED.json` exists. Reading the prepared and committed audits and asserting their expected test-only/status fields would strengthen audit coverage without changing the write design.

**Bottom line:** the write mechanism and supplied candidate contents are correct; fix the remaining list-format verdict-detection defect before preregistration-write approval. Training requires its separate deployment review.