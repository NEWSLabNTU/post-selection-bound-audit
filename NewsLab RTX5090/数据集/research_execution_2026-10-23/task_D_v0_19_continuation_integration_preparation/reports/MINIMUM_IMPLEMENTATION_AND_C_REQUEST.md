# Minimal implementation and coordination request

## Blocking user choice

Later-batch sample selection is unregistered. The first-batch rule is explicitly restricted to its eight recordings. A decision must state the later-batch sample population/count/ranking/tie-break, or explicitly extend the first-batch rule. D will not infer an extension. The actual A target identities and counts will be derived from the chosen frozen anchors; 292/7/8 is never a later-batch constant.

## D-owned implementation

Use one `run_continuation.py` boundary path for future production and isolated rehearsal. Production remains disabled until a separately approved, hash-bound plan exists. The test replaces only the conversion dispatcher and routes all budget operations to an independent snapshot working copy. It must not replace reserve with a fabricated PASS.

The entry will invoke a hash-bound D corrected checker, which reads the existing H5, scenarios, A list and selected sample, compares the complete target identity counter, and independently resolves each scene's sdc trajectory. It must generate a new result itself; old PASS text is not sufficient. The checker will use dynamic counts from `frozen_sample_expectations.py`, retaining the scene identity checks from v0.14. Existing H5 will not be rewritten.

The first/next batch registration must bind the same newly finalized plan hash, distinct per-batch sample hashes, the actual checker hash and read configuration hash. Current preparation is not that final executable plan.

After C batch admission, use the existing C `LedgerScheduler.reserve`/`LedgerClient.reserve` implementation against the isolated ledger working copy. Its real project-stage and disk budget gates remain active. Reservation sizing uses C's one shared `reservation_for_logical_limit` function. Preserve 4 KiB rounding + 64 KiB margin and pass the logical size separately.

`HardStopDispatcher.dispatch` is an actual callable. It requires admission and reserve receipts, writes a new receipt recording its PID/call count/plan/token, and raises a dedicated boundary-stop exception. It contains no production submission code. Any checker/admission/reserve failure stops before that call. The two independent helper modules are prepared locally but have not been executed.

## Exact C-owned interface request for parent coordination

File: C `thin_batch_control.py`; do not change the ledger schema or server state for this request.

1. In `validate_binding`, retain and hash-bind the expected target-checker SHA-256 as an explicit required field for the new contract version. The existing `sample_plan_sha256` is already available. D will supply each batch's real values.
2. In `evaluate_gate`, compare `preprocess_target_check.sample_manifest_sha256` with the registered `sample_plan_sha256`, and its `checker_sha256` with the newly bound checker hash. The present implementation only validates hash syntax.
3. Validate dynamic target counts plus missing/unexpected/duplicate/unmapped zero counts, and separately validate scene-level sdc expected/passed counts and PASS state. For expected ego training targets, allow zero and require actual present count to equal the A-derived expected count. Do not embed 292, 7 or 8. Reject missing fields. Keep existing timeout/exit/commit/manifest/version checks.
4. Version this corrected gate contract so the old generic PASS cannot satisfy it. Keep changes in C's new directory; D will bind the delivered version and update its caller once, after handoff.

No C change is requested for the shared margin function, exact HELD bridge, reserve/project/disk budget APIs, conversion implementation, or a production endpoint activation. D owns the orchestration and dispatcher.

## Isolated copy constraint

C `LedgerScheduler._config_identity` includes project_root, stage budgets and legacy baseline, but excludes ledger_path and endpoint. On the server, retain the saved identity fields and point ledger_path/endpoint exclusively to fresh isolation paths. Do not edit copied metadata to make it fit and do not open the production endpoint. The original before/after snapshots remain immutable. Running the copied production ledger under a Windows project root would change its config identity; that is not a valid substitute for the faithful isolated rehearsal.

The exact HELD bridge also checks server evidence-file hashes and the absent old output root. Those must remain actual read-only checks in the isolated rehearsal, not locally fabricated files or rewritten binding values.

## Completion criteria after dependencies

- Pre-close working copy: additional HELD causes rejection; no new reserve or dispatcher call.
- Post-close working copy: actual corrected checker, C exact exception, shared sizing, C stage/disk reserve gate, then the executable dispatcher; no conversion.
- Budget/checker failure counterexamples stop the same entry before dispatch.
- All receipts bind the new plan and code hashes. All production/continuation/Wayformer/full-H5/training approvals remain false.

The old 20-batch membership/order remains fixed. Wayformer validation stays immediately before its separately approved H5 phase. AutoBot evidence remains limited to the frozen sample and does not verify all map/non-target content.
