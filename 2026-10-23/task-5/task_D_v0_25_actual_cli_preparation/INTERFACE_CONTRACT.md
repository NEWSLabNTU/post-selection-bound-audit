# D actual continuation CLI — proposed C/E boundary v1

Status: implementation and isolated acceptance only. Production batches 2–20
remain unapproved. This contract does not claim C/E have implemented it.

One D CLI owns the serial batch loop. Production ledger writes go only through
the existing scheduler RPC. D never starts a scheduler or opens a writable ledger.
All input bindings are `{path, sha256}`; relocated files must retain their hashes.
An external, separately approved document must bind the exact runtime plan hash,
batch IDs, endpoint/config hash, output namespace and CPU/worker/thread=1 limits.
The prepared plan itself has all production authorization flags false.

## C recording dispatcher

D launches a hash-bound executable once per batch, not once per anchor:
`python -B <C-entry> --request <request.json> --request-sha256 <SHA> --result <new-result.json>`.
If C already has a different CLI, D will add a D-owned argument adapter, not edit C.

Request schema `task-d-dispatch-request-v1` includes runtime plan SHA, batch ID,
the original hash-bound full dispatch CSV, exact batch identity JSON, ordered
recording IDs, A binding, unchanged frozen sample, scheduler config/endpoint,
new output/work roots, CPU limits and explicit per-recording logical limits.
C must validate subset membership, bind actual SDK timestamps through the existing
converter path, reserve via RPC, convert and commit each recording once. No other
scheduler, SQLite writer, automatic retry or later batch dispatch is allowed.
After every recording succeeds, publish one batch index plus manifest in place.

Success result schema `task-c-recording-dispatch-result-v1` must bind request SHA,
runtime plan SHA and batch ID. Required: `status: PASS`, `recordings` with unique
recording IDs/token/task_id/output_root/committed_bytes/COMMITTED state;
hash-bound `scene_manifest`, `batch_index`, `conversion_binding`;
`scene_costs` with every exact anchor identity and allocated bytes;
`total_committed_bytes` including index/runtime overhead, without duplicating any
artifact; and `cheap_identity_check` exact expected/published count and zero
missing/extra/duplicates. D independently verifies these against RPC status and
the frozen batch. Index SHA and manifest SHA are separate. Index is readable
before the model gate, but not registered as accepted until the gate passes.

## E dynamic AutoBot sample writer

Same request/result CLI convention. Request schema `task-d-autobot-request-v1`
binds runtime plan, batch, sample, A, AutoBot expected triples/read config,
C manifest/index/conversion binding, independent fresh H5/cache/work roots,
scheduler config, logical limit and shared-function reservation capacity.
E owns reserve/authorize/extend-if-required/commit or hold via RPC; D does not
double-reserve. Capacity is never passed back as logical next-write bytes.
Only actual dynamic AutoBot preprocessing, no model forward pass; unitraj_cu128,
worker1/thread1/CPU. No constant recording/target/ego counts.

Success result schema `task-e-autobot-result-v1` binds request/plan/batch hashes,
has `status: PASS`, `reservation` with token/task_id/output_root and COMMITTED
state, hash-bound H5 `target_artifact` (format=native_h5), `checker_result`
containing the complete identity count table and independent sdc evidence,
and complete writer/checker/read-config code hashes. On failure preserve outputs,
do not retry, and do not request any subsequent model or batch.
D rederives expected triples from A and the frozen sample and checks the complete
table (not just summary PASS), plus every expected scene's independent sdc checks.

## Failure / timeout

One invocation only. The child must be a synchronous owner of its writes; return
only when its children have exited. D records PID/start identity, stdout/stderr,
exit/timeout. On timeout D does not start another batch or retry; live child state
is explicitly reported (no unapproved process termination). Any new ACTIVE/HELD
blocks continuation. Only the original exact old 1 GiB HELD is an exception.

## Pending coordination

C/E should return their actual CLI and result contracts; D will bind versions and
adapt only its own call boundary. No schema migration or production-service
restart is assumed or authorized by this package. Two registered tiny batches
will test the whole chain in independent server namespace after C/E readiness.
