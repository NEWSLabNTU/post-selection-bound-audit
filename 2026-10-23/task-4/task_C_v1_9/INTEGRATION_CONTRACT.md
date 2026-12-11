# C v1.9: D integration, no production approval

Local implementation and synthetic CLI/RPC tests only. D owns both server tests,
all D adapters/forecast/controller changes, and any later separately approved
production operation. No scheduler upgrade or ledger schema change. v1.2 service,
shared reservation function, scene converter and exact old-HELD checker remain
byte-identical. Do not deploy C's bundled server as a replacement.

## 1. Regular path (D actual CLI must test)

Keep the C v1.8 `RecordingDispatcher(...).dispatch(...)` call and all existing
arguments. Bind every new C code hash. Change only the index sidecar item to:

```json
{"task_id":"D_NEW_UNIQUE_ID", "component":"batch_index",
 "allocation_policy":"five-file-rounded-plus-margin-v1",
 "maximum_reservation_bytes":134217728}
```

The old index initial_logical_bytes/maximum_logical_bytes keys are rejected.
After all recordings commit, C reads only those explicit recording roots,
assembles the five actual payload byte strings ONCE, computes the reservation,
checks the maximum BEFORE index reserve, repeats `_quiescent`, then reserves and
writes those exact bytes. There is no second serialization between sizing and
write. Exceeding max leaves the recordings committed but no index token/HELD.
All normal return fields are preserved; `index_sizing` and
`index_validation_record` are added. D must save the latter in its accounted
runtime and bind its path/hash before giving an index to downstream readers.

recordings[].initial_logical_bytes must equal maximum_logical_bytes in v1.9.
The existing BoundedRPC code is retained but no larger ceiling is enabled.
Candidate numeric policy is in config/CAPACITY_CANDIDATE.json, not approval.
No whole-batch reserve is permitted. No additional recording worker is added.

## 2. Narrow index-only path (D actual CLI must test)

Invoke with the SAME deployed interpreter/environment as ordinary conversion:

```text
python -B C/index_only_entry.py --request <new-request.json> --request-sha256 <full-sha256>
```

Optional `--preflight-only` performs source verification, pure assembly/sizing
and quiescence but no reserve/write. The native callable is:

```python
dispatch_index_only(request_path=path, request_sha256=sha,
                    held_exception_validator=existing_exact_validator_or_none,
                    preflight_only=False)
```

See config/INDEX_ONLY_REQUEST_TEMPLATE.json. D creates all request/evidence
files under already-accounted runtime space. Required source bindings:

- source.plan: original C execution view, not a replacement formal plan;
- source.dispatch_spec: original v1.8 sidecar (full recording sublists and paths);
- source.failure_receipt: original raw `DispatchFailed.report` object, i.e.
  native_failure with FAILED_NO_CONTINUATION/completed_recordings; if extracted
  from a wrapper, D retains/hash-binds the wrapper provenance separately;
- source.ledger_snapshot: consistent standalone SQLite snapshot made by D from
  read-only source access, then hash-bound. Place it under isolation_root (an
  explicit evidence namespace); no WAL/SHM/journal sidecar may be present.
  C opens it only `mode=ro&immutable=1`, never the live source database. It must
  differ from target config.ledger_path. Copy creation/occupancy is D's accounting.

The snapshot proves each selected original token/task/root is COMMITTED, the
artifact ID/path/amount/tree SHA matches the receipt, and its unique commit
event binds token/artifact/amount. C verifies current allocated source bytes
and current whole-tree hash using the same algorithm as the original writer.
It reads explicit roots only; no dataset discovery or object census. Input
pickle files are existing trusted project products, not third-party payloads.

Original batch/runtime identities, ALL recording sublist fields/order, all
recording manifests, scene SHA, summary/mapping keys and scenario/start token
must close exactly. The pure shared assembly restores the original frozen
global batch_rows key order. Metadata equality is semantic; unordered set
fields can change pickle bytes. Do NOT require old summary pickle SHA to equal
new serialization. Existing source files must still match THEIR own original
commit hashes; that is a different check from new serialization equality.

The new output is a NEW leaf with an existing parent, disjoint from the entire
old batch tree. It has a new task ID/token. Only one new index reserve/commit is
made; the 24 source recording commits and old partial index are never reserved,
recommitted, edited or deleted. `committed_bytes` is ONLY the new index's actual
charge; `referenced_committed_bytes` is separately reported, not an extra charge.
Do not feed their sum to a second ledger commit. D owns its batch proof update.

## 3. Quiescence and authority: mandatory in both paths

Index-only calls the SAME `RecordingDispatcher._quiescent` before source reads
and again before reserve. It never adds a second HELD exception. With the exact
old-HELD validator injected, the unsettled set must be that one old token only;
without it, the set must be empty. The CLI optionally builds the original
ExactHeldExceptionValidator from request.held_exception's bound binding/checker.

For the isolated batch6 test, use an isolated target ledger/endpoint and the
read-only source snapshot. Extra HELD in the TARGET rejects before new reserve.
The source snapshot can retain the historical failed index HELD: it is read-only
evidence, not the target scheduler. Never relabel a production endpoint as test.

Future production sequence (NOT authorized now): D separately obtains approval,
closes the new index HELD through original v1.2 controls, reconciles accounting,
then invokes index-only with only the approved old HELD remaining. This entry
does not close anything or treat the retained failed index as another exception.
PRODUCTION additionally requires hash-bound C execution-view authorization
production/continuation/index_only_recovery all true after D's external approval
verification. No true approval/view is supplied in this package.

## 4. Reservation semantics and exact boundary

For q=4096 B and m=65536 B, the pure API is:

```python
index_reservation(payloads, maximum_reservation_bytes=explicit_max,
                  allocation_quantum=4096, artifact_margin=65536)
```

`payloads` must be the ordered five actual bytes values: summary, mapping,
scene_manifest, conversion_binding, production_manifest. For each file, call
the ORIGINAL reservation_for_logical_limit once: ceil(len/q)*q+m. Required
reservation = q directory allowance + SUM of those five results. Do not round
the total payload once; do not apply the shared sizing formula to that sum.
Do not add another 64 KiB to the explicit reservation-domain maximum.

The actual writer checks actual_allocated_so_far + rounded_next_file + m.
Its margin is transient per write, not cumulative actual occupancy. Summing all
five margins is the selected conservative planning reservation, not the minimum
high-water requirement or a physical filesystem upper-bound proof. Directory
creation is authorized with before_chunk(0), not margin-as-logical. Each file
retains original _write_guarded and checkpoint; commit measures actual allocated
bytes and releases unused reservation. v1.2 still reads df at reserve, each
authorization and checkpoint. Index has no automatic extension above the exact
precomputed grant: unexpected allocation growth fails closed and is retained.

Exact required grant succeeds. `write_reserved_index` independently recomputes
the sizing and rejects a grant short by even one allocation unit before mkdir,
authorization or payload write. Required > explicit max rejects BEFORE reserve,
with no new index HELD. A caller-created deficient test grant remains its own
ACTIVE zero-write reservation; that boundary test does not auto-close it.

## 5. New accepted path only

On success, D persists result.index_validation_record as a NEW accounted JSON,
then passes its exact path/hash to:

```python
resolve_validated_index(binding, batch_id=bid, plan_sha256=c_execution_view_sha,
                        requested_root=None)
```

There is no default path scan. The resolver verifies the record, exact five
product paths/hashes and summary/mapping key order. Passing an old root as
requested_root rejects. Index-only's record explicitly forbids old batch/index.
The record is INDEX_COMMITTED, not sample gate PASS; D/E must still perform all
original gate and stage2checks. No record grants production authority.

## 6. D forecast changes REQUIRED (C does not edit D)

Replace all remaining-index contributions of 24576+5376*anchors (or its doubled
limit) with the SELECTED index maximum per remaining batch. Do not retain the old
5376 scalable term alongside the new maxima. Include one new batch6 index maximum
while recovery is pending; its old four-file charge remains in existing ledger
occupancy. Its 13,609,668,608 B recording charges remain committed, NOT future.

Use the newly bound equal recording initial/max for next-task reservation and
remaining capacity forecasts. Keep FINAL artifact forecast and CURRENT in-flight
reservation separate: don't sum two forecasts for the same future work, don't
re-add source commits, and don't subtract committed disk bytes from current df.
Preserve ALL original stage/disk next-task and completion hard gates, including
stage2checks. D has the parent's exact formulas; this document does not weaken
or replace them. Bind fresh caps/fixed overhead and actual coexistence before
either test/production execution. Numeric headroom examples are not admission.

## 7. D's two actual acceptance runs still pending

1. Real batch6: 24 committed recordings/3532 anchors read-only, new isolated
   ledger/endpoint/index directory, index-only via D CLI, compare semantics/key
   order; prove unchanged source/partial and no duplicate recording charge.
2. Real microbatch: revised D ordinary CLI -> C recording conversion -> new shared
   index path, same installed interpreter/environment, actual SDK (not fixture).

Also exercise exact required, short unit, above max/no HELD, extra HELD rejection,
and accepted-new-path/old-path rejection. Local tests cover the contracts using
actual RPC/subprocess calls but do not substitute for these server acceptances.
Run python -B with CPU/internal threads 1 before imports. Retain failure output;
no retry, partial cleanup, scheduler restart or unrelated scans are authorized.
