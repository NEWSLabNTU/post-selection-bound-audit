# D final isolated integration and frozen continuation plan

The approved isolated integration and ordinary-sample freezing work is complete. This is not a production launch approval, not ordinary-batch preprocessing acceptance, and not a full shared-scene semantic audit.

## Integrated execution evidence

The unchanged single entry `run_continuation.advance_once` called the actual corrected checker subprocess, C v1.7 gate, exact old-HELD validator, shared reservation function, stage and disk gates, actual isolated SQLite reserve, and finally an executed hard-stop dispatcher. Only dispatch was stubbed. C source was not modified. Budget calls use the real implementation directly, not an RPC listener; independent endpoint paths are configured but unused. Every test SQLite/output/work path is isolated from the production objects.

v0.22 passed eight cases: six rejection cases with zero dispatch, plus synthetic and historical-postclose positives with one real reserve/one dispatcher call each. The real preclose copy rejected the second unsettled HELD. Plan hash, per-batch sample hash, target gate, independent sdc gate and stage-budget failures all stopped before dispatch, without retry.

The newly authorized ordinary sampling decision exposed a small read-time mapping difference: frozen A provides actual anchor tokens, not scenario start tokens. v0.24 adds only a D checker branch reading existing hash-bound `task-d-train-c-bound-v0.1` rows. It verifies exact batch membership, actual anchor token, A model timestamp hash, target list and scenario ID. It never guesses a start token or rewrites the frozen sample. The already-bound first-batch branch remains unchanged.

Only the affected new branch was tested again, in a fresh server isolation directory. Three cases passed:

1. Correct binding on the real postclose snapshot: actual reserve 73,728 B, persisted token `28e4318538d547c09f67d158340c072f`; caller `advance_once`; actual dispatcher call number 1; synthetic batch 3; hard stop without conversion. The previous sample had 2 targets, 0 eligible ego training targets and 2 scene sdc mappings, all checked dynamically.
2. Incorrect bound actual token: rejected before reserve/dispatch.
3. Incorrect conversion-binding hash: rejected before reserve/dispatch.

This is eight base cases plus three incremental cases, not a claim that all eight were rerun under the new checker checksum. The entry, C modules and budget adapter did not change between those two server runs.

Latest actual dispatch plan SHA: `d3984710ce237d67ff78977d5a3acb988def7f2a7ebbc72590021cb947a8df2a`.
Latest dispatch receipt SHA: `4034f7e6619063804f86585959f6a84624c28e900a7bbe8ac1ca7f94e48a4ba6`.
Latest server result SHA: `6c87a5fd14e9998aaabe39c9a8a574b69bb9512680237623db295fe5c881886e` (remote/local match).

## Production/test boundary

Both runs preserved production business records and source snapshots. Production scheduler PID 893054/start-ticks 629264735 remained the unique DB/WAL/SHM/socket opener. Before/after production business hash was `b265528475d22ff53c55b746f1f2ead81a126265b8911469c885c1ce0e1565a2`; counts 9 reservations/12 artifacts/8820 events/3 budgets/2 metadata. Old HELD remained charged at the full 1 GiB. Its original evidence paths matched their full hashes. No production RPC, close, reserve, commit, restart or process signal occurred.

Latest real disk gate included 1,073,741,824 B old HELD inflight plus 73,728 B next reservation, with projected free 8,380,667,252,736 B against the unmodified 4 TB floor. Stage caps and 4 GiB fixed overhead remained unchanged. New ACTIVE test reservations remain in preserved isolated copies only. Test controllers exited 0; all SSH work has ended. No GPU/model/conversion/H5 write or deletion occurred.

## Frozen samples and final plan

Ordinary batches 2–20: 556 recordings, 556 selected anchors, 17,020 exact targets per model, 520 ego training targets and 556 required scene sdc mappings. Each recording selects its max-target anchor; ties use actual timestamp then canonical actual anchor token. Selection is pressure testing, not representative inference. Two models retain separate expected-ID and read-config hashes even though A establishes identical eligibility. Only AutoBot is scheduled as the current batch gate; Wayformer is deferred until before its H5 stage.

All 20 batches retain 69,149 anchors, 564 recordings and 705,826 targets per model with exact A closure and pairwise-disjoint batch/sample identities. First sample bytes remain unchanged. The first-batch 292 targets/7 ego targets/8 sdc mappings are historical evidence only, not ordinary-batch constants. Every batch has its own sample and target expectation hashes.

Final bindings passed the same entry's `validate_plan` using a non-executing validation envelope; corrupted batch-2 sample hash was rejected before any service call. Model-specific expectation files and sample hashes were checked. The ordinary samples remain immutable; future conversion bindings and H5 artifacts must be supplied as separate hashed runtime evidence. Those ordinary real-product gates are NOT_RUN, because production remains unapproved.

Final plan: `outputs/MACHINE_PLAN_V0_24.json`.
Full plan SHA-256: `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`.
Controller SHA-256: `37b0fb760cc8eacb8727fc12f42e22fe3c3e0a0a20094626ffe91ddbbef1605b`.
Checker SHA-256: `7640ffd1fcc36175f18d671b47629bc1da37cade9a0a70423c1d526b6ef524b2`.
Service adapter SHA-256: `c4e32e4d4ad945fa31c35ec5cbddecaa49f62b4448e7d075ccfdae10cc45798d`.

Production/continuation/Wayformer/full-H5/training approvals are all false; maximum process count and internal threads are 1. Any missing evidence, hash or identity mismatch, budget failure, timeout or gate failure stops before the next dispatch, without retry. First-batch AutoBot H5 is CLOSED_RESIDUAL, not training-approved. The remaining prerequisite for production is a separate reviewed authorization and the corresponding live preflight; this report does not activate a production adapter or launch later batches.

Primary receipts: `server_results/FINAL_RESULT.json`, `server_cases/historical_runtime_positive/dispatch.json`, `outputs/FINAL_VALIDATION.json`. Frozen per-batch inputs live in the adjacent `task_D_v0_23_frozen_ordinary_samples/outputs/batches/` package; base eight-case receipts remain in `task_D_v0_22_server_isolated_integration`.
