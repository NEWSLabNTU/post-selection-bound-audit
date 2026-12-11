# AutoBot gate 64 KiB margin diagnosis

## Conclusion

The failure was caused by conflating a **reservation capacity** with an **expected next logical write size**. It was not a disk-space failure and not a stage-budget rejection. The ledger-backed writer's 64 KiB safety-margin check behaved as designed and rejected the write before the output root was created.

## Exact exception and call chain

The complete terminal exception is:

`ledger_client.LedgerClientError: EXTENSION_REQUIRED: request at least 65536 additional bytes before writing`

The captured traceback identifies this chain:

1. `run_sample_h5_gate.py:50`: `session.before_chunk(a.authorized_next_bytes); a.output.mkdir(parents=True)`
2. `native_h5_ledger_adapter.py:54`: `LedgerBackedWriterSession.before_chunk`
3. `ledger_client.py:51`: `authorize_write`
4. `ledger_client.py:41`: raises the RPC error returned by the scheduler.

The scheduler source raises the underlying error in `cross_stage_ledger.py:439-441` when `actual + upcoming > reserved`.

## Exact byte calculation

- AutoBot reservation returned by the scheduler: `R = 1,073,741,824` bytes (1 GiB).
- `run_first_batch.py:85` passed the same value as `--authorized-next-bytes`.
- `run_sample_h5_gate.py:48` constructed `LedgerBackedWriterSession` with allocation quantum 4,096 and per-artifact margin 65,536.
- `run_sample_h5_gate.py:50` passed `L = 1,073,741,824` to `before_chunk`.
- The output root did not exist, so `tree_allocated_bytes` returned `A = 0` (`native_h5_ledger_adapter.py:11-14`).
- `native_h5_ledger_adapter.py:49-51` calculated:

  `upper(L) = ceil(L / 4096) * 4096 + 65536`

  Since 1 GiB is already 4 KiB-aligned:

  `upper(L) = 1,073,741,824 + 65,536 = 1,073,807,360`.

- `before_chunk` sent `actual_written_bytes=0` and `next_write_bytes=1,073,807,360`.
- The scheduler compared `0 + 1,073,807,360` with the reserved `1,073,741,824`, producing an exact deficit of 65,536 bytes.

The 1 GiB was therefore not a writer-side writable limit after margin; it was the ledger reservation. Passing it unchanged as the logical next-write size caused the writer to add the margin on top.

## Budget guard versus writer guard versus disk guard

- **Project/stage budget:** PASS at reservation time. The AutoBot projected stage usage was 6,512,242,688 bytes against a 1,100,000,000,000-byte cap.
- **Disk-space gate:** PASS at reservation time. Free space was 8,414,355,234,816 bytes and projected free space after the reservation was 8,413,281,492,992 bytes, above the decimal 4 TB reserve.
- **Writer/ledger capacity guard:** FAIL. The already-approved 1 GiB reservation could not accommodate a 1 GiB logical next write plus the configured 64 KiB allocation margin.

Thus this was neither low disk space nor an exhausted project budget. It was a correct writer preflight rejection caused by the caller's parameter semantics.

## Minimum safe correction

Do not set the safety margin to zero and do not weaken `authorize_write`.

The smallest configuration-level correction for a new recovery reservation is:

- Keep the intended AutoBot logical authorization at 1 GiB.
- Reserve `1,073,807,360` bytes: 1 GiB plus 65,536 bytes.
- For the planned 2 GiB Wayformer logical authorization, reserve `2,147,549,184` bytes: 2 GiB plus 65,536 bytes.

A more explicit code-interface correction should separate these concepts:

- `reservation_bytes`: the ledger cap, including risk margin.
- `expected_next_logical_bytes`: the value passed to `before_chunk`.

Before writing, the recovery controller should compute `ceil(expected / quantum) * quantum + margin`, compare it with `reserved - actual`, and either receive an extension first or fail closed. If an extension is required, it must call `request_extension`, verify the successful response, and only then retry `before_chunk`; no write may happen between rejection and successful extension.

An alternative that keeps the reservation at exactly 1 GiB is to cap the logical argument at 1,073,676,288 bytes (`1 GiB - 64 KiB`, already 4 KiB-aligned). That is safe only if this value is a valid conservative upper bound for the entire native writer call. Using a new reservation that explicitly includes the margin is clearer and less error-prone.

## What was and was not created

Evidence that no billable gate artifact or temporary output was created:

- The exception occurred in the first expression on line 50, before `a.output.mkdir(parents=True)` could run.
- Readback found the expected AutoBot H5 output root absent.
- The reservation is HELD with `actual_written_bytes=0`.
- No artifact commit exists for this gate.
- AutoBot stdout is empty; the error log contains only the pre-write traceback.

The production ledger reservation record and controller/log files do exist; they are control evidence, not H5 artifacts. No broad filesystem scan was performed, so the claim is limited to the registered output root, ledger artifact state, and known runtime paths. The code reaches no work/tmp creation before the failing call.

## Gate-only recovery feasibility

The 1,416 scene outputs are already COMMITTED and their complete identity/index checks passed. They can be reused read-only; scene reconversion is unnecessary and should be prohibited in recovery.

The original controller is not a valid recovery entry because it refuses an existing scene output, checks for any unsettled reservation, and starts from scene reservation/conversion. A dedicated gate-only recovery entry is required. It should:

1. Verify the committed scene token/artifact, batch-index SHA, production-manifest SHA, bound-list SHA, and frozen sample SHA.
2. Under separate approval, close the current HELD token after quiescence. The present evidence indicates a zero-byte absent root, but close-held must remeasure the live path; it cannot be assumed.
3. Create a new uniquely identified AutoBot gate reservation with the corrected margin-inclusive cap.
4. Run only AutoBot and Wayformer fixed-sample preprocessing, exact target triples, and ego-to-`sdc_id` checks.
5. Write a new recovery-runtime result and final gate record explicitly bound to the existing batch index; do not dispatch batch 0002.

The existing HELD token cannot simply be extended: `extend` calls `_reservation(..., active_only=True)`, while the current state is HELD. Resuming it would require a new, explicitly tested ledger state-transition interface; none is present in the reviewed v1.2 source. The minimal supported path is close-held, then a fresh reservation.

Expected new writes are limited to the two fixed-sample H5 trees and their reports/file lists, new ledger reservation/commit events and artifacts, recovery logs/state, and the final gate record. Existing 1,416 scenes, mapping, summary, production manifest, and batch index remain read-only.

## Approval scope to request

Request approval for exactly:

1. Read-only revalidation of the committed scene/index/sample hashes and current single-writer/space state.
2. v1.2 `close-held` for token `973eb53b534e4845af2ae608751484f2`, retaining whatever stable residual is measured and releasing only the unused portion.
3. Deployment of a versioned gate-only recovery entry with the margin-inclusive reservation calculation and fail-closed extension-before-write behavior.
4. One AutoBot and one Wayformer fixed-sample run against the existing 1,416-scene batch, followed by final-gate generation; CPU, worker 1, no scene conversion, no batch 0002, no full H5, and no training.

Main risks are an unexpected nonzero HELD residual at live remeasurement, an output-path/task-id collision requiring a fresh versioned path, actual sample H5 allocation exceeding the new cap, or a real target-identity mismatch after preprocessing. Each must stop only the recovery gate and preserve the new state for review.

## Source evidence

- Runtime traceback: `logs/autobot.stderr`, SHA256 `9765fab5922fb8b09d654ab08fa451b2ef003e450ba2df39ffd17250d0b638dd`.
- Reservation: `results/autobot.reserve.json`, SHA256 `175552918ad0879026c36036ca2875495db8430f5fe6e0669e8b1e5d70897a80`.
- Caller: `code/run_first_batch.py:81-85` and `code/run_sample_h5_gate.py:40,48-50,94-96`.
- Writer adapter: frozen `native_h5_ledger_adapter.py:11-20,41-58,65-78`, local SHA256 `0498b6ed63dfb80bb3317f3769d9ed7bd8c636a50cf78c8d6d2b07663e675ffd`.
- Scheduler: frozen `cross_stage_ledger.py:412-425,427-450,476-487,489-577`, SHA256 `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f`.
