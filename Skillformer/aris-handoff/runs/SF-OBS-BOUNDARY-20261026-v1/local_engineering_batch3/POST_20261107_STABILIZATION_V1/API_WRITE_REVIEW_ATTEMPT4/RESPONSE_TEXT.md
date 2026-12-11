VERDICT: PASS

**Scope: the preregistration-write package only.** This does not authorize the live write or approve training deployment. This is a static review of the supplied source and evidence; I have not independently executed the tests.

## BLOCKING issues

### For the writer: none identified

The authorized write path implements the documented cooperative local-write method. The previously reported list-format detection defects are fixed.

### For training deployment: the existing hold remains

The amendment explicitly identifies unfinished adaptations to `boundary`, `run`, `stage`, `gate`, and `readback`. Before training, those paths must enforce that failed-run prefixes:

- remain calibration-only;
- cannot enter formal learning-rate selection or B scoring;
- retain their budget costs.

These changes belong in the training/deployment implementation, **not this writer**.

## NON-BLOCKING issue

### Cleanup does not cover failures while creating the pending file

**Location:** `prereg_stabilization_write_v2.py::apply` and `exclusive`

The pending-file cleanup handler begins after:

```python
exclusive(pending, candidate)
try:
    verify(before, read(pending))
    ...
```

If `exclusive()` creates the file but its write, flush, or `fsync` fails, execution never enters that handler. A partial or complete `.pending` file remains. Similarly, failure while writing or syncing the newly created lock can leave the lock behind because its creation precedes the outer `try`.

The target remains unchanged in these cases, so this is a **cleanup/recovery defect**, not an unauthorized-write or partial-target-write defect. Nevertheless, the broad pre-replacement cleanup claim is not fully implemented.

**Suggested patch:** make `exclusive()` remove a file it successfully created if a subsequent write, flush, sync, or close fails, after closing the stream. Do not remove a pre-existing file when the exclusive open itself fails. Preserve successfully written snapshots and prepared audits.

**Suggested checks:**

- Inject failure during pending-file writing or syncing, not only during `os.replace`.
- Check that the target is unchanged, no owned pending/lock file remains, and no committed audit exists.
- Assert that the intended injected operation was actually reached; the current replacement test catches any `OSError`, including one occurring earlier.
- Do not imply that cleanup permits automatic retry: the retained audit directory intentionally still requires inspection.

## What is correct

### Write mechanism and approval

The implementation correctly:

- Uses the complete fixed candidate bytes rather than applying or reserializing a patch.
- Checks baseline and candidate identities.
- Requires the four specified changed decision keys, with `initialization` previously absent.
- Checks outside-decision JSON equality, byte-change bounds, and CRLF-only output.
- Enforces approval contents, exact approval text, UTC timestamp, and live/test path separation.
- Creates the lock, snapshot, field proof, and prepared audit before replacement.
- Rechecks the target immediately before atomic replacement and verifies the written target afterward.
- Records a committed audit and documents that an error after replacement does not imply that no write occurred.

The review gate implements the newly documented declaration rules. Both earlier list-format examples are detected, while acceptance remains restricted to the single required standalone passing line. BOM decoding is also handled as specified.

### Candidate contents and hyperparameters

The supplied field-check stdout exposes all four replacement values and matches the draft:

- Norm limit **5**, fallback epsilon **1e-6**, FP64 norm/scaling fallback, and specified failure handling.
- Original initialization procedure, query redraw **N(0, 0.01)**, and frozen-codec exclusion.
- Calibration horizon **19,200**, evaluation interval **960**, and strict **<1%** improvement criterion.
- Candidate endpoints **3,840, 7,680, 11,520, 15,360, 19,200**; their 75% comparison points all fall on the calibration evaluation schedule.
- Earliest-checkpoint tie handling, atomic prefix persistence, failed-prefix exclusions, and continued budget accounting.

These are correctly carried as **registration text**, not implemented training operations.

The supplied report’s **18 passing checks, including 35 gate cases**, are consistent with the source. Full subprocess output and the strengthened audit assertions improve the evidence.

## Experiment correctness and reproducibility limits

No executable training or evaluation implementation is supplied. Consequently:

- Loss correctness, data splits, leakage prevention, and actual evaluation scheduling cannot be assessed.
- Initialization, clipping, optimizer/scheduler behavior, and paired-seed execution cannot be validated.
- **No ADE computation appears here, so this package cannot establish whether ADE is computed against ground truth.**
- Writer paths and audit logging are adequate for tracing this local edit, subject to the cleanup note above. Actual training seeds, result paths, budget accounting, and failure-prefix persistence still require deployment-code review.

The writer is suitable for separate user write approval; the experiment itself is not yet approved for launch.