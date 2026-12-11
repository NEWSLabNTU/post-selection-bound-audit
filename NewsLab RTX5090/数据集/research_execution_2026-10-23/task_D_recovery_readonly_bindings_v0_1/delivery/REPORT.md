# One-shot read-only recovery bindings

No production approval, source registry, risk acceptance, server file, test, conversion, H5, close-held, deployment or service control was created/executed. SSH sessions have ended.

## Runtime bindings

The unchanged frozen binder was executed against the frozen A/dispatch inputs. The 436 recordings span 4,052 DB shards, not 436 DB files. Each shard was read once with mode=ro and query_only=ON. The first collection stopped before DB reads because its wrapper had incorrectly asserted one DB per recording; that record remains preserved.

See SOURCE_INPUT_BINDINGS.json for 14 complete table paths/SHA, source SHA, row counts, exact frozen-order preservation and A timestamp-digest checks. Per-DB read-before/read-after stat and read durations are in runtime_read_02/db_evidence. No original DB was downloaded or whole-DB SHA recomputed. DB stat agreement is an observation, not historical immutability proof.

## Historical completion objects

Batches 2-5 retain original ACCEPTED_BATCH objects, approved original plan/approval, manifest/index and gate receipts. All exact source bytes are retained and hashes checked. HISTORICAL_OBJECT_DIRECTORY.json contains paths, schemas and keys; HISTORICAL_RAW_OBJECTS.json contains the original JSON objects without normalization.

Batch 1 retains its original FAILED_NO_CONTINUATION state and original gate failure, plus separate read-only corrected reassessment (292/292 training targets, 7/7 expected ego targets, 8/8 scene SDC). This collection does not fabricate an original PASS, combine schemas into a new accepted receipt, or issue a task-d-completed-batch-binding-v1 envelope. The remaining glue schema mismatch is listed in MISSING_FIELDS.json.

## Batch 6 retained sources

The two C runtime source JSONs, original failure receipt, already-existing SQLite snapshot, ISOLATION_REGISTRY and records 2-6 were retrieved/hash-checked. The snapshot was not newly generated. The registry remains ISOLATION; no production registry or acceptance of the 213-scene historical-source limitation was created. No scene files were rehashed.

## Current observation

OBSERVED_STATE.json preserves local receive time, server time, registered scheduler identity/endpoint, free space, unsettled reservations and an explicitly defined canonical business-record digest. It is not a startup approval or a claim of historical digest equivalence under another canonicalization. No ledger RPC was called.

## Raw execution and gaps

Root ssh.stdout.jsonl/ssh.stderr and runtime_read_02 equivalents are raw outputs. Each SSH_RESULT.json records exit status/timing. READ_SCOPE_AND_EXECUTION.json distinguishes the completed small-evidence phase from the first wrapper error and the later completed DB read. Missing initial batch_index path under the scene root was not recreated: the original index was retrieved from the actual runtime results/batch_index.json path.

No validation experiment or production recovery was run. Remaining decisions are returned to the parent, not approved by this report.
