# Frozen call chain: batch-index ceiling diagnosis

This is a read-only source assessment. No production module was edited or invoked.

## Pure aggregation used for the measurement

`C/recording_dispatcher.py:301–342` implements `_aggregate`. It reads each already-committed recording's manifest, summary, mapping and scene hashes; checks unique identities/export names, ordered per-recording indices, complete batch identity closure and scenario/start-token mapping; then returns five serialized byte strings. It does not create output directories or open a ledger. The diagnostic compiles only this exact AST method and its `identity` and `encoded` helpers, without importing the production entry or dispatcher module. The only converter capability supplied is a read-only SHA-256 function.

The diagnostic runs Python with `-B` and `PYTHONDONTWRITEBYTECODE=1`, GPU visibility disabled and internal thread limits of 1. A Python audit hook rejects writable opens, mkdir/remove/rename/chmod/chown/truncate, further subprocess creation, socket connections and any SQLite connection lacking `mode=ro`. The first commands are `nvidia-smi` and server `date`; no server script, output, cache, temporary file or diagnostic report is created. Deserialization is limited to this task's existing production summary/mapping files. These are trusted task artifacts; this is not a general untrusted-pickle security claim.

## Why a write can fail despite free disk and an extension API

`D/build_pending_plan.py:66–67` creates the index logical limit as `max(16777216, 2*(24576 + 5376*anchors))`. The shared reservation function rounds the logical amount to 4 KiB and adds 64 KiB.

`D/c_dispatch_adapter.py:59–61` assigns that same logical amount to both `initial_logical_bytes` and `maximum_logical_bytes`. `C/recording_dispatcher.py:243–253` independently sizes initial and maximum reservations. They are therefore equal. `BoundedRPC.authorize_write:84–98` will request an extension only if a typed `EXTENSION_REQUIRED` response is received and the requested total stays within the bound ceiling. A request above that ceiling is rejected before `extend`.

For each file, `production_entry._write_guarded:65–68` runs `before_chunk(len(payload))` before creating even its temporary file. `native_h5_ledger_adapter.before_chunk:53–58` sends the current tree's allocated bytes plus the separately rounded-and-margined next payload. `cross_stage_ledger.authorize_write:427–448` rejects an over-reservation request before checking current disk space or committing a `write_authorized` event. Thus a rejected request need not appear as a successful event in the ledger; the traceback and exact payload are needed to establish it.

The write order is summary, mapping, scene manifest, conversion binding, production manifest. Summary stores all scene metadata, including per-object summary entries. JSON binding also carries the source row's registered target list. The index therefore does not have a fixed per-anchor byte size independent of scene content.

## Existing entry cannot recover only the index

`D/production_cli.py:382–384` rejects an existing run namespace. The normal loop then calls the dispatcher for each entire batch. `C/recording_dispatcher.py:159–160` rejects an existing output root with the explicit message `no resume`. Lines 221–237 always execute the recording conversion loop before lines 240–266 aggregate and submit the index. There is no index-only CLI or resume dispatch branch.

`cross_stage_ledger.py:269–274` makes `reservations.task_id` unique. `reserve:393–410` creates a new token and performs an INSERT, rather than returning a prior reservation idempotently. Repeating the existing task ID is rejected by the uniqueness constraint; no production experiment was performed. Reusing the frozen command does not reuse committed recording products. Using new IDs/roots to force a full rerun would generate duplicate physical scene products and new charges, in addition to the existing committed records and HELD index.

A future index-only recovery would need to validate the exact 24 recording receipts, frozen batch rows/order, manifests and scene hashes; use a new explicitly approved index task/output and existing scheduler RPC; authorize every write before it occurs; generate a new bound batch receipt; then run the unchanged frozen AutoBot sample gate. The old partial index remains preserved and charged until separately authorized residual handling. This is a proposed scope only, not an implemented or approved recovery.

## Writer identity and exit evidence semantics

`D/bound_io.py:122–151` starts a one-byte barrier, records the child PID and `/proc/<pid>/stat` field 22 into `dispatch.launch.json`, releases the barrier, and synchronously waits. `D/launch_barrier.py` uses `os.execv`, preserving PID/start identity for the dispatcher. Exit status and drained pipe state are recorded only after the direct child has exited. C records `process_identity()` again in per-recording manifests and in its failure report.

During index creation `_aggregate` and all five file writes run synchronously in that dispatcher process; they do not spawn an index-writing child. Earlier SDK conversion runs in the same process, but a source-level direct call and drained pipes are not a complete historical descendant census. Any future close operation still requires fresh exact-identity and reference/stability checks under its then-approved conditions. This diagnosis performs no close call and does not grant cleanup authority.
