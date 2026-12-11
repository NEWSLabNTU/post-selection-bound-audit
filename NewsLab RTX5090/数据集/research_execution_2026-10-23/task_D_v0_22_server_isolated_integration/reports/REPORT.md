# D v0.22 server-isolated continuation integration

Result: PASS for the eight bounded integration cases, not approval for production continuation.

The actual single entry `run_continuation.advance_once` (SHA-256 `37b0fb760cc8eacb8727fc12f42e22fe3c3e0a0a20094626ffe91ddbbef1605b`) called the unchanged C v1.7 gate/HELD bridge/shared sizing and unchanged v1.2 budget implementation. D's adapter now opens historical copies with their original config identity; only the connection destination and unused endpoint differ. No historical metadata was rewritten.

## Runtime evidence

- Server test root: `/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_v0_22_c17_20261024_1405`.
- Each case has independent budget SQLite, batch SQLite, configured endpoint, outputs and work. Calls are direct real C methods; no test RPC socket/listener was started. The configured test endpoint is not the production socket.
- `nvidia-smi` ran first. All test and checker processes used CPU with internal thread limits 1. No model, conversion or H5 generation ran.
- Production scheduler remained PID 893054, start ticks 629264735. DB/WAL/SHM/socket had only this opener before and after, after closing our read-only snapshot transaction.
- Production canonical business hash before/after: `b265528475d22ff53c55b746f1f2ead81a126265b8911469c885c1ce0e1565a2`; counts unchanged: 9 reservations, 12 artifacts, 8820 events, 3 budgets, 2 metadata rows.
- Original five evidence paths were read and their complete hashes matched the fixed HELD binding. Source pre/post snapshots remained unchanged. No production RPC was called.
- Final observed disk free: 8,381,753,966,592 B; the genuine 4,000,000,000,000 B floor was retained. No df or budget PASS was injected.

## Cases

Plan hash mismatch, changed next-batch sample hash, target failure at batch k, independent sdc failure at k, exhausted stage budget, and the real pre-close ledger with the second unsettled HELD all rejected before dispatch. Each had exactly one entry call, zero retries and zero dispatcher calls.

Synthetic positive and real post-close ledger positive each actually reserved 73,728 B (logical 4097 B via the shared sizing function), then executed the hard-stop dispatcher once. The dispatcher recorded the actual caller function/file/hash, matching plan hash, batch ID, output path and the real persisted reservation token. It then raised its hard-stop exception, with no conversion call.

Post-close copy receipt:

- plan SHA: `c83acde8f5620fda6c70d3f96870d7f5276ba24baab8c80891e905917860e150`
- isolated token: `60d03788e7d44542a823dbdc912ea5e3`
- old HELD retained in the real disk calculation: 1,073,741,824 B
- projected disk free after reservation: 8,380,679,974,912 B
- scenes stage projected charge: 190,008,119,296 B, cap 900,000,000,000 B
- actual dispatch: `synthetic-batch-0002`, call number 1, caller `advance_once`, `production_submit=false`.

The two tiny new ACTIVE reservations remain only in preserved test copies. No cleanup/close was performed, no H5 was deleted, and production records were unchanged.

## Scope limits

Inputs used for scenes, target tables and per-batch sample lists are explicitly synthetic and distinct across batches. Historical ledger snapshots and their exact HELD binding/evidence are real. This proves the integrated decision boundary, not real preprocessing of ordinary batches or the correctness of all map/non-target content. Existing first-batch AutoBot evidence remains restricted to its own 292 targets, 7 eligible ego targets and 8 scene sdc mappings. Wayformer remains deferred until before its H5 stage.

The first sandbox SSH attempt failed before connection with `Permission denied`. The same read-only command succeeded via the normal network permission request. No review denial was bypassed. Tar emitted future-mtime warnings due host/local clock differences; archive SHA and all package content hashes verified, and neither clock nor timestamps were modified. Harness exit code was 0; server work has ended.

Ordinary sampling was authorized while this test was running and is handled in the separate v0.23 plan package. No formal samples or production authorizations were inferred from these synthetic tests.

Primary evidence: `server_results/FINAL_RESULT.json`, `server_results/production_boundary_before.json`, `server_results/production_boundary_after.json`, `server_results/original_evidence_hashes.json`, `server_cases/historical_postclose/dispatch.json` and `RESULT.json`.
