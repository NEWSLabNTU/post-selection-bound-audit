# C v1.8 recording dispatcher: D integration contract

`code/recording_dispatcher.py:RecordingDispatcher.dispatch` is a real serial
converter dispatcher. It calls the existing `production_entry.convert_scenarios`
once per complete recording sublist and makes actual socket RPC calls to the
unchanged v1.2 budget scheduler. It does not open or write the budget SQLite.
The supplied `cross_stage_ledger.py` is the byte-identical v1.2 module, imported
for configuration and used by local tests; it is not a server-upgrade request.

## Exact call

```python
from recording_dispatcher import RecordingDispatcher

dispatcher = RecordingDispatcher(held_exception_validator=exact_old_held_validator)
result = dispatcher.dispatch(
    batch_id=next_batch_id,
    plan_path=plan_path,
    plan_sha256=verified_plan_sha256,
    dispatch_spec_path=dispatch_sidecar_path,
    dispatch_spec_sha256=verified_dispatch_sidecar_sha256,
    config_path=existing_ledger_config_path,
    endpoint=explicit_endpoint_dict,
    output_root=batch_output_root,
    admission={**actual_c_admission, "plan_sha256": verified_plan_sha256},
)
```

D must verify and bind the sidecar hash in its execution envelope. The sidecar
contains the parent plan hash; it is a separate execution configuration and
does not change the frozen research, batch, or ledger schemas. All required
fields are shown in `config/DISPATCH_SPEC_TEMPLATE.json`. `code_sha256` covers
every `.py` in this package's `code/`, including actual loaded module hashes.
Use a dedicated process with this code directory first on the import path;
loading a different C `production_entry`/ledger module in the same interpreter
will fail the code binding check.
Start that process with `python -B` and CPU/internal-thread environment limits
set before importing the dispatcher. This prevents import-time bytecode files
outside the reserved output and prevents libraries from initializing extra
threads before converter configuration. D owns the process stdout/stderr paths
and must include them in its existing accounted runtime space.

The plan must expose `batches[].batch_id` and its already-frozen `identities`
path/hash. The complete C runtime batch-list identities must equal that list
in order. Each recording sublist must exactly equal all runtime rows of that
recording, in their current order, including all non-identity fields. Recording
order is first occurrence in the batch list. Output aggregation restores the
original global batch order even when recording rows were interleaved.
No sample selection, target filtering or row replacement occurs here.

Runtime rows use the existing anchor adapter fields and must retain
`eligible_vehicle_track_ids_json` from A. D must prepare actual start tokens and
timestamp/token sequence bindings as before. DB and map root paths are explicit;
this adapter does not discover split members or synthesize missing tokens.

## Reservation ownership and D v0.24 change

D v0.24 `advance_once` currently reserves a whole batch before its hard-stop
dispatcher. For this real path, D must remove that whole-batch reserve call.
There is deliberately no `reservation` argument to this dispatcher. D retains
its batch gate/admission/estimate checks, then calls this dispatcher, which
owns the per-recording reserves and the final index reserve. Passing a prior
ACTIVE batch reservation results in rejection before recording dispatch.

For each recording the sequence is exact-HELD/read-only preflight, fresh RPC
status, RPC reserve, existing converter writes/checkpoints, and one RPC commit.
The accepted old HELD must be the sole unsettled reservation at every new
recording/index boundary. Inject the existing
`ExactHeldExceptionValidator.approved_d_v0_12(...)` object when it exists. It
is called directly without changing its row/event/evidence predicates, then
cross-checked against RPC status. With no validator, any ACTIVE/HELD rejects.
The old 1 GiB continues to count automatically in the unchanged ledger's gates.

`initial_logical_bytes` and `maximum_logical_bytes` are explicit integer byte
limits for each recording and the index. Both go through the one existing
`reservation_for_logical_limit` function (4 KiB rounding + 64 KiB). The initial
and maximum logical limits must be approved estimates bound by D. A typed
`EXTENSION_REQUIRED` allows only the exact necessary additional reservation,
within that maximum; RPC `extend` must succeed before the write is authorized
again. Budget/disk rejection or maximum overrun stops. No worker retry, resize
policy or guessed automatic ceiling is present. D can set maximum equal to
initial to prohibit increases beyond the bound estimate.

The existing v1.2 server re-reads df for reserve, extend and authorization. No
server restart, migration, second SQLite writer or alternate budget formula is
needed. Common `batch_root` and `recordings` container directory metadata is
covered by the ledger's existing fixed overhead; every recording subtree,
runtime/cache/temp subtree and final index subtree has its own measured charge.
D owns accounting for its input sidecars and outer stdout/report logs.

## Products and reader root

```
batch_root/
  recordings/000000/{scenarios/, .runtime/, dataset_mapping.pkl,
                     dataset_summary.pkl, production_manifest.json}
  recordings/000001/...
  index/{dataset_mapping.pkl, dataset_summary.pkl, scene_manifest.json,
         conversion_binding.json, production_manifest.json}
```

Use returned `scene_root = batch_root/index` as the published reader root.
Mapping values are relative paths such as `../recordings/000000/scenarios`;
joining reader root, mapping value and export filename resolves inside this
batch root. All paths must remain together. D/E must use the mapping, not assume
that scenario files are flat inside `scene_root`. Recording-level indexes are
internal converter outputs; only the completed batch index is authoritative.
No scene file is copied or counted again in the index charge.

- `dataset_summary.pkl`: original converter metadata, with frozen global order.
- `dataset_mapping.pkl`: same ordered keys, mapped to recording scene folders.
- `scene_manifest.json`: D v0.24 compatible `{batch_id, scenes}`; each scene has
  recording ID, actual timestamp, export filename, scenario ID, path and SHA-256.
- `conversion_binding.json`: existing `task-d-train-c-bound-v0.1` schema with
  original runtime rows; supplies D's actual anchor token/timestamp hash/target
  list/start-token verification without modifying frozen samples.
- `production_manifest.json`: records plan/spec hashes, all actual recording
  commit receipts and scene membership. Index commit receipt is returned after
  all index files have been authorized, written and checkpointed.

Returned `recordings[].commit` and `index_commit` are actual v1.2 RPC responses
(token, artifact ID, measured committed bytes and path). Returned
`committed_bytes` is their sum, not an estimate. `products` binds all final index
files by path/hash. D should use this sum and final manifest hash for its batch
registry commit, then hand the root to E's sample H5 writer and run the gate.
Any failed batch remains failed/partial in D; a partial scene index is not
acceptable input to E.

## Failure/exit contract

Preflight errors raise `DispatchRejected`/input validation errors before any
reserve. Runtime errors raise `DispatchFailed` with `.report`, including the
committed recording receipts, current task/root/token if known, exact error,
hold result/error and a read-only post-failure RPC status when available.
Known ACTIVE failed output is retained as HELD. A lost RPC response is not
retried; reserve/commit may have succeeded and the report must be reconciled
from status before any new action. If status also fails, outcome is uncertain
and continuation must remain stopped. A process crash may leave ACTIVE; it is
still charged and blocks later dispatch.

The converter runs synchronously in the dispatcher process; its actual PID and
Linux `/proc` start-ticks are recorded in context/receipt. Windows tests record
null ticks explicitly, never invented values. This receipt does not claim the
caller has exited. D must record the outer process exit independently. There
is no close-held, resume, cleanup, signal or production task launch mechanism.

## Authorization and tested scope

The delivered template has all production flags false. `PRODUCTION` mode is
rejected unless the separately hash-bound plan has production and continuation
approval; no such file is generated here. `ISOLATION` mode requires the output,
ledger path and Unix endpoint under the explicit isolation root, or a local
loopback TCP endpoint for the local synthetic test. C performed only local
loopback RPC; D uniquely owns server integration.

Ten local synthetic cases passed using real converter file writes, the actual
v1.2 RPC server, shared sizing, measured commits and index aggregation. Only
the SDK materializer was replaced with labeled synthetic payloads. The suite
checks closure/order, two recording commits plus one index commit, extension,
maximum denial before payload write, preserved first commit on later failure,
cross-recording duplicate rejection, bad binding/code, production denial and
actual project/disk gate rejection. Native SDK conversion and downstream
UniTraj reading of the relative mapping remain D/E server integration checks.
Historical test attempts and SQLite fixtures are retained in the local workspace;
the published minimal package includes only selected JSON receipts/results.
