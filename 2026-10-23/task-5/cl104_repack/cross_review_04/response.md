## Verdict

**Not yet under the stated “worst outcome is a HELD reservation” claim.** Restricting the source profile is a reasonable alternative to supporting general HDF5, but the **implemented profile still does not make the proposed group bound an upper bound**. One reservation-recording failure path from v3 also remains unchanged.

The zero-output hold, ordinary reservation logging, verifier link checks, and normal pilot-validity checks are substantial improvements.

Line numbers below count from the supplied code blocks. This is a static review, not an executed test run.

## Remaining findings

### 1. [BLOCKER] The enforced profile still admits allocations omitted from the bound

**Sources:** `repack_h5.py:153–201, 219–227, 259–267`.

There are concrete counterexamples **inside the implemented profile**, not merely unsupported general HDF5 features:

- **Root attributes remain unrestricted.** `profile_root()` explicitly allows them, while `attrs_bound()` still sums attribute storage sizes plus 64 KiB (`:158, 200–201`). A variable-length root attribute’s heap payload is not bounded by its descriptor storage. `copy_root_attrs()` then copies that payload (`:219–227`). This is the same v3 §1.2 defect; it was not covered by removing group/dataset attributes.

- **Variable-length element payload is counted, but per-element heap overhead is not.** At `:183–196`, the bound adds storage, actual string bytes, and 4 KiB **per dataset**. The profile limits each string’s length, but not the number of strings in a dataset. Heap-object headers, alignment and heap-container overhead grow with the number of elements. A contiguous dataset containing a large array of short strings passes this preflight; its heap overhead can exceed 4 KiB plus the group’s 64 KiB allowance. Counting payload bytes alone does not establish the claimed bound.

- **Storage layout is not restricted by preflight.** A hard-linked chunked dataset with a whitelisted dtype and no attributes passes `profile_root()`. Its chunk-index metadata is not included in `get_storage_size()` and need not fit 4 KiB per dataset. The verifier’s contiguous/compact and no-external-storage restrictions exist at `verify_repack.py:205–212`, but are applied only during verification (`:297–302`), **after copying and committing**.

Thus the statement “Inside that profile the bounds below are real upper bounds” at `repack_h5.py:14–15` is still false. These omissions are **not** the explicitly deferred close/pickle/directory allowances.

**Before the pilot:** enforce the actual project’s relevant restrictions before creation—particularly bounded root attributes, storage layout, and variable-length element cardinality/overhead—or account for those terms. This does not require general HDF5 support.

The final measurement is a useful detector, not prevention. If retained allocation exceeds \(R\), `job_repack.py:528–529` deliberately leaves `stopped_overrun_unbillable`, not HELD. A 256 MiB cushion does not prove that this cannot happen.

### 2. [MAJOR] Reserve reconciliation still logs before preserving the acquired identity

**Sources:** `job_repack.py:417–427, 475–490, 251–258`.

The ordinary successful-reply path now records the reservation before `log('reserved')`. But the reconciled path still does:

```python
self.log('reserve_reconciled', ..., row=row)
return row['token']
```

at `:489–490`, before reaching the reservation-file write.

Concrete failure:

1. Reserve succeeds at the server, but its reply is lost.
2. Status finds the matching ACTIVE reservation.
3. Writing/fsyncing `reserve_reconciled` fails.
4. Execution reaches the generic error terminal with `current_reservation is None`.

There is then **no reservation identity file, no output directory, and no token-bearing job terminal**. The reservation remains visible in the ledger, but the v3 local-tracking/settlement hole remains.

Return the reconciled identity without logging; preserve it and write the exclusive identity record before optional logging. Add the combined regression: lost reserve reply **plus** failure of `reserve_reconciled` logging. The new ordinary `reserved`-log test does not exercise this path.

### 3. [MAJOR] The deadline still can expire during status work before reserve

**Source:** `job_repack.py:398–414`.

The new check fixes expiry during precheck, including before the first root. However, it precedes:

- the status RPC;
- budget logging;
- the busy-reservation check.

The status call alone can consume up to the configured socket timeout. If it returns after the deadline, `reserve()` is still called without another clock check.

This is the second deadline case explicitly identified in v3. Recheck immediately before dispatching `reserve()`. A regression should advance the clock during `status()`, rather than merely start with an already-expired deadline.

This is not an allocation-safety blocker for an otherwise short pilot, but the advertised deadline rule is not fully implemented.

### 4. [MAJOR, overlapping starts] Different lock tags do not provide mutual exclusion

**Source:** `job_repack.py:264–290`.

The cross-phase check and exclusive creation are separate operations on **different filenames**:

1. Pilot lists the directory and sees no locks.
2. Rest lists it and sees no locks.
3. Pilot exclusively creates `repack.lock.pilot_s01`.
4. Rest exclusively creates `repack.lock.rest_s01`.

Both succeed. Neither checks again. The status/busy check remains another read-then-reserve sequence (`:402–414`).

Same-tag exclusion is fixed; **cross-tag exclusion is not**. With overlapping restart tags for the same root/task, the token-adoption problem from v3 also remains possible.

Use a common process-lifetime exclusion mechanism, while retaining per-start files as evidence. Alternatively, describe non-overlap as an externally enforced approval prerequisite—not a property established by these lock files.

**This need not block one sole authorized `pilot_s01` launch**, but it blocks claiming that arbitrary phase/start overlap is safely excluded.

### 5. [MAJOR, acknowledged follow-up] Close-growth reporting must be wired through the job, including failure paths

**Sources:** `job_repack.py:462–465, 524–527, 540–547, 614–622`; `repack_h5.py:292–294`.

The pending before/after-close measurements are necessary. Merely adding them to repack’s result will not complete the pilot instrumentation:

- The job copies only a fixed whitelist of repack fields into progress/done records (`:462–465`).
- `close_increment()` reads the done record and still computes `final_used_bytes - max_used_bytes` (`:614–622`).
- On an exception, `Job.repack()` discards its captured stdout (`:540–547`).
- `write_failure()` does not retain `OverrunStop.result` (`:524–527`), so the new final-over-limit result is also lost from the job evidence.

Consequently, **the failure case in which the allowance proves insufficient can lose precisely the measurements the pilot was supposed to obtain**.

Finish the known follow-up end-to-end: preserve the explicit pre/post-close values in ordinary records and in failure evidence. Do not require a successful done record or throughput comparison to retrieve them.

### 6. [MINOR] A zero-sample loader pass raises instead of becoming inconclusive

**Source:** `job_repack.py:674–691`.

If iteration yields no batches, `each` remains empty. The percentile calls through `pick()` then raise `IndexError` before `pilot_compare()` can apply its sample-count validity rule.

This fails closed—it cannot produce a false valid comparison—but produces `error`, not the promised `pilot_inconclusive`. Return empty/null percentile values so the zero-count result reaches the validity check.

## What v3 findings are now fixed or appropriately scoped?

| Finding | Disposition |
|---|---|
| Group/dataset attributes and shared copied objects | **Addressed by preflight restriction** for traversed manifest objects: `repack_h5.py:164–197`. This removes those specific amplification cases, but does not establish the entire bound. |
| Initialization before any limit decision | **Advertised pre-creation check added:** `repack_h5.py:249–254`. |
| Final over-limit result returned as success | **Fixed:** `repack_h5.py:279–295`. Failure telemetry still needs the wiring described above. |
| Original-side external/soft links | **Fixed in verification:** `verify_repack.py:259–264, 286–302`; rejected links are not dereferenced. |
| Ordinary reserved-log, close or measurement failure loses identity | **Fixed after successful identity recording:** `job_repack.py:423–447`, with identity included by `end()` at `:255–258`. Reconciliation logging remains the exception. |
| Missing output makes HELD residue uncloseable | **Fixed on the successful mkdir/hold path:** `job_repack.py:516–538`. The existing empty directory is compatible with the ledger’s retained-residue closure procedure. |
| Restart records accept different table/manifest pins | **Fixed:** `job_repack.py:375–382`. Restart still means a fresh job/deployment/start identity, not reuse of the same exclusive files. |
| Residency measured before setup; invalid counts/order accepted | **Fixed for normally returned passes:** timing-boundary probe at `job_repack.py:675–676`, validity checks at `:598–609`, actual index comparison at `:688`. |
| Incomparable estimated MB/s treated as primary | **Fixed:** samples/s is primary at `job_repack.py:608–609, 689–690`. The result remains a threshold-qualified loader diagnostic, not proof of equally cold requested pages or training speed-up. |

The documented empirical treatment of close growth and filesystem rounding is reasonable **as an experiment**, once the measurements survive failure. It is not an enforced allocation ceiling. Likewise, declared memory and multiprocessing footprint remain measured/deferred scope, rather than newly proven bounds; the actual restarted-training manifest gate remains a separate pre-training requirement.

## One-root pilot decision

On the normal closed, stable-output path, I found **no new intentional settlement of a measured value above \(R\)**: the commit-side and hold-side checks remain at `job_repack.py:441–447, 528–538`. The remaining danger is **over-\(R\) residue that cannot be settled through the approved path**, plus the reconciliation-recording hole—not a server deliberately accepting an over-\(R\) amount.

Before approving this packet’s one-root pilot, I would require:

1. Resolve the allocation terms admitted by preflight but omitted from the claimed bound.
2. Close the reconciled-reserve logging hole.
3. Complete the acknowledged close-growth follow-up through both success and failure reporting.

The cross-tag lock defect can be excluded operationally for a **single, non-overlapping pilot**, but must not be represented as fixed. No visible new write-open or deletion of original HDF5 files was introduced by these changes.