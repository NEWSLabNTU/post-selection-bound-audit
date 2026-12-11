# D index recovery integration preparation — not executed

Production approval remains false. This document records the current authorized implementation/isolated-test contract, not permission to close HELD or recover production.

## Inputs and ownership

- Original production plan: SHA256 `29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47`.
- Batch6: exact frozen 24 recording order / 3532 identities; original committed scene roots are read-only references.
- Actual D CLI baseline: v0.27 `production_cli.py`, `c_dispatch_adapter.py`, `budget_forecast.py`.
- C owns shared sizing, ordinary index publication and the new index-only API. D will not edit C's delivered files.
- Frozen ordinary stress samples and A identity source remain unchanged. Production gate6, continuation7–20, any HELD close, Wayformer, full H5 and training remain unauthorized.

## Minimal C/D interface bindings needed before execution

1. Exact version manifest plus callable/CLI signatures for ordinary dispatch and index-only dispatch; explicit source-recording bindings separated from the isolated output/ledger namespace.
2. Shared five-payload requirement calculator: each file's allocation rounding and writer margin, directory/temporary-file accounting, total required reservation, explicit maximum. Report logical payload sizes separately from allocated/reserved units.
3. Recording policy: initial and maximum both raised to the same bound, with explicit values/rule and shared sizing; no first-time extension-chain acceptance test.
4. Index-only returns original recording commit references without reserving or committing those source scenes again. New index task/token/root belongs only to the test ledger in isolation. New acceptance receipt binds new path and content hashes; a consumer supplied the old partial-index path must reject.
5. Prewrite/pre-reserve rejection results must make operation counts and absence of newly unsettled reservations inspectable. Exact requirement / requirement minus one allocation quantum / requirement above maximum are the three required cases.

## Two real paths

### Index-only, full batch6 index scale

Read the original 24 committed recording directories and frozen batch rows. Use C's real aggregation/serialization and real five-file writes in a fresh isolated namespace. All new index files and receipts are accounted by the isolated ledger. Source scene storage is not counted as a new isolated scene commit or a new production commit. Verify summary and mapping key order equals frozen batch export-name order, semantic values, exact new acceptance path/hash selection, and explicit rejection of the old partial index.

### Ordinary conversion through D's actual CLI

Use the already registered four-anchor tiny cohort, never a newly selected cohort. Invoke the actual revised D CLI with C's real dispatcher, converter and new index publication. At least one genuine microbatch must traverse conversion → per-recording commits → index → validated index receipt. An injected dispatcher or direct C helper call is not this acceptance test. Use the same deployed conversion interpreter/environment as the index-only run. Any isolation-only stop after index must be explicit in its test plan and must not weaken production gating. Scope beyond the requested conversion/index test must be reported before it is executed.

## Budget and recovery draft requirements

- Set production/continuation/close-held/Wayformer/full-H5/training approvals false.
- Bind numerical recording initial=maximum values and a numerical index maximum for batches6–20 once C provides them; no placeholders may be described as an executable final draft.
- Remaining reservation-capacity forecast sums each not-yet-committed recording maximum and each not-yet-committed index maximum. Do not continue using `5376 * remaining_anchors` as the future index ceiling.
- Batch6's 24 source recordings are already committed: add no future recording reserve or scene charge for them. The old index HELD stays in actual ledger accounting until separately authorized handling.
- Keep final-occupancy estimates distinct from concurrent in-flight reservations. Current df already includes written bytes. Deduct only not-yet-written reservations and new future capacity once, avoiding double subtraction of either source scenes or the next task included in the remaining set.
- Retain stage caps, one fixed-overhead envelope per stage and the 4 TB hard disk floor. Over maximum, insufficient budget, missing evidence, unexpected HELD, checksum mismatch or a gate failure stops without retry.
- All four v0.27 rejection gates remain hard: live available minus unwritten minus next >=4 TB; completion available minus unwritten minus all future >=4 TB; stage committed+reserved+fixed+future <=cap; stage committed+reserved+fixed+next <=cap. Equality passes. Separate reporting does not make forecasts advisory.
- Index-only must retain exact-old-HELD-only quiescence. Add an isolated negative case with one additional HELD and verify refusal before dispatch/reserve. No expanded exception.
- A future production approval package must order operations as new index HELD closure and ledger verification, index-only plus gate6, then batches7–20. This version does not authorize any of those production operations.

## Server isolation boundary

Fresh project-contained code, SQLite, endpoint, output, work and cache paths must be validated before creation. Use a short unique Unix socket path within the isolated root. The production scheduler/code/config/ledger remain unchanged. Before each server operation: nvidia-smi, new BatchMode SSH with trusted host checking. CPU, process/thread/worker1. No deletion, including isolated H5. The current read-only hash probe writes only local JSONL evidence and does not deploy a helper on the server.

Current state: read-only scene and key-order evidence PASS; C replacement has not yet been received. No isolated server test namespace or service has been started for this version.
