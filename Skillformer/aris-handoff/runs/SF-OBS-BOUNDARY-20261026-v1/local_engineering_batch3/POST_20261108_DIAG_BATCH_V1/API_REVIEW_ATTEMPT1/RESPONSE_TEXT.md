VERDICT: BLOCK

The fixed experimental grid and candidate-selection rule are largely implemented correctly, but the new deployment path has several correctness defects. The earlier trainer PASS does not cover these integration issues.

This is a static review of the supplied source, diffs, and reported test results; I did not execute the code. None of the blocking findings below requires changing the user’s coexistence decision or stopping when another-mainline process appears.

## BLOCKING

### B1. The production scheduler imports its dependencies before making them importable

**Location:** `a4_remote_stage_v17.py::schedule`, `load_closure`; supervisor v14’s batch command.

The supervisor launches:

```text
python -I -B /bundle/a4_remote_stage_v17.py batch ...
```

But `schedule()` begins with:

```python
from formal_training_run_v15 import GPU_MARGIN_MIB
cap = check_batch(spec)
```

The bundle directory is added to `sys.path` only by `load_closure()`, called inside `check_batch()`. Under `-I`, the script directory is not automatically available for imports.

Consequently, the supplied production entry can fail with `ModuleNotFoundError` **before checking the batch or creating its state directory**. The scheduler tests conceal this because their harness explicitly configures `sys.path`.

**Patch:** Run `check_batch(spec)` before importing the training module. This also preserves the intended ordering of checking the closure before importing it.

**Check:** Exercise the exact production subprocess command in a fresh interpreter—not merely an imported `schedule()` function.

---

### B2. A finished child leader can leave a training worker running while the scheduler releases its slot

**Location:** `a4_remote_stage_v17.py::schedule`, `end_groups`.

The scheduler calls:

```python
code = child["process"].poll()
```

and, when the leader has exited, removes the run from `running` without ending or confirming clearance of its process group. `end_groups()` is used only when the leader is still running and overdue.

If a `run-one` leader exits unexpectedly or is killed while its bounded worker survives:

- the worker can continue training;
- its run stops contributing an unallocated-memory reservation;
- the scheduler can admit another run, violating the three-run concurrency invariant.

The final supervisor census may clean up the orphan later, but it does not prevent this violation during the batch. Calling `poll()` has also already reaped the leader, defeating the unreaped-leader protection used by `end_groups()`.

**Patch:** Observe exits without reaping, finish/clear the owned process group, then reap the leader and release the slot. Apply this to unexpected leader exits as well as overdue leaders.

There is also a deadline interaction here: overdue children are terminated individually with up to ten seconds’ grace each. Three stubborn leaders can therefore consume thirty seconds before the batch-deadline path is reached, exceeding the stated twenty-second supervisor allowance.

**Check:** Add scheduler-level tests for:

1. a leader exiting while its grandchild remains alive;
2. three simultaneously overdue, SIGTERM-ignoring leaders;
3. no new admission until the corresponding owned groups are finished.

Keep all signals restricted to these owned groups.

---

### B3. Post-load GPU refusals can make a valid terminal readback fail

**Location:** `a4_detached_accept_v14.py::last_admission_gpu`, `accept_runs`.

For `NOT_STARTED_GPU`, acceptance uses:

```python
list(obs.values())[-1]["decision"]
```

to identify an admission’s final observation. That depends on dictionary insertion order, not phase order.

The canonical JSON transport sorts keys. Thus, for an admission containing both observations, `post_load` precedes `startup`. A legitimate sequence:

```text
startup:   PASS
post_load: INSUFFICIENT
```

is consequently judged using `startup: PASS`, and acceptance rejects it.

This affects the explicitly supported path where post-load refusals exhaust `max_admissions`. An earlier post-load refusal can also invalidate a sequence ending with a startup refusal.

**Patch:** Select the observation explicitly: use `post_load` when present, otherwise `startup`. Validate the phase sequence directly rather than relying on dictionary order.

**Check:** Round-trip the evidence through canonical JSON before testing exhausted startup, post-load, and mixed refusal sequences.

This is a terminal-readback defect, not merely an optional failure-evidence label issue.

---

### B4. Successful-run acceptance does not enforce its required diagnostic evidence checks

**Location:** `a4_detached_accept_v14.py::diagnostics_check`, `accept_runs`, `complete_run`.

There are two gaps.

**Incomplete step logging is accepted.** Missing `steps.jsonl` defaults to empty bytes. The following check accepts an empty file or any consecutive prefix:

```python
[row["update"] for row in steps] == list(range(1, len(steps) + 1))
```

Nothing requires the number of rows to equal `result["actual_updates"]`. A COMPLETE run with all validation rows but missing final step records can still pass both gates and be selected. Recorder quota truncation is an existing supported path, so this is not only a hypothetical malformed-input case.

The code also does not cross-check the diagnostic step-0 ADE against the result’s recorded `step0_V0_ADE`.

**Returned files are not locally compared with the supervisor’s existing file records.** `decode_gz()` checks bytes against metadata carried by the same returned item. `accept_runs()` never compares that map with the supervisor’s `files`, `gpu_evidence`, and `child_logs` maps, despite its documented promise to do so. The remote reader performs this comparison, but the local acceptance implementation does not.

**Patches/checks:**

- For COMPLETE runs, require exactly `actual_updates` step rows, and check the required batch-index structure.
- Cross-check step-0 value, update, variant, and attention definition with the run/result.
- Compare returned file sizes and SHAs with the **existing** supervisor records, using the same explicit exclusions already implemented remotely. No new binding scheme is needed.
- Treat missing mandatory records as an evidence/recorder failure, not as a new scientific gate threshold. Optional statistics or snapshot truncation can remain separately reported.

Test a valid complete run with an empty log, a shortened log, an inconsistent step-0 row, and evidence differing from the existing supervisor record.

---

### B5. The approved storage bound does not cover or constrain all writers

**Locations:** `prepare_diag_batch_v1.py::BATCH_OUTPUT_BYTES`; `a4_remote_stage_v17.py::schedule`; training run v15’s `PrefixWriter`.

The batch allowance is computed as:

```python
18 * (training_output_cap + recorder_cap + 8 MiB)
```

However:

- Child stdout/stderr are written directly to ordinary files, without a write-side limit. The comment claiming that the scheduler caps them is incorrect.
- The one-MiB limits are readback limits, not storage limits. Exceeding one can also make the single readback fail.
- Even if each stream were limited to one MiB, five admissions permit **ten MiB of child logs per run**, before GPU observations—already greater than the eight-MiB allowance.
- Prefix artifacts have their own storage allowance outside the ordinary training-product cap. The builder does not separately account for that allowance or its replacement-write peak.

Thus, the declared “at most 7,021,264,896 bytes” is not established by the implementation.

**Patch:** Derive the total from all distinct existing writer allowances, including prefix replacement peaks, admission logs, observations, and batch metadata. Bound child output while writing, preferably reusing the chain’s existing bounded-output approach.

**Check:** Test storage accounting through the actual writers, including multiple admissions and pending replacements. A post-hoc read cap is not a storage bound.

## NON-BLOCKING

### N1. A legitimate step-0 recording failure can be labelled invalid

**Location:** `stabilization_artifacts_v6.py::_record_v6_fields`.

The validator requires `step0_V0_ADE` to be `None` whenever the phase is `step0_evaluation`. But the trainer assigns the ADE before calling `recorder.diagnostic()`, while still in that phase.

If that recording call fails, a legitimate failure record contains a finite ADE with phase `step0_evaluation`; the validator rejects it.

**Patch:** Permit a finite step-0 value in this phase once evaluation has completed. Continue prohibiting it in phases that precede evaluation.

Under the user’s grading rule, this is non-blocking: the raw failure evidence is retained and can be re-judged offline.

### N2. CPU-thread documentation differs from execution

The scheduler supplies four OMP/MKL threads, but `training_worker()` overwrites both settings with `"1"` and calls `torch.set_num_threads(1)`.

This is not an apparent scientific-definition error, but runtime measurements and documentation should describe the actual one-thread worker configuration.

### N3. Admission observations are retained only partially

`schedule()` keeps only the last 500 admission observations. With a sixty-second polling interval, a long waiting period loses its earlier observations, whereas the design describes returning every observation.

Either document this bounded retention accurately or preserve the complete history within the approved storage allowance.

## What is correct

- **Grid:** B/L/Q × both heads × seeds 1001–1003 is enforced locally and as an exact server-side combination set.
- **Training settings:** `q=full`, H=19,200, B/Q learning rate `3e-4`, L learning rate `1e-4`, codec-1 references, and diagnostic/calibration-only declarations are reflected in the supplied checks.
- **Observation cadence:** diagnostics every 100 updates, anomaly gap 10, and snapshots every 960 updates are bound consistently.
- **Selection:** for validated per-run gate results, all six runs must pass; L is preferred over Q; B is not selected. Seed-1001 reuse names the correct two arms.
- **Record-ID compression:** trainer and provenance-summary code use the same compact JSON representation. The change itself does not consume training RNG.
- **Data roles:** the supplied requests reference D0/V0, and the sample policy leaves test-set B access disabled. Configuration **B** is distinct from dataset **B**.
- **Loss and ground truth:** no supplied diff changes the loss or replaces evaluation targets with model outputs. The earlier review explicitly establishes V0 ADE against real targets. Because those core implementations are not reproduced in full here, this is a supported continuity finding, not an independent rerun of their metric calculation.

The provisional three-hour/sixty-hour values are within the user’s ceilings; their provisional status is not itself a finding.

## Checks before the next review

1. Run a small end-to-end test through the **real isolated launch entry, worker acceptance, supervisor classification, readback, and local acceptance**. The supplied unit suites do not cover this complete route.
2. Add the targeted regressions above, especially orphaned workers and canonicalized post-load refusals.
3. Finish the real-data sanity through parent acceptance before using its timing to finalize limits.
4. Clarify budget accounting for re-admissions: each admission currently receives a fresh per-run deadline. Report repeated loading costs rather than silently treating them as waiting.
5. When finalizing the trial render, align the executor’s binding directory, rendered plans, measured limits, and expiry. Test realistic full-length evidence volume against the one-readback cap.

These fixes preserve the approved experiment and coexistence policy; they address execution, evidence, and resource-accounting correctness.